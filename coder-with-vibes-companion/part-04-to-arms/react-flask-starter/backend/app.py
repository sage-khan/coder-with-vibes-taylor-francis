"""Client-tracking backend, Chapter 21's DRILL starter.

GET /clients is fully implemented and working: every client, with a
server-computed `overdue` boolean.

POST /clients/<id>/contact is a stub. This is the DRILL: fill it in
yourself, following the chapter's own worked example (Chapter 21, "The
First Quest") and the Situation and Mission it lays out: recording a new
contact event and updating the client's last-contact timestamp are both
writes to real, related, relational tables, and the whole reason a
relational database was chosen for this app is the transaction guarantee
that lets you make both writes succeed or fail together.

Run with `python app.py` (uses DATABASE_URL, defaulting to a local SQLite
file) or behind the Dockerfile/docker-compose.yml pairing, which points
DATABASE_URL at a real Postgres service.
"""

from datetime import datetime  # noqa: F401  (needed once you implement log_contact)

from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from models import Client, ContactEvent, db  # noqa: F401  (ContactEvent needed once you implement log_contact)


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
        # TODO (DRILL): implement this endpoint for real. It needs to:
        #
        #   1. Look up the client by client_id. If it doesn't exist,
        #      return {"error": "client not found"}, 404, and do NOT
        #      touch the database further.
        #   2. Insert a new ContactEvent row for this client, with
        #      contacted_at set to the current UTC time.
        #   3. Update the client's own last_contacted_at to that same
        #      timestamp.
        #   4. Do steps 2 and 3 as a SINGLE database transaction: either
        #      both writes succeed, or neither does. Chapter 21 has the
        #      exact minimal version of this endpoint, built around
        #      `with db.session.begin(): ...`. Read that section before
        #      writing this.
        #   5. Return {"status": "ok", "last_contacted_at": <isoformat>}.
        #
        # Once it's implemented, the DRILL's own Verification step asks
        # you to prove the transaction guarantee actually holds:
        # deliberately trigger a failure partway through (an invalid ID,
        # a forced exception) and confirm NEITHER write persists, not
        # just that the first one succeeded and the second one happened
        # to also work. Consider writing that as an automated test, the
        # same way ../react-flask-solution/backend/tests/ does it, rather
        # than only checking it by hand once.
        return {"error": "not implemented yet, see the TODO in app.py"}, 501

    @app.route("/seed", methods=["POST"])
    def seed_route():
        if not app.config.get("ENABLE_SEED_ROUTE"):
            return {"error": "seed route disabled"}, 403
        from seed_data import seed

        count = seed()
        return {"status": "seeded", "count": count}


if __name__ == "__main__":
    # Only builds an app (and only then touches the database) when this
    # file is run directly, e.g. `python app.py`. The production entry
    # point is wsgi.py, so importing create_app elsewhere (a test suite,
    # for instance, once you've added one for your own log_contact
    # implementation) never has the side effect of also connecting to
    # whatever DATABASE_URL happens to be set in the environment.
    dev_app = create_app()
    dev_app.run(host="0.0.0.0", port=5000, debug=True)
