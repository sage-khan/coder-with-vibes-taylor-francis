"""FeedItem: the deliberately document-shaped model.

Split out from 0001_initial.py on purpose. FeedItem's own row shape is
still relational (id, feed FK, external_id, fetched_at), but its content
is not: `raw_data` is a JSONField holding each entry's actual structure
exactly as feedparser produced it, since that structure varies by feed
source and there is no fixed set of columns that fits every feed equally
well. Django's JSONField maps to a Postgres JSONB
column, which is the chapter's actual choice: document semantics for the
one field that needs them, inside a relational table that keeps foreign
keys and transactions for everything else, rather than standing up a
second database to serve a single column.

The unique_together constraint on (feed, external_id) is what makes
`poll_feed`'s `update_or_create` idempotent, see feeds/tasks.py.
"""

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ("feeds", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="FeedItem",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("external_id", models.CharField(max_length=500)),
                ("raw_data", models.JSONField(default=dict)),
                ("fetched_at", models.DateTimeField()),
                (
                    "feed",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="items",
                        to="feeds.feed",
                    ),
                ),
            ],
            options={
                "ordering": ["-fetched_at"],
            },
        ),
        migrations.AddConstraint(
            model_name="feeditem",
            constraint=models.UniqueConstraint(
                fields=("feed", "external_id"), name="unique_feed_item_per_feed"
            ),
        ),
    ]
