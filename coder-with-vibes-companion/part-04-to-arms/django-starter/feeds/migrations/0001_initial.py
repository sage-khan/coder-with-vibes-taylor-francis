"""Initial migration: the genuinely relational core of the app.

Feed and Subscriber both have a fixed, known shape (a name and a URL; an
email address), so they are plain relational tables, no different from
any other Django model. This migration is kept deliberately narrow, just
these two models, so it stays small and reviewable on its own, per the
chapter's point that each migration should be a small, version-controlled
file describing exactly how the schema changed and why. FeedItem, whose payload column is the
document-shaped part, gets its own migration (0002_feeditem.py) rather
than being folded in here, so the fixed-shape and variable-shape halves
of the schema are never mixed in a single reviewable unit.
"""

from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Feed",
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
                ("name", models.CharField(max_length=200)),
                ("url", models.URLField(unique=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "ordering": ["name"],
            },
        ),
        migrations.CreateModel(
            name="Subscriber",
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
                ("email", models.EmailField(max_length=254, unique=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("last_digest_sent_at", models.DateTimeField(blank=True, null=True)),
            ],
            options={
                "ordering": ["email"],
            },
        ),
    ]
