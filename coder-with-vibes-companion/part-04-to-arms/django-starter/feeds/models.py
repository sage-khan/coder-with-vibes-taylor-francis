"""Models for the research-digest tool (Chapter 22, "Django Unchained").

`Feed` and `Subscriber` are genuinely relational, plain rows with a fixed
shape, so they are plain Django models managed through migrations.

`FeedItem` is deliberately different. Each entry pulled from an RSS feed
has a shape that varies by source: some feeds carry rich metadata, images,
and categories, others are barely a title and a link. Rather than forcing
that variability into a wide table of mostly-null relational columns, the
entry's own structure is stored directly in `raw_data`, a JSONField.

This is the chapter's actual data-layer decision, and it is worth being
precise about what it is and is not. It is not "swap the relational
database for a document store." It is one engine, Postgres, holding a
JSONB column for the field whose shape genuinely varies, inside a
relational table that still gives Feed and Subscriber real foreign keys
and transactions. Document and relational are properties of a field here,
not of the whole system. Django's JSONField maps to JSONB on Postgres and
degrades to a JSON-in-text column on SQLite, which is why this code runs
unchanged either way and why the SQLite fallback in settings.py is a
convenience for a first read-through rather than the architecture.
"""

from django.db import models


class Feed(models.Model):
    """A single RSS/Atom feed being polled. Relational: fixed shape."""

    name = models.CharField(max_length=200)
    url = models.URLField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Subscriber(models.Model):
    """Someone who receives the daily digest email. Relational: fixed shape."""

    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_digest_sent_at = models.DateTimeField(null=True, blank=True)
    # Added by the hand-written 0003_subscriber_is_active migration. Kept
    # rather than deleting a subscriber outright, so a paused subscription
    # keeps its history (created_at, last_digest_sent_at) instead of losing
    # it, the usual reason a "soft delete" flag beats a real DELETE.
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["email"]

    def __str__(self):
        return self.email


class FeedItem(models.Model):
    """A single entry pulled from a feed.

    `raw_data` holds the parsed entry's own structure (title, link, summary,
    tags, media, whatever that source happened to include) rather than a
    fixed set of relational columns. `external_id` plus the unique_together
    constraint on (feed, external_id) is what makes `poll_feed`'s
    `update_or_create` idempotent: polling the same feed twice updates the
    same row instead of inserting a duplicate.
    """

    feed = models.ForeignKey(Feed, on_delete=models.CASCADE, related_name="items")
    external_id = models.CharField(max_length=500)
    raw_data = models.JSONField(default=dict)
    fetched_at = models.DateTimeField()

    class Meta:
        ordering = ["-fetched_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["feed", "external_id"], name="unique_feed_item_per_feed"
            )
        ]

    def __str__(self):
        return self.raw_data.get("title", self.external_id)

    @property
    def title(self):
        return self.raw_data.get("title", "(untitled)")

    @property
    def link(self):
        return self.raw_data.get("link", "")

    @property
    def summary(self):
        return self.raw_data.get("summary", "")
