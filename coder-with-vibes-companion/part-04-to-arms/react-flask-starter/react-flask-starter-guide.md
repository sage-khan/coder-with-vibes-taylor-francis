# Client Check-In Tracker, Starter

This is the scaffold for Chapter 21's ("The First Quest") DRILL: a small internal tool that tracks which client accounts are overdue for a check-in call. React frontend, Flask backend, Postgres as the actual database choice (SQLite for zero-setup local runs).

It's incomplete on purpose, not broken. It runs, the server starts, `GET /clients` works, and the page loads. What's missing is the one thing the chapter's whole worked example is actually about: the transactional `POST /clients/<id>/contact` endpoint, plus the frontend wiring and accessibility pass that go with it.

If you get stuck or want to check your work, `../react-flask-solution/` is the complete reference implementation. Try building this yourself first, that's the point of the DRILL.

## What's already done

- `GET /clients`: every client, their last-contact date, and a server-computed `overdue` boolean, using a configurable threshold (`OVERDUE_DAYS`, default 14 days, see `backend/config.py`).
- A React frontend that fetches that list once into a single piece of state and renders it as a table via a `ClientRow` component.
- The database models (`Client`, `ContactEvent`), the seed data, the Dockerfiles, and `docker-compose.yml`.

## What you need to build (the DRILL)

1. **`backend/app.py`, the `log_contact` function.** Currently returns a `501 Not Implemented` stub. Read the `TODO` comment there, then Chapter 21 itself, and implement the endpoint: look up the client, return 404 if it doesn't exist, insert a `ContactEvent`, update the client's `last_contacted_at`, and do the insert-and-update as a single database transaction so a failure partway through can't leave the two tables disagreeing.

2. **`frontend/src/App.jsx`, the `handleLogContact` function.** Currently just logs a warning to the console. Wire it up to call your new endpoint, then re-fetch the client list so the UI reflects the server's own state rather than a locally-recalculated guess.

3. **The accessibility pass (DRILL Stretch).** `frontend/src/components/ClientRow.jsx` and `frontend/src/App.css` both have `TODO` comments marking three specific gaps the chapter calls out: the overdue flag is color-only right now (add a text label and icon alongside it, not instead of it), the "Log Contact" button has no per-client accessible label, and there's no visible keyboard focus state anywhere yet.

4. **Verification.** Once `log_contact` is implemented, prove the transaction guarantee actually holds. The DRILL's own Verification step is specific about this: deliberately trigger a failure partway through (an invalid client ID, or a forced exception between the two writes) and confirm that neither write persists, not just that the endpoint returns the right status code. `backend/tests/test_clients_list.py` shows the testing pattern already in use here; add a `test_contact_transaction.py` alongside it once you're ready. `../react-flask-solution/backend/tests/test_contact_transaction.py` shows one complete way to write that test, worth reading after you've written your own, not before.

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

Starts the Flask dev server on `http://localhost:5000`, backed by a local SQLite file created automatically at `backend/instance/dev.db` (Flask resolves the relative `sqlite:///dev.db` URI against its instance folder). Seed it:

```bash
curl -X POST http://localhost:5000/seed
```

or `python seed_data.py` from the `backend/` directory with the virtualenv active.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Starts the Vite dev server on `http://localhost:5173`, pointing at `http://localhost:5000` by default (override via `frontend/.env`, copy `frontend/.env.example` to start). The backend must already be running.

## Running it with Docker Compose

```bash
docker compose up --build
curl -X POST http://localhost:5000/seed
```

- Frontend: `http://localhost:8080`
- Backend: `http://localhost:5000`
- Postgres: `localhost:5432` (user, password, and database are all `client_tracker`)

If you already have `../react-flask-solution/` running via Docker Compose at the same time, these will collide on the same host ports (5000, 5432, 8080). Stop one stack before starting the other, or edit the port mappings in one of the two `docker-compose.yml` files.

## Notes

- `backend/wsgi.py` is the production entry point gunicorn uses; `python app.py` is the local dev entry point. Both share the same `create_app()` factory in `app.py`.
- The `POST /seed` route is dev-only, guarded by `ENABLE_SEED_ROUTE` (on by default).
