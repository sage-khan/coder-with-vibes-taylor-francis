"""Configuration for the client-tracking backend.

Chapter 21 asks for a "configurable threshold" for what counts as overdue.
That threshold is OVERDUE_DAYS below: any client whose last_contacted_at is
more than OVERDUE_DAYS ago (or who has never been contacted at all) is
flagged overdue by the GET /clients endpoint. It defaults to 14 days and can
be overridden with the OVERDUE_DAYS environment variable, see the README.
"""

import os

from dotenv import load_dotenv

load_dotenv()  # picks up a local .env file if one exists; no-op otherwise


class Config:
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///dev.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    OVERDUE_DAYS = int(os.environ.get("OVERDUE_DAYS", "14"))

    # Dev-only convenience route, POST /seed, that repopulates the database
    # with a handful of sample clients. On by default because this is a
    # small internal tool with no real deployment story beyond a single VPS,
    # but it can be switched off (docker-compose.yml does this for the
    # "closer to production" path) by setting ENABLE_SEED_ROUTE=false.
    ENABLE_SEED_ROUTE = os.environ.get("ENABLE_SEED_ROUTE", "true").lower() == "true"


class TestConfig(Config):
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    TESTING = True
    ENABLE_SEED_ROUTE = True
