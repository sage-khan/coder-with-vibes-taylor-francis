# Part IV Drills: To Arms!

Part IV (Chapters 19-26) is the building part. Its two chapters with a concrete, buildable stack (Chapter 21's client-tracking app, Chapter 22's feed-digest tool) already have full starter and solution code as siblings of this directory, not duplicated here:

- `../react-flask-starter/` and `../react-flask-solution/`: Chapter 21's Flask + SQLAlchemy + React app, the transactional `POST /clients/<id>/contact` endpoint as the DRILL.
- `../django-starter/` and `../django-solution/`: Chapter 22's Django + Celery + HTMX feed-digest tool, `poll_feed` and `send_daily_digest` as the DRILL.
- `../../notebooks/ch20-database-decision-table.ipynb`: Chapter 20's relational-versus-document-versus-key-value decision table, built and timed against the same synthetic dataset three different ways.
- `../../.github/workflows/`: the lint-and-test-on-PR, build-and-tag-on-merge CI pipelines for both apps, satisfying Chapter 24's own DRILL.

Chapters 19, 23, 25, and 26 are intentionally stack-agnostic (system design, testing philosophy, technical debt, and cost/scaling governance), so their DRILLs are worked against whichever real project you already have, not against a stack this repository would have to pick for you.
