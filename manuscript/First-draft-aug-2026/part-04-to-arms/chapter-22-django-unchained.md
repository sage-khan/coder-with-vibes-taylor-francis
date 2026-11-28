# Chapter 22: Django Unchained

**Gist:**
- *A second full Build Order, deliberately different stack, data shape, and architecture, proof the principles transfer rather than a memorized recipe.*
- *Django's own opinionated project-and-app structure, `manage.py`, `settings.py`, and a self-contained app folder, is Chapter 11's universal directory question answered a stricter way, worth knowing before you're inside it.*
- *A document-shaped column chosen this time, on purpose, because the data is genuinely variable in shape, and the reasoning behind it matters more than the engine's name.*
- *Server-rendered HTMX and Celery background workers contrast directly against Chapter 21's client-side React and synchronous API calls.*

> "The D is silent." - Django, Django Unchained (2012)

A second trial only teaches you something new if it's genuinely different from the first, not the same lesson repeated in a different costume. This walkthrough is deliberately built to diverge from Chapter 21's, in stack, in data shape, and in architecture, because the point of building two full projects in this book isn't repetition, it's proof that the principles transfer across genuinely different problems, rather than a single memorized recipe.

### A Different Way to Build

Situation and Mission: a small team wants a personal research-digest tool, pulling from a handful of RSS feeds and generating a single readable email summary once a day, rather than everyone separately checking a dozen sites. Done means: feeds get polled on a schedule, new items get stored, and a digest email goes out daily with a short summary of what's new, without anyone manually triggering any of it.

Execution diverges sharply from Chapter 21 here, and that divergence is the actual point of this chapter. The stack is Django this time, chosen for its batteries-included approach to exactly the kind of scheduled, background-driven application this project actually is. The data-layer choice is where this chapter earns its keep. Each feed item arrives with a genuinely variable, nested shape depending on its source. Some feeds carry rich metadata, images, and categories. Others are barely more than a title and a link. Forcing all of that into a fixed set of columns means either a table full of nulls or a migration every time a new feed shows up with a field nobody anticipated. The reflex answer is a document store, and it's the right instinct about the data. It is not automatically the right answer about the system, because the other half of this application, the feeds themselves and the subscriber list, is boringly relational and does want foreign keys and transactions.

So the deliberate choice here is Postgres with a JSONB column: the item's raw payload stored as a document, schemaless, indexed on the fields that actually get queried, sitting inside a relational table that still gives `Feed` and `Subscriber` proper constraints. That is a genuine decision, not a default. It says the variable-shaped part of the data gets document semantics and the structured part keeps relational guarantees, in one engine, without running a second database to serve one column. Chapter 20's decision table was making exactly this point: the right storage follows from what the data actually looks like, and "document" and "relational" are properties of a field, not always of a whole system.

Django imposes its own directory structure more than Flask ever did in Chapter 21, and knowing the shape before you're inside it, rather than discovering it file by file, is worth a paragraph on its own. `django-admin startproject` creates a project directory holding `settings.py` (all project-wide configuration, including `INSTALLED_APPS`, the list of every app this project actually uses) and the project's own `urls.py`, the top-level router. Everything else lives inside one or more apps, Django's own word for a self-contained, reusable module, `feeds/` here, holding this project's actual work: `models.py` for `Feed`, `FeedItem`, and `Subscriber`, `views.py` for the HTMX-rendering request handlers, `urls.py` for that app's own routes (included into the project's top-level `urls.py` rather than duplicating it), `tasks.py` for the Celery background jobs this section is about to show, and `migrations/`, generated automatically by `python manage.py makemigrations` every time a model changes, each one a small, reviewable, version-controlled file recording exactly what changed in the schema and when. `manage.py` itself, sitting at the project root, is the command-line entry point for everything, running the dev server, applying migrations, opening a shell with your models already imported. None of this is arbitrary. It's Django's own opinionated answer to Chapter 11's universal directory question, imposed for you rather than decided by you, which is exactly the tradeoff named in this chapter's own architecture contrast below.

> **PIT STOP:** run `django-admin startproject` in an empty directory and read every file it created, including the ones that look like boilerplate. Then say what each one is for. Framework conventions stop feeling arbitrary the moment you have read the files instead of inheriting them.

The architecture contrast matters just as much as the data-layer contrast. Chapter 21 built a single-page React frontend talking to a Flask API, with state managed client-side. This project instead uses Django's server-rendered templates enhanced with HTMX, where small pieces of a page update by requesting a fragment of HTML from the server and swapping it into place, rather than a client-side framework managing a separate copy of application state. Feed polling and digest generation run as background tasks via Celery, not inline with a web request, since fetching a dozen external feeds and composing an email is exactly the kind of slow, schedulable work that has no business blocking a user-facing request the way it would if you tried to run it synchronously.

A minimal Celery task for polling a single feed looks like this:

```python
@shared_task
def poll_feed(feed_id):
    feed = Feed.objects.get(id=feed_id)
    parsed = feedparser.parse(feed.url)
    for entry in parsed.entries:
        FeedItem.objects.update_or_create(
            feed=feed,
            external_id=entry.get("id", entry.link),
            defaults={"raw_data": dict(entry), "fetched_at": timezone.now()},
        )
```

Notice that `raw_data` stores each entry's genuinely variable structure directly rather than trying to force every possible feed format into a fixed set of relational columns, exactly the document-shaped flexibility this data actually needed. The task is idempotent by design, `update_or_create` means running it twice for the same feed doesn't create duplicate entries, which matters considerably once this task is running on an unattended schedule rather than being triggered once by a human who'd notice a duplicate.

> "Everything can look like a failure in the middle." - Rosabeth Moss Kanter, Harvard Business Review, 2009

Django's migrations handle schema evolution for the parts of this app that are genuinely relational, the `Feed` model itself, subscriber records, and each migration is a small, version-controlled, reviewable file describing exactly how the schema changed and why, which is the ORM-and-migrations discipline this chapter is specifically responsible for teaching that Chapter 21's walkthrough didn't need to.

The digest itself is the other half of this application and the half that actually delivers the value, so it deserves the same treatment the poller got. It runs on a schedule via Celery Beat rather than being triggered by anything a user does:

```python
@shared_task
def send_daily_digest():
    since = timezone.now() - timedelta(days=1)
    items = (FeedItem.objects
             .filter(fetched_at__gte=since)
             .select_related("feed")
             .order_by("feed__title", "-fetched_at"))
    if not items:
        return "nothing new"
    body = render_to_string("digest.html", {"items": items, "since": since})
    for subscriber in Subscriber.objects.filter(active=True):
        send_mail(
            subject=f"Your digest, {len(items)} new items",
            message=strip_tags(body),
            html_message=body,
            from_email=settings.DIGEST_FROM,
            recipient_list=[subscriber.email],
        )
    return f"sent {len(items)} items to {Subscriber.objects.filter(active=True).count()}"
```

`select_related("feed")` is the line that stops this from being an N+1 query, where rendering a hundred items quietly fires a hundred and one separate database queries because the template touches `item.feed.title` on every row. It is the single most common performance bug in ORM code, in any framework, in any language, and it is invisible until you look at the query log. Django will happily let you write the slow version, and so will an agent. The early return on an empty result set is the second thing worth noticing: a digest email that says "nothing new" every morning is how a useful tool trains its own users to ignore it.

Administration and Logistics, for a project with background workers, is genuinely harder than it was in Chapter 21, and the difference is worth naming rather than glossing. Chapter 21 deployed one process. This deploys three that all have to be running for the system to work: the web server, the Celery worker, and Celery Beat, plus Redis or RabbitMQ as the broker between them. The failure mode nobody anticipates on a first deployment is that the web app stays up, looks perfectly healthy, serves pages fine, and the worker has been dead for two days, so no feeds have been polled and no digests have gone out and nothing anywhere reported a problem. That is why the health check for this application cannot just be "does the web server respond."

Command and Signal, then, has to watch the part that can fail silently. The concrete version is a `last_successful_poll` timestamp written by the poller and checked by monitoring, so "no feed has been polled in six hours" becomes an alert rather than a discovery. Celery's own task-failure signal should log to the same place the web app logs to, not to a separate stream nobody has a tab open on. And the digest task should record what it sent, per run, because "did the Tuesday digest actually go out" is the first question anyone will ask and you want it to have an answer that is not "probably."

Set the two chapters side by side and the point of building twice lands. Chapter 21 chose a relational schema, a client-side frontend, and synchronous requests, and its hardest question was making one write atomic. This one chose a JSONB column inside a relational schema, server-rendered fragments, and scheduled background work, and its hardest question was making a process that nobody is watching fail loudly. Same framework, same four movements, entirely different answers, which is exactly what a framework is supposed to do. If both projects had come out looking the same, the Build Order would be a template rather than a way of thinking, and templates are what this book has spent thirty-two chapters arguing against.

---

## DRILL

**Objective:** Build this chapter's feed-digest tool, or a structurally similar one, and specifically justify why its data-layer and architecture choices differ from Chapter 21's.

**Manual Drive:** Write a Build Order for a small tool where the underlying data is genuinely variable in shape (log ingestion from multiple sources, a review-aggregation tool, anything where different records naturally have different fields), and implement it using Django, a document-oriented data layer, and at least one background task handling something that shouldn't run inline with a web request.

**Verification:** Trigger your background task twice in a row with the same input and confirm it behaves idempotently, no duplicate records, the way the feed-polling example above was specifically designed to.

**Auto Cruise:** Ask an AI agent to build the same tool, and specifically check whether it defaulted back to a relational schema out of habit, or actually reasoned about the data's genuinely variable shape the way this chapter did.

**Stretch:** Write one migration by hand for the relational portion of your app (subscriber records, for instance), and explain in two sentences what would break if that migration were applied to a production database with existing data, without a corresponding data-migration step.

---

## NOTES

1. Tarantino, Q. (Director), *Django Unchained* (2012), The Weinstein Company; the "the D is silent" line quoted from the film's dialogue.
2. Apple Computer, "Think Different" advertising campaign, 1997, from the campaign's own narrated copy.
3. Kanter, R. M. (2009, August 6). "Change Is Hardest in the Middle." *Harvard Business Review*, hbr.org, where the line is stated as Kanter's Law (accessed 2026-08-07 15:20).
