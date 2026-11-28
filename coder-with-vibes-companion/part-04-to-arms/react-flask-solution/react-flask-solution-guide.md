# Client Check-In Tracker, Solution

A complete reference implementation of Chapter 21's ("The First Quest") worked example: a small internal tool that tracks which client accounts are overdue for a check-in call. React frontend, Flask backend, a relational database chosen specifically for the transaction guarantee described in the chapter.

If you're doing the DRILL yourself, build your own version first (see the chapter's Manual Drive) or start from `../react-flask-starter/` before reading this. This directory is the answer key, not the starting point.

## What it is

- `GET /clients`: every client, their last-contact date, and a server-computed `overdue` boolean. The overdue threshold is configurable (`OVERDUE_DAYS`, default 14 days) rather than hardcoded, so it lives in one place and can change without a code edit. See `backend/config.py`.
- `POST /clients/<id>/contact`: records a new contact event and updates the client's `last_contacted_at`, both writes inside a single database transaction, exactly as the chapter's own snippet specifies (`backend/app.py`, `log_contact`).
- A React frontend that fetches the client list once into a single piece of state, never recalculates `overdue` itself, and renders each row through a `ClientRow` component with the accessibility treatment the chapter asks for: the overdue flag pairs color with a text label and an icon, every interactive element has a visible keyboard focus state, and the table collapses into a stacked layout on a narrow screen instead of just getting cut off.

## Running it locally, no Docker

You need Python 3.10+ and Node 18+.

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

This starts the Flask dev server on `http://localhost:5000`, backed by a local SQLite file created automatically. Flask resolves the relative `sqlite:///dev.db` URI against its instance folder, so the actual file lands at `backend/instance/dev.db`, not `backend/dev.db`. `python app.py` is the dev entry point; it deliberately only builds the app when run directly (see the comment at the bottom of `app.py`) so importing `create_app` elsewhere, the test suite included, never has the side effect of also connecting to whatever `DATABASE_URL` happens to be set. The database is empty on first run; seed it with either:

```bash
curl -X POST http://localhost:5000/seed
```

or, from the `backend/` directory with the virtualenv active:

```bash
python seed_data.py
```

Copy `backend/.env.example` to `backend/.env` to override `DATABASE_URL`, `OVERDUE_DAYS`, or `ENABLE_SEED_ROUTE`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

This starts the Vite dev server on `http://localhost:5173` and points at `http://localhost:5000` by default (see `frontend/.env.example`, copy it to `.env` to change it). Open `http://localhost:5173` in a browser; the backend must already be running.

## Running it with Docker Compose

The chapter's actual database choice is Postgres, not SQLite, made specifically for the transaction guarantee, so `docker-compose.yml` wires up a real Postgres service rather than the SQLite fallback used for the zero-setup local run above.

```bash
docker compose up --build
```

- Frontend: `http://localhost:8080`
- Backend: `http://localhost:5000`
- Postgres: `localhost:5432` (user, password, and database are all `client_tracker`)

The database is empty on first run here too; seed it the same way:

```bash
curl -X POST http://localhost:5000/seed
```

Both the backend and frontend containers run as non-root users (`app` in the backend image, the built-in `nginx` user via the `nginxinc/nginx-unprivileged` base image in the frontend). The frontend is a multi-stage build: a Node stage compiles the static bundle, and the runtime stage is plain nginx with no Node toolchain in it at all.

## Verification: confirming the transaction guarantee actually holds

Chapter 21's DRILL Verification step is specific about what "tested" means here: not just confirming the endpoint returns 200 on the happy path, but deliberately breaking it partway through and confirming *neither* write persists, not just that the first one succeeded and the second one happened to also work.

`backend/tests/test_contact_transaction.py` does exactly this, automatically:

1. **Invalid client ID.** `POST /clients/999999/contact` returns 404 before either write is attempted. Trivial, but worth asserting rather than assuming.
2. **Forced failure mid-transaction.** The test monkeypatches `Client.__setattr__` so that assigning `last_contacted_at` raises, which lands the failure at exactly the right moment: after the `ContactEvent` has been staged with `db.session.add` but before anything commits. If the `with db.session.begin():` block's transaction guarantee works, the staged `ContactEvent` and the client update roll back together. The test asserts the `ContactEvent` count is unchanged and `last_contacted_at` is unchanged after the forced failure, which is exactly the "neither write persists" condition the DRILL asks for.

   The failure gets injected on the attribute setter rather than on the clock for a reason worth noticing: `log_contact` reads the clock once, before the transaction opens, and reuses that single value for both writes, so there is no second clock call to break. Two calls would stamp two different timestamps onto what is conceptually one event, and `datetime.utcnow()` is deprecated as of Python 3.12 besides. `datetime.now(timezone.utc)` is the current form, and the columns are declared `db.DateTime(timezone=True)` to match.

Run it:

```bash
cd backend
source .venv/bin/activate  # if not already active
python -m pytest tests/ -v
```

Expected output: 3 passed (`test_log_contact_happy_path`, `test_log_contact_invalid_id_persists_nothing`, `test_log_contact_forced_failure_persists_neither_write`).

To see the same guarantee hold against the real Postgres database (not just the SQLite in-memory database the automated tests use), you can trigger the invalid-ID case manually against the running Docker Compose stack:

```bash
docker compose up -d
curl -X POST http://localhost:5000/seed
curl -i -X POST http://localhost:5000/clients/999999/contact   # expect 404, "client not found"
curl http://localhost:5000/clients                              # confirm the client count is unchanged
```

If you want to see the forced-exception case against Postgres specifically rather than the test suite's SQLite in-memory database, temporarily edit `backend/config.py`'s `TestConfig.SQLALCHEMY_DATABASE_URI` to point at the Compose Postgres service (`postgresql+psycopg2://client_tracker:client_tracker@localhost:5432/client_tracker`) and rerun `pytest tests/ -v`. This was done once during development to confirm Postgres behaves identically to SQLite here, since both are relational databases with the same transaction semantics, and the change is not left in place because it would make the test suite depend on Docker Compose being up.

## Notes

- The overdue threshold is 14 days by default. Change it with the `OVERDUE_DAYS` environment variable (see `backend/.env.example` and `docker-compose.yml`).
- The `POST /seed` route is dev-only, guarded by `ENABLE_SEED_ROUTE` (on by default; this is a small internal tool, not a public API). Set it to `false` if this ever needs to look more like a real deployment.
- `backend/wsgi.py` is the production entry point gunicorn uses (`wsgi:app`); `backend/app.py` run directly (`python app.py`) is the local dev entry point. They share the same `create_app()` factory in `app.py`; the split exists so importing the factory, e.g. from the test suite, never has the side effect of also building a second app against whatever `DATABASE_URL` happens to be in the environment.
