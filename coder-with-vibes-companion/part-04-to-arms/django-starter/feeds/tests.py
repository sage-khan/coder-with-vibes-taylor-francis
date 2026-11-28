"""Tests for the research-digest tool.

Only the parts that are already implemented in this starter are tested
here. `poll_feed`, `send_daily_digest`, and `add_feed` are stubs (see
their TODO comments in feeds/tasks.py and feeds/views.py); the skipped
tests below are exactly what the chapter's DRILL Verification step asks
for, remove the `@skip(...)` decorator and the test should pass once
you've implemented the corresponding stub.
"""

from unittest import mock, skip

from django.test import Client, TestCase
from django.urls import reverse

import feedparser

from .models import Feed, FeedItem
from .tasks import poll_feed


def _fake_parsed_feed():
    """Two fixed entries, standing in for what feedparser.parse would
    return for a real feed. Used by the (currently skipped) idempotency
    test below once poll_feed is implemented."""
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

    @skip("TODO: implement poll_feed in feeds/tasks.py, then remove this skip")
    @mock.patch("feeds.tasks.feedparser.parse")
    def test_poll_feed_is_idempotent(self, mock_parse):
        """This is the chapter's own DRILL Verification step: trigger the
        background task twice in a row with the same input and confirm
        no duplicate records get created."""
        mock_parse.return_value = _fake_parsed_feed()

        poll_feed(self.feed.id)
        first_count = FeedItem.objects.count()
        self.assertEqual(first_count, 2)

        poll_feed(self.feed.id)
        second_count = FeedItem.objects.count()

        self.assertEqual(second_count, first_count)


class FeedViewsTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_feed_list_page_loads(self):
        """Already works out of the box: the page renders even before
        add_feed and poll_feed are implemented, there is just nothing
        in it yet."""
        response = self.client.get(reverse("feed_list"))
        self.assertEqual(response.status_code, 200)

    @skip("TODO: implement add_feed in feeds/views.py, then remove this skip")
    def test_add_feed_via_htmx_returns_fragment(self):
        response = self.client.post(
            reverse("add_feed"),
            {"name": "New Feed", "url": "https://example.com/new-feed.xml"},
            HTTP_HX_REQUEST="true",
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            Feed.objects.filter(url="https://example.com/new-feed.xml").exists()
        )
        # A fragment, not a full page, HTMX swaps this straight into the DOM.
        self.assertNotIn(b"<html", response.content)
