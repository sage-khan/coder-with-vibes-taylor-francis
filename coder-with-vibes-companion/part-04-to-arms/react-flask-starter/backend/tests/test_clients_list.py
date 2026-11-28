"""A small working example test, so the testing pattern is visible before
you're asked to write your own for the transactional endpoint below.

TODO (DRILL): once you've implemented POST /clients/<id>/contact in
app.py, add a test_contact_transaction.py next to this file that proves
the DRILL's Verification requirement: deliberately trigger a failure
partway through the transaction (an invalid client_id, or a forced
exception between the two writes) and assert that NEITHER write persists.
See ../../react-flask-solution/backend/tests/test_contact_transaction.py
for one way to do this (don't just copy it, understand why each assertion
is there, then write your own).
"""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app  # noqa: E402
from config import TestConfig  # noqa: E402
from models import Client, db  # noqa: E402


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.session.add(Client(name="Test Client"))
        db.session.commit()
    yield app
    with app.app_context():
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def test_list_clients_returns_seeded_client(client):
    response = client.get("/clients")

    assert response.status_code == 200
    body = response.get_json()
    assert len(body) == 1
    assert body[0]["name"] == "Test Client"
    # Never contacted yet, so this should be overdue by definition.
    assert body[0]["overdue"] is True
