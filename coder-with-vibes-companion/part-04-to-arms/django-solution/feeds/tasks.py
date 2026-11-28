"""Background tasks for the research-digest tool.

Two things happen here on a schedule, with no human triggering either one:
feeds get polled for new items, and a digest email goes out once a day.
Both run as Celery tasks rather than inline with a web request, per
Chapter 22.
"""

from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils import timezone

from celery import shared_task

import feedparser

from .models import Feed, FeedItem, Subscriber


@shared_task
def poll_feed(feed_id):
    """Fetch one feed and store any new or changed entries.

    This is the chapter's own minimal example, expanded only with a
    return value that the test suite (and Celery's own logging) can use
    to see what happened. The important part is unchanged:
    `update_or_create` keyed on (feed, external_id) means running this
    task twice for the same feed does not create duplicate FeedItem rows,
    it just updates the same ones again. That idempotency matters once
    this is running unattended on a schedule rather than triggered once
    by a human who would notice a duplicate.
    """
    feed = Feed.objects.get(id=feed_id)
    parsed = feedparser.parse(feed.url)

    created_count = 0
    updated_count = 0

    for entry in parsed.entries:
        _, created = FeedItem.objects.update_or_create(
            feed=feed,
            external_id=entry.get("id", entry.link),
            defaults={"raw_data": dict(entry), "fetched_at": timezone.now()},
        )
        if created:
            created_count += 1
        else:
            updated_count += 1

    return {"feed_id": feed_id, "created": created_count, "updated": updated_count}


@shared_task
def poll_all_feeds():
    """Fan out `poll_feed` across every registered Feed.

    This is what Celery beat calls on its schedule (see
    digest_project/settings.py's CELERY_BEAT_SCHEDULE); it does not fetch
    anything itself, it just queues one `poll_feed` task per feed so a
    single slow or broken feed cannot block the rest.
    """
    feed_ids = list(Feed.objects.values_list("id", flat=True))
    for feed_id in feed_ids:
        poll_feed.delay(feed_id)
    return {"queued": len(feed_ids)}


@shared_task
def send_daily_digest():
    """Compose and send one digest email per subscriber.

    For each subscriber, this collects every FeedItem fetched since that
    subscriber's last digest (or, for a brand new subscriber, everything
    fetched in the last 24 hours) and emails a short summary. Uses
    Django's console email backend in local dev (see EMAIL_BACKEND in
    settings.py), so no real SMTP account is needed to see this run.
    """
    now = timezone.now()
    sent_count = 0

    for subscriber in Subscriber.objects.filter(is_active=True):
        since = subscriber.last_digest_sent_at or (now - timezone.timedelta(days=1))
        new_items = FeedItem.objects.filter(fetched_at__gt=since).select_related(
            "feed"
        )

        if not new_items.exists():
            continue

        subject = f"Research digest: {new_items.count()} new item(s)"
        body = render_to_string(
            "feeds/digest_email.txt", {"items": new_items, "since": since}
        )
        send_mail(subject, body, None, [subscriber.email])

        subscriber.last_digest_sent_at = now
        subscriber.save(update_fields=["last_digest_sent_at"])
        sent_count += 1

    return {"digests_sent": sent_count}
