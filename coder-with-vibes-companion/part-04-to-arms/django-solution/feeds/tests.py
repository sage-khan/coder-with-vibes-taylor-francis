"""Tests for the research-digest tool.

The one test the chapter's own DRILL specifically asks for: run the
feed-polling task twice against the same feed data and confirm it does
not create duplicate FeedItem rows. `feedparser.parse` is mocked so this
runs offline, with no real network access and no live Celery worker,
`poll_feed` is called directly, synchronously, the way Celery tasks are
meant to be unit-tested.
"""

from unittest import mock

from django.core import mail
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

import feedparser

from .models import Feed, FeedItem, Subscriber
from .tasks import poll_feed, send_daily_digest


def _fake_parsed_feed():
    """Two fixed entries, standing in for what feedparser.parse would
    return for a real feed. One entry deliberately omits an `id` field
    (the way plenty of real-world feeds do) so poll_feed's fallback to
    entry.link is also exercised."""
    entry_with_id = feedparser.FeedParserDict(
        {
            "id": "guid-1",
            "title": "A Paper Worth Reading",
            "link": "https://example.com/posts/1",
            "summary": "An interesting result about idempotent background tasks.",
        }
    )
    entry_without_id = feedparser.FeedParserDict(
        {
            "title": "Barely More Than A Link",
            "link": "https://example.com/posts/2",
        }
    )
    return feedparser.FeedParserDict(
        {"entries": [entry_with_id, entry_without_id]}
    )


class PollFeedTests(TestCase):
    def setUp(self):
        self.feed = Feed.objects.create(
            name="Example Research Blog", url="https://example.com/feed.xml"
        )

    @mock.patch("feeds.tasks.feedparser.parse")
    def test_poll_feed_creates_items(self, mock_parse):
        mock_parse.return_value = _fake_parsed_feed()

        result = poll_feed(self.feed.id)

        self.assertEqual(FeedItem.objects.count(), 2)
        self.assertEqual(result["created"], 2)
        self.assertEqual(result["updated"], 0)

        by_id = FeedItem.objects.get(external_id="guid-1")
        self.assertEqual(by_id.raw_data["title"], "A Paper Worth Reading")

        # The entry with no "id" field falls back to its link as the
        # external_id, exactly per entry.get("id", entry.link).
        by_link = FeedItem.objects.get(external_id="https://example.com/posts/2")
        self.assertEqual(by_link.raw_data["title"], "Barely More Than A Link")

    @mock.patch("feeds.tasks.feedparser.parse")
    def test_poll_feed_is_idempotent(self, mock_parse):
        """The DRILL's own Verification step: run the task twice with the
        same input, confirm no duplicate rows and no error."""
        mock_parse.return_value = _fake_parsed_feed()

        poll_feed(self.feed.id)
        first_count = FeedItem.objects.count()
        self.assertEqual(first_count, 2)

        result_second_run = poll_feed(self.feed.id)
        second_count = FeedItem.objects.count()

        self.assertEqual(second_count, first_count)
        self.assertEqual(second_count, 2)
        # Both entries were seen already, so the second run updates
        # existing rows rather than creating new ones.
        self.assertEqual(result_second_run["created"], 0)
        self.assertEqual(result_second_run["updated"], 2)

    @mock.patch("feeds.tasks.feedparser.parse")
    def test_poll_feed_updates_changed_entry_in_place(self, mock_parse):
        """A feed entry's content changing (a corrected title, say)
        updates the same row instead of creating a second one, since the
        match is on (feed, external_id), not on the row's content."""
        mock_parse.return_value = _fake_parsed_feed()
        poll_feed(self.feed.id)

        updated_entries = feedparser.FeedParserDict(
            {
                "entries": [
                    feedparser.FeedParserDict(
                        {
                            "id": "guid-1",
                            "title": "A Paper Worth Reading (corrected title)",
                            "link": "https://example.com/posts/1",
                            "summary": "Updated summary text.",
                        }
                    )
                ]
            }
        )
        mock_parse.return_value = updated_entries
        poll_feed(self.feed.id)

        self.assertEqual(FeedItem.objects.count(), 2)
        item = FeedItem.objects.get(external_id="guid-1")
        self.assertEqual(item.raw_data["title"], "A Paper Worth Reading (corrected title)")


class SendDailyDigestTests(TestCase):
    def setUp(self):
        self.feed = Feed.objects.create(
            name="Example Research Blog", url="https://example.com/feed.xml"
        )
        self.subscriber = Subscriber.objects.create(email="reader@example.com")

    def test_digest_emails_only_active_subscribers_with_new_items(self):
        inactive = Subscriber.objects.create(
            email="paused@example.com", is_active=False
        )
        FeedItem.objects.create(
            feed=self.feed,
            external_id="guid-1",
            raw_data={"title": "New Item", "link": "https://example.com/1"},
            fetched_at=timezone.now(),
        )

        result = send_daily_digest()

        self.assertEqual(result["digests_sent"], 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, [self.subscriber.email])
        self.assertNotIn(inactive.email, mail.outbox[0].to)

    def test_digest_skips_subscriber_with_no_new_items(self):
        result = send_daily_digest()

        self.assertEqual(result["digests_sent"], 0)
        self.assertEqual(len(mail.outbox), 0)


class FeedViewsTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_feed_list_page_loads(self):
        response = self.client.get(reverse("feed_list"))
        self.assertEqual(response.status_code, 200)

    def test_add_feed_via_htmx_returns_fragment(self):
        response = self.client.post(
            reverse("add_feed"),
            {"name": "New Feed", "url": "https://example.com/new-feed.xml"},
            HTTP_HX_REQUEST="true",
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Feed.objects.filter(url="https://example.com/new-feed.xml").exists())
        # A fragment, not a full page, HTMX swaps this straight into the DOM.
        self.assertNotIn(b"<html", response.content)

    def test_add_feed_without_htmx_redirects(self):
        response = self.client.post(
            reverse("add_feed"),
            {"name": "Another Feed", "url": "https://example.com/another-feed.xml"},
        )
        self.assertEqual(response.status_code, 302)

    def test_add_duplicate_feed_url_shows_error_without_extra_row(self):
        Feed.objects.create(name="Existing", url="https://example.com/dup.xml")
        response = self.client.post(
            reverse("add_feed"),
            {"name": "Existing Again", "url": "https://example.com/dup.xml"},
            HTTP_HX_REQUEST="true",
        )
        self.assertEqual(Feed.objects.filter(url="https://example.com/dup.xml").count(), 1)
        self.assertIn(b"already registered", response.content)
