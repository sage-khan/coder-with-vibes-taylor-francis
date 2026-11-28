# Django Starter: Research Digest (Chapter 22, "Django Unchained")

The scaffold for Chapter 22's DRILL: build a small tool that polls a handful of RSS feeds on a schedule, stores new items, and emails a daily digest of what's new, with no manual triggering.

This starter runs. Migrations apply, the feed list page loads, the Django admin works. What's missing is the actual chapter content: the idempotent feed-polling task, the digest email task, and the HTMX "add feed" view. Those are stubs with `# TODO` comments explaining exactly what to build. A complete reference implementation lives alongside this one at `../django-solution/`, don't look until you've had a real attempt.

## Architecture, already decided for you

This app's stack and data-layer choices are the chapter's own point, not something the DRILL is asking you to re-derive from scratch:

- **Django + server-rendered templates + HTMX**, not a client-side framework. Small pieces of the page update by swapping in an HTML fragment from the server, contrast this with Chapter 21's React/Flask app, which manages a separate copy of state client-side.
- **Celery background tasks**, not inline work during a web request. Fetching feeds and composing an email are slow, schedulable operations with no business blocking a user-facing request.
- **`FeedItem.raw_data` is a `JSONField`**, not a fixed set of relational columns, because each feed entry's shape genuinely varies by source. `Feed` and `Subscriber` are plain relational models, because their shape doesn't vary. Both choices are already made in `feeds/models.py`, look at how the migrations (`feeds/migrations/`) keep the relational and document-shaped parts of the schema in separate, reviewable files.

## What you need to build

1. **`feeds/tasks.py`, `poll_feed`**: fetch one feed with `feedparser.parse`, store each entry as a `FeedItem`. Must be idempotent, running it twice against the same feed should not create duplicate rows. The TODO comment in the file has the chapter's own minimal snippet to work from.
2. **`feeds/tasks.py`, `send_daily_digest`**: for each active `Subscriber`, collect new `FeedItem`s since their last digest, and email a summary using Django's console email backend (already configured, no real SMTP account needed). A starting template for the email body is already at `feeds/templates/feeds/digest_email.txt`.
3. **`feeds/views.py`, `add_feed`**: handle the add-feed form's POST, create the `Feed`, and return the HTMX fragment (`feeds/templates/feeds/partials/feed_list_fragment.html`) on an HTMX request, or redirect on a plain one. The template side (`feeds/templates/feeds/feed_list.html`) is already wired up with `hx-post`/`hx-target`/`hx-swap`, this view is the only missing piece.

`poll_all_feeds` (fans `poll_feed` out across every registered `Feed`) and the Celery beat schedule in `digest_project/settings.py` are already implemented, since the point of this DRILL is the three items above, not the scheduling plumbing around them.

## Running it locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the feed list (loads fine, the add-feed form just doesn't do anything until you implement `add_feed`) and `http://127.0.0.1:8000/admin/` for the admin.

## Running the tests

```bash
python manage.py test feeds
```

Out of the box this passes with some tests skipped, not failed, `feeds/tests.py` marks the tests for `poll_feed` and `add_feed` with `@skip(...)` and a TODO pointing at the stub they cover. As you implement each stub, delete the matching `@skip(...)` line and re-run; the test should go from skipped to passing with no other changes needed.

## Verification (once `poll_feed` is implemented)

This is the chapter's own DRILL Verification step: trigger `poll_feed` twice in a row with the same feed and confirm it behaves idempotently, no duplicate records. After removing the `@skip` on `PollFeedTests.test_poll_feed_is_idempotent`:

```bash
python manage.py test feeds.tests.PollFeedTests.test_poll_feed_is_idempotent
```

or manually, against a real database you can inspect:

```bash
python manage.py shell -c "
from feeds.models import Feed, FeedItem
from feeds.tasks import poll_feed

feed = Feed.objects.create(name='Local Test Feed', url='https://example.com/local-test.xml')
print('Run 1:', poll_feed(feed.id), '| count:', FeedItem.objects.count())
print('Run 2:', poll_feed(feed.id), '| count:', FeedItem.objects.count())
"
```

The `FeedItem` count printed after Run 1 and Run 2 should be identical. If it isn't, `poll_feed` is creating duplicates instead of updating existing rows, check that it's using `update_or_create` keyed on `(feed, external_id)` rather than `create`.

## Running it with Docker

```bash
docker compose up --build
```

Starts Redis, the web app, a Celery worker, and Celery beat together. The worker and beat containers will run fine, they just won't do anything useful yet, since the tasks they call are stubs.
