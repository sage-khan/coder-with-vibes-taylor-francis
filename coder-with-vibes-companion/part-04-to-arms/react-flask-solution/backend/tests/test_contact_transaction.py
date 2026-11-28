"""Tests for POST /clients/<id>/contact, specifically the transaction
guarantee Chapter 21's DRILL Verification step asks for:

    "Deliberately trigger a failure partway through your transactional
    endpoint (an invalid ID, a forced exception) and confirm neither write
    persists, not just that the first one succeeded and the second one
    happened to also work."

Two failure modes are covered here:

  1. An invalid client_id: the endpoint returns 404 before either write is
     attempted. Trivial to confirm nothing persists, but worth asserting
     explicitly rather than assuming.

  2. A forced exception partway through the transaction, after the
     ContactEvent insert has been added to the session but before the
     client's last_contacted_at update completes. This is the case that
     actually tests the transaction guarantee: it proves the ContactEvent
     insert is rolled back too, not left half-committed.
"""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app  # noqa: E402
from config import TestConfig  # noqa: E402
from models import Client, ContactEvent, db  # noqa: E402


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        client = Client(name="Test Client")
        db.session.add(client)
        db.session.commit()
        client_id = client.id
    app.config["TEST_CLIENT_ID"] = client_id
    yield app
    with app.app_context():
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def test_log_contact_happy_path(app, client):
    client_id = app.config["TEST_CLIENT_ID"]

    response = client.post(f"/clients/{client_id}/contact")

    assert response.status_code == 200
    body = response.get_json()
    assert body["status"] == "ok"
    assert body["last_contacted_at"] is not None

    with app.app_context():
        db_client = db.session.get(Client, client_id)
        assert db_client.last_contacted_at is not None
        events = ContactEvent.query.filter_by(client_id=client_id).all()
        assert len(events) == 1


def test_log_contact_invalid_id_persists_nothing(app, client):
    with app.app_context():
        events_before = ContactEvent.query.count()

    response = client.post("/clients/999999/contact")

    assert response.status_code == 404

    with app.app_context():
        events_after = ContactEvent.query.count()
        assert events_after == events_before


def test_log_contact_forced_failure_persists_neither_write(app, client, monkeypatch):
    """Force an exception after the ContactEvent insert is staged but
    before the transaction commits, by making the assignment to
    client.last_contacted_at raise. If the transaction guarantee in
    app.py's `with db.session.begin():` block works, both the staged
    ContactEvent and the client update roll back together, and the
    database ends up exactly as it started.

    The failure is injected on the Client model's attribute setter rather
    than on the clock, because log_contact reads the clock exactly once,
    before the transaction opens, so there is no second call to fail on.
    """
    client_id = app.config["TEST_CLIENT_ID"]

    def boom(self, name, value):
        if name == "last_contacted_at":
            raise RuntimeError("forced failure partway through the transaction")
        object.__setattr__(self, name, value)

    monkeypatch.setattr(Client, "__setattr__", boom)

    with app.app_context():
        events_before = ContactEvent.query.count()
        db_client_before = db.session.get(Client, client_id)
        last_contacted_before = db_client_before.last_contacted_at

    with pytest.raises(RuntimeError):
        client.post(f"/clients/{client_id}/contact")

    with app.app_context():
        events_after = ContactEvent.query.count()
        db_client_after = db.session.get(Client, client_id)

        # Neither write persisted: the ContactEvent row was never
        # committed, and the client's last_contacted_at is unchanged.
        assert events_after == events_before
        assert db_client_after.last_contacted_at == last_contacted_before
