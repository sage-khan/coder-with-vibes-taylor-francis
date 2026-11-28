# Django Solution: Research Digest (Chapter 22, "Django Unchained")

A complete, runnable reference implementation of Chapter 22's DRILL: a small tool that polls a handful of RSS feeds on a schedule, stores new items, and emails a daily digest of what's new, with no manual triggering.

## Why this looks nothing like Chapter 21's app

Chapter 21 built a React frontend talking to a Flask API, client-side state, synchronous request/response, and a strictly relational schema (a client and its contact-log entries, a real transactional relationship worth protecting with foreign keys). This app makes the opposite call on every one of those axes, on purpose, because the underlying problem is genuinely different, not because either choice is the "better" one in general:

| | Chapter 21 (React/Flask) | Chapter 22 (this app) |
|---|---|---|
| Rendering | Client-side SPA, React owns a separate copy of application state | Server-rendered Django templates; HTMX swaps in HTML fragments, the page's DOM is the only state that exists |
| Request handling | Synchronous API calls, the request waits for the work | Celery background tasks (`poll_feed`, `send_daily_digest`); a web request never blocks on fetching a feed or sending mail |
| Data shape | Strictly relational, a client and its contact log are a real transactional pair | Deliberately not relational for feed content: each entry's shape varies by source, so `FeedItem.raw_data` is a JSONField holding the entry's own structure directly |
| Why | The data and the relationship between records were fixed and worth protecting | The data was genuinely variable, and there was no meaningful cross-record transaction to protect in the first place |

This is Chapter 20's decision table in practice: the right database and the right architecture depend on what the data and the workload actually look like, not on which stack got used last chapter.

## What's here

- `feeds/models.py`: `Feed` and `Subscriber` are plain relational models. `FeedItem.raw_data` is a `JSONField`, Django's built-in JSON column, so this runs on plain SQLite with no separate document database server to install, while still getting the document-shaped flexibility the chapter argues for. A `UniqueConstraint` on `(feed, external_id)` is what makes polling idempotent.
- `feeds/tasks.py`: `poll_feed` is the chapter's own snippet, expanded into a full task. `poll_all_feeds` fans it out across every registered `Feed`. `send_daily_digest` composes and sends one email per active subscriber, summarizing everything fetched since their last digest, using Django's console email backend locally (see below).
- `feeds/views.py` + `feeds/templates/feeds/`: server-rendered pages. The feed list page includes an "add feed" form that posts via HTMX (`hx-post`) and swaps in a re-rendered fragment (`feeds/templates/feeds/partials/feed_list_fragment.html`) on success, no full page reload, no client-side framework. The form also works with JavaScript off; the HTMX path is a faster version of the same endpoint, not a separate feature.
- `feeds/migrations/`: three small migrations. `0001_initial.py` covers the relational core (`Feed`, `Subscriber`). `0002_feeditem.py` covers `FeedItem` and its JSONB payload column separately, so the fixed-shape and variable-shape halves of the schema are never mixed in one reviewable migration. `0003_subscriber_is_active.py` is hand-written (not `makemigrations` output with a comment stapled on) and its docstring works through the Chapter 22 DRILL's Stretch question directly: what would break applying a migration like this to a production database with existing rows, and why a supplied `default` avoids that here.
- `digest_project/celery.py` + `CELERY_BEAT_SCHEDULE` in `digest_project/settings.py`: `poll_all_feeds` runs every 30 minutes, `send_daily_digest` runs once a day at 07:00, both on Celery beat's schedule, no human triggers either one.
- `docker-compose.yml`: four services, `web` (Django dev server), `worker` (Celery worker), `beat` (Celery beat), `redis` (the broker). `Dockerfile` is shared across the three Python services; only the command differs.

## Running it locally (no Docker)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the feed list, `http://127.0.0.1:8000/admin/` for the admin.

Background tasks need a broker. Either install and run Redis locally (`redis-server`) and then, in separate terminals:

```bash
celery -A digest_project worker --loglevel=info
celery -A digest_project beat --loglevel=info
```

or skip the broker entirely for local exploration and call the task functions directly, since they are plain Python functions decorated with `@shared_task`:

```bash
python manage.py shell -c "
from feeds.models import Feed
feed = Feed.objects.create(name='Example', url='https://example.com/feed.xml')
from feeds.tasks import poll_feed
print(poll_feed(feed.id))
"
```

## Running it with Docker

```bash
docker compose up --build
```

This starts Redis, the web app on `http://localhost:8000/`, a Celery worker, and Celery beat together. Feeds added through the web UI get polled on the schedule automatically, no separate step.

## Email locally

`EMAIL_BACKEND` defaults to Django's console backend (`digest_project/settings.py`), so `send_daily_digest` prints the composed email to whichever terminal is running the Celery worker instead of needing a real SMTP account. To send real mail, set `DJANGO_EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend` and the usual `EMAIL_HOST`/`EMAIL_PORT`/`EMAIL_HOST_USER`/`EMAIL_HOST_PASSWORD`/`EMAIL_USE_TLS` environment variables for your provider.

## Verification: confirm `poll_feed` is idempotent

This is exactly what the chapter's DRILL asks for: trigger the background task twice in a row with the same input and confirm no duplicate records.

Automated version (what actually shipped with this repo, mocks `feedparser.parse` so it runs offline):

```bash
python manage.py test feeds
```

`feeds/tests.py`'s `PollFeedTests.test_poll_feed_is_idempotent` calls `poll_feed` twice against the same two fixed entries and asserts `FeedItem.objects.count()` is 2 after both runs, not 4. This was run against this exact codebase; both runs land at count 2, the second run's task result reports `created: 0, updated: 2`.

Manual version, against a database you can inspect yourself:

```bash
python manage.py shell -c "
from unittest import mock
import feedparser
from feeds.models import Feed, FeedItem
from feeds.tasks import poll_feed

feed = Feed.objects.create(name='Local Test Feed', url='https://example.com/local-test.xml')
fake = feedparser.FeedParserDict({'entries': [
    feedparser.FeedParserDict({'id': 'a1', 'title': 'First Item', 'link': 'https://example.com/1'}),
]})

with mock.patch('feeds.tasks.feedparser.parse', return_value=fake):
    print('Run 1:', poll_feed(feed.id), '| count:', FeedItem.objects.count())
    print('Run 2:', poll_feed(feed.id), '| count:', FeedItem.objects.count())
"
```

Expected output: the count after Run 1 and after Run 2 is identical (1), and Run 2's result shows `created: 0`. If you swap the mock for a real feed URL instead (no `mock.patch`), the same logic applies, run `poll_feed(feed.id)` twice against the same live feed and the row count should not move between the two runs unless the feed itself published something new in between.

## A note on the Django admin

`FeedItemAdmin` exposes `raw_data` as a read-only field so you can inspect exactly what feedparser returned for any given entry, useful for seeing how much the shape actually varies between feeds, which is the entire justification for not forcing it into fixed columns.
