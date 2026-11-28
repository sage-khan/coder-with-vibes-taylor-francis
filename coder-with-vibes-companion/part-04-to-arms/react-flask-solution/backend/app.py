"""Client-tracking backend, Chapter 21's worked example.

Two endpoints, per the chapter's own Situation and Mission:

  GET  /clients                    every client, with a server-computed
                                    `overdue` boolean
  POST /clients/<id>/contact       records a new contact event and updates
                                    the client's last-contact timestamp,
                                    both writes in a single transaction

Run directly with `python app.py` (uses DATABASE_URL, defaulting to a local
SQLite file) or behind the Dockerfile/docker-compose.yml pairing, which
points DATABASE_URL at the real Postgres service the chapter specifies as
the deliberate database choice.
"""

from datetime import datetime, timezone

from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from models import Client, ContactEvent, db


def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)

    db.init_app(app)
    # The React dev server runs on a different port. Small internal tool, not a public API.
    CORS(app)

    with app.app_context():
        db.create_all()

    register_routes(app)
    return app


def register_routes(app):
    @app.route("/health", methods=["GET"])
    def health():
        return {"status": "ok"}

    @app.route("/clients", methods=["GET"])
    def list_clients():
        overdue_days = app.config["OVERDUE_DAYS"]
        clients = Client.query.order_by(Client.name).all()
        return jsonify([c.to_dict(overdue_days) for c in clients])

    @app.route("/clients/<int:client_id>/contact", methods=["POST"])
    def log_contact(client_id):
        # Read the clock once, before the transaction opens, and reuse the
        # same value for both writes. Calling it twice would stamp two
        # different timestamps onto what is conceptually one event.
        now = datetime.now(timezone.utc)
        with db.session.begin():
            client = db.session.get(Client, client_id)
            if client is None:
                return {"error": "client not found"}, 404
            db.session.add(ContactEvent(client_id=client_id, contacted_at=now))
            client.last_contacted_at = now
        return {"status": "ok", "last_contacted_at": client.last_contacted_at.isoformat()}

    @app.route("/seed", methods=["POST"])
    def seed_route():
        if not app.config.get("ENABLE_SEED_ROUTE"):
            return {"error": "seed route disabled"}, 403
        # Imported here, not at module level, to keep the CLI script
        # (seed_data.py run directly) and the app import cleanly separate.
        from seed_data import seed

        count = seed()
        return {"status": "seeded", "count": count}


if __name__ == "__main__":
    # Only builds an app (and only then touches the database) when this
    # file is run directly, e.g. `python app.py`. Deliberately not built
    # at module level: gunicorn's production entry point lives in
    # wsgi.py instead, so importing create_app from this module (as the
    # test suite does) never has the side effect of also connecting to
    # whatever DATABASE_URL happens to be set in the environment.
    dev_app = create_app()
    dev_app.run(host="0.0.0.0", port=5000, debug=True)
