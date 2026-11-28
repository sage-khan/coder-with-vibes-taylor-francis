"""Background tasks for the research-digest tool.

Two things need to happen here on a schedule, with no human triggering
either one: feeds get polled for new items, and a digest email goes out
once a day. Both should run as Celery tasks rather than inline with a web
request, per Chapter 22. `poll_feed` and `send_daily_digest` are stubs,
your job for this chapter's DRILL.
"""

from django.core.mail import send_mail  # noqa: F401  (needed once you implement send_daily_digest)
from django.template.loader import render_to_string  # noqa: F401  (needed once you implement send_daily_digest)
from django.utils import timezone  # noqa: F401  (needed once you implement poll_feed / send_daily_digest)

from celery import shared_task

import feedparser  # noqa: F401  (needed once you implement poll_feed)

from .models import Feed, FeedItem, Subscriber  # noqa: F401  (FeedItem/Subscriber needed once you implement the stubs)


@shared_task
def poll_feed(feed_id):
    """Fetch one feed and store any new or changed entries.

    TODO (Chapter 22 DRILL): implement this against the chapter's own
    minimal example:

        feed = Feed.objects.get(id=feed_id)
        parsed = feedparser.parse(feed.url)
        for entry in parsed.entries:
            FeedItem.objects.update_or_create(
                feed=feed,
                external_id=entry.get("id", entry.link),
                defaults={"raw_data": dict(entry), "fetched_at": timezone.now()},
            )

    The point of using `update_or_create` keyed on (feed, external_id)
    rather than a plain `FeedItem.objects.create(...)` is idempotency:
    the chapter's own Verification step is running this task twice in a
    row with the same feed and confirming no duplicate FeedItem rows get
    created. `create()` alone would fail that check every time; `get_or_
    create()` would silently ignore a changed entry instead of updating
    it. `update_or_create()` is the one that satisfies both.
    """
    raise NotImplementedError(
        "poll_feed is a stub. See the TODO above and Chapter 22's own "
        "poll_feed snippet."
    )


@shared_task
def poll_all_feeds():
    """Fan out `poll_feed` across every registered Feed.

    This is what Celery beat calls on its schedule (see
    digest_project/settings.py's CELERY_BEAT_SCHEDULE); it does not fetch
    anything itself, it just queues one `poll_feed` task per feed so a
    single slow or broken feed cannot block the rest. Implemented already,
    since the interesting part of this chapter's DRILL is `poll_feed`
    itself, not the fan-out around it.
    """
    feed_ids = list(Feed.objects.values_list("id", flat=True))
    for feed_id in feed_ids:
        poll_feed.delay(feed_id)
    return {"queued": len(feed_ids)}


@shared_task
def send_daily_digest():
    """Compose and send one digest email per subscriber.

    TODO (Chapter 22 DRILL): for each active Subscriber, collect every
    FeedItem fetched since that subscriber's last digest (or, for a new
    subscriber, everything fetched in roughly the last day), render a
    short summary, and send it with Django's `send_mail`. Use the console
    email backend for local development, see EMAIL_BACKEND in
    digest_project/settings.py, no real SMTP account should be needed to
    see this work locally. `feeds/templates/feeds/digest_email.txt` is
    already provided as a starting template for the email body. Remember
    to update `subscriber.last_digest_sent_at` after a successful send,
    otherwise the next digest re-sends everything.
    """
    raise NotImplementedError(
        "send_daily_digest is a stub. See the TODO above."
    )
