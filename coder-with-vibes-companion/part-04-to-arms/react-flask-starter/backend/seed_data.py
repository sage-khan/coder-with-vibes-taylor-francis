"""Sample data so the app isn't empty on first run.

Usable two ways:
  - as a one-off script:      python seed_data.py
  - as the dev-only route:    POST /seed  (see app.py, guarded by
    Config.ENABLE_SEED_ROUTE)
"""

from datetime import datetime, timezone, timedelta

from models import Client, ContactEvent, db

# (name, days since last contact). None means "never contacted".
SAMPLE_CLIENTS = [
    ("Aurora Textiles", 2),
    ("Blue Harbor Logistics", 20),
    ("Cedar & Finch Design Co.", 45),
    ("Delta Grain Cooperative", None),
    ("Everline Manufacturing", 9),
    ("Foxglove Bookkeeping", 30),
]


def seed():
    """Wipe and repopulate the clients and contact_events tables."""
    ContactEvent.query.delete()
    Client.query.delete()

    now = datetime.now(timezone.utc)
    for name, days_since_contact in SAMPLE_CLIENTS:
        last_contacted_at = (
            now - timedelta(days=days_since_contact)
            if days_since_contact is not None
            else None
        )
        client = Client(name=name, last_contacted_at=last_contacted_at)
        db.session.add(client)
        if last_contacted_at is not None:
            db.session.flush()  # assigns client.id before it's referenced below
            db.session.add(
                ContactEvent(client_id=client.id, contacted_at=last_contacted_at)
            )

    db.session.commit()
    return len(SAMPLE_CLIENTS)


if __name__ == "__main__":
    from app import create_app

    app = create_app()
    with app.app_context():
        count = seed()
        print(f"Seeded {count} sample clients.")
