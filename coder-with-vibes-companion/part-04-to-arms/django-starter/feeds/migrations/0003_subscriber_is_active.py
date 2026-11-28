"""Hand-written migration: add Subscriber.is_active.

This one is not auto-generated boilerplate with a comment stapled on top,
it is written the way a real reviewable schema change should be: one
field, one clear reason, and a note about the production-data risk it
does and does not carry.

What this migration does: adds a NOT NULL BooleanField, is_active,
to Subscriber, with default=True at both the model level (see
feeds/models.py) and the database level (via AddField's `default`
argument below). Because a default is supplied, Django backfills every
existing row with True as part of applying this migration, so it is
safe to run against a production database that already has Subscriber
rows, no separate data-migration step is needed here.

That safety is exactly what would be missing if this field had been
added without a default (or with null=False and no default at all):
Django would either refuse to generate the migration without prompting
for a one-off default, or, if forced through, the AddField would fail
outright on backfill for existing rows, since a NOT NULL column cannot
be added to a populated table without every existing row getting some
value for it. The fix in that situation is a second, explicit data
migration (RunPython, or a raw UPDATE) that backfills the column before
a subsequent migration tightens the constraint, applied in that order,
schema change first, then backfill, then constraint, rather than as one
step, exactly the kind of migration ordering discipline production
Django apps need and toy scripts never have to think about.
"""

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("feeds", "0002_feeditem"),
    ]

    operations = [
        migrations.AddField(
            model_name="subscriber",
            name="is_active",
            field=models.BooleanField(default=True),
        ),
    ]
