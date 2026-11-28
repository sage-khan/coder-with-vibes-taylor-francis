"""Database models for the client-tracking app.

Two tables, matching Chapter 21's Situation and Mission exactly: a client
has many contact events, and the relational database's transaction
guarantee is the whole reason it was chosen over something simpler.
"""

from datetime import datetime, timedelta, timezone

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Client(db.Model):
    __tablename__ = "clients"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    last_contacted_at = db.Column(db.DateTime(timezone=True), nullable=True)

    contact_events = db.relationship(
        "ContactEvent", backref="client", cascade="all, delete-orphan"
    )

    def to_dict(self, overdue_days):
        return {
            "id": self.id,
            "name": self.name,
            "last_contacted_at": (
                self.last_contacted_at.isoformat() if self.last_contacted_at else None
            ),
            "overdue": is_overdue(self.last_contacted_at, overdue_days),
        }


class ContactEvent(db.Model):
    __tablename__ = "contact_events"

    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("clients.id"), nullable=False)
    contacted_at = db.Column(db.DateTime(timezone=True), nullable=False)


def is_overdue(last_contacted_at, overdue_days):
    """A client is overdue if it's never been contacted, or its last
    contact is older than the configured threshold. Computed here, in
    exactly one place, so the frontend never has to recalculate it (and
    risk disagreeing with the server) per Chapter 21's "no duplicated
    source of truth" instinct.
    """
    if last_contacted_at is None:
        return True
    # SQLite does not preserve timezone information, so a timestamp that
    # went in timezone-aware can come back naive. Normalize before
    # comparing rather than assuming which one you got, otherwise this
    # line raises TypeError on SQLite and works fine on Postgres, which
    # is exactly the kind of bug that only shows up in production.
    if last_contacted_at.tzinfo is None:
        last_contacted_at = last_contacted_at.replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - last_contacted_at) > timedelta(
        days=overdue_days
    )
