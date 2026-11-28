# Chapter 21: The First Quest

**Gist:**
- *A full Build Order worked start to finish: a real problem statement, a relational database chosen as a decision, real endpoint and transaction code.*
- *CRUD, Create, Read, Update, Delete, mapped onto real HTTP verbs and a real folder tree, not just named as an acronym.*
- *UI/UX essentials taught while actually building the screen, not as a separate design chapter: hierarchy, accessibility, and honest color-plus-label status flags.*
- *The same driver-level standard as everything else in this book, enough to know good from bad and brief an AI agent on which one you want.*

> "The cave you fear to enter holds the treasure you seek." - Joseph Campbell

Every real quest starts with someone stating the actual problem before anyone picks up a weapon, and this walkthrough holds to that order deliberately, because skipping it is exactly the habit this book has spent twenty chapters trying to break. Situation and Mission, first: a small team needs a shared way to track which of their client accounts are overdue for a check-in call, currently kept, badly, in a spreadsheet that's usually a week out of date by the time anyone reads it. Done means: a simple web app where anyone on the team can see every client, when they were last contacted, and get a clear visual flag on anything overdue past a configurable threshold.

Execution comes next. The stack is React for the frontend and Flask for the backend, chosen here specifically because it's a small, well-understood, well-documented pairing that won't fight you while you're learning the pattern, not because it's the only correct choice for this problem. The database choice is relational, Postgres specifically, made as a decision rather than a default: clients and contact-log entries are genuinely related records, a client has many contact entries, and you want the guarantee that recording a new contact and updating the "last contacted" summary either both happen or neither does, which is exactly what a relational database's transaction guarantee is for. Administration and Logistics: this is a small internal tool, open source doesn't meaningfully apply, the repository follows Chapter 11's structure exactly, and it deploys to a single small VPS of the kind Chapter 7 had you stand up by hand. Command and Signal: one person owns the schema, changes go through the PR discipline from Chapter 11, and the app logs every contact-update event so anyone can audit what changed and when.

### React and Flask

Before a single endpoint gets written, it's worth knowing where every file in this app actually lives, because "I know the Build Order but not where anything goes" is its own way of stalling out on the first quest. The backend follows Chapter 11's pattern directly: `app.py` (or `wsgi.py` for the actual production entry point) at the root, `models.py` defining `Client` and `ContactEvent` as SQLAlchemy models, `routes/clients.py` holding the endpoints this section is about to walk through, and `migrations/` holding the schema's own version history, one file per change, so the database's shape is tracked in git exactly the way the code touching it already is. The frontend mirrors it: `src/components/ClientRow.jsx` and its siblings, `src/api/clients.js` holding every fetch call in one place rather than scattered across components, and `src/App.jsx` as the actual page assembling them. Neither tree is exotic. It's Chapter 11's universal layout, applied to two real, small, specific files you're about to read the actual content of.

Every API you'll ever build, this one included, is answering the same four questions about a piece of data, and it's worth knowing the acronym because you'll see it constantly once you're looking for it: CRUD, Create, Read, Update, Delete. A relational table's entire reason for existing is supporting exactly these four operations safely, and REST APIs map them onto HTTP's own verbs by convention: `POST` creates a new record, `GET` reads one or many without changing anything, `PUT` or `PATCH` updates an existing record (`PUT` conventionally replacing the whole thing, `PATCH` conventionally changing just the fields you send), and `DELETE` removes one. This app needs all four for its `Client` resource, not just the two this section opened with. `GET /clients` and `GET /clients/<id>` are the Read half, listing everyone or fetching one specific client. `POST /clients` is Create, adding a brand-new client to track. `PATCH /clients/<id>` is Update, correcting a client's name or contact details after the fact. `DELETE /clients/<id>` is Delete, removing a client who's left the roster entirely, and it's worth deciding deliberately, the way this app does, whether "delete" actually removes the row or just marks it inactive, a soft delete, since an overdue-contact history you can never look back on again is its own kind of data loss nobody asked for.

> **PIT STOP:** take an idea of your own, not this chapter's, and answer those four questions for it in four sentences before writing anything else. If any of the four is hard to answer, that is the part of your design that isn't finished yet.

The API design starts from what the frontend actually needs to ask for, not from what feels satisfying to build first. The `GET /clients` endpoint returns every client with their last-contact date and a computed `overdue` boolean, computed server-side rather than in the browser, so the definition of "overdue" lives in exactly one place. A `POST /clients/<id>/contact` endpoint records a new contact event and updates that client's last-contact timestamp, in a single transaction, which is precisely the case the relational choice above was made for, a fifth, domain-specific action sitting alongside plain CRUD rather than replacing it, exactly the kind of endpoint that exists because the real problem needed it, not because a generic scaffold generated it. A minimal version of that transactional endpoint, in Flask, looks like this:

Before the endpoint, the two models it operates on, because an API is only ever as good as the shape of the data underneath it:

```python
class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(320), nullable=False, unique=True)
    contact_interval_days = db.Column(db.Integer, nullable=False, default=30)
    last_contacted_at = db.Column(db.DateTime(timezone=True))
    events = db.relationship("ContactEvent", back_populates="client")

class ContactEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("client.id"), nullable=False)
    contacted_at = db.Column(db.DateTime(timezone=True), nullable=False)
    note = db.Column(db.Text)
    client = db.relationship("Client", back_populates="events")
```

Two decisions in there are worth pausing on. `last_contacted_at` is stored on `Client` even though it is derivable from the newest `ContactEvent`, which is a deliberate denormalization: the list view reads it on every page load and recomputing a max across the event table for every client on every request is the kind of query that is free at ten clients and painful at ten thousand. That is a real tradeoff and it comes with a real obligation, which is that both writes have to happen together or not at all. And every timestamp column is `timezone=True`, because a naive datetime is a bug waiting for the first user in a different timezone, and this application's entire purpose is deciding whether something happened long enough ago to matter.

```python
from datetime import datetime, timezone

@app.route("/clients/<int:client_id>/contact", methods=["POST"])
def log_contact(client_id):
    now = datetime.now(timezone.utc)
    with db.session.begin():
        client = db.session.get(Client, client_id)
        if client is None:
            return {"error": "client not found"}, 404
        db.session.add(ContactEvent(
            client_id=client_id,
            contacted_at=now,
            note=(request.json or {}).get("note"),
        ))
        client.last_contacted_at = now
    return {"status": "ok", "last_contacted_at": client.last_contacted_at.isoformat()}
```

Three small things in that handler are doing more work than they look like they are. `datetime.now(timezone.utc)` is computed once and reused, so the event row and the client's cached timestamp are the same instant rather than two instants a few microseconds apart, which sounds pedantic right up until you are debugging why a sort order looks wrong. It is also, deliberately, not `datetime.utcnow()`, which returns a naive datetime and has been deprecated since Python 3.12; an AI agent will still write `utcnow()` for you today, because there are twenty years of it in the training data, and this is exactly the class of thing you catch only if you already knew. And `with db.session.begin()` wraps both writes in one transaction, so a crash between them cannot leave a client whose cached timestamp claims a contact event that does not exist.

Notice what that function does and doesn't do: it validates that the client actually exists before touching anything else, it wraps both writes in a single transaction so a failure partway through can't leave the two tables disagreeing with each other, and it returns something the frontend can immediately use to update its own display without a second round trip. Reviewing this the way Part II taught you to review AI-generated code means checking exactly those things, not just confirming the endpoint returns a 200 on the happy path.

> "A journey of a thousand miles begins with a single step." - Lao Tzu, Tao Te Ching

State management on the frontend follows the same "no duplicated source of truth" instinct Chapter 9 argued for at the architecture level. The list of clients, fetched once from `GET /clients`, lives in one place in the component tree, and the overdue flag comes from the server rather than being recalculated, possibly inconsistently, in multiple components. A small React component rendering one client row might look like this:

```jsx
function ClientRow({ client, onLogContact }) {
  return (
    <tr className={client.overdue ? "row-overdue" : ""}>
      <td>{client.name}</td>
      <td>{client.last_contacted_at ?? "Never"}</td>
      <td>
        <button onClick={() => onLogContact(client.id)}>Log Contact</button>
      </td>
    </tr>
  );
}
```

UI and UX decisions belong in this same worked example rather than a separate chapter, because they're decisions you make in the course of building the actual screen, not an abstract design exercise. Information hierarchy here is simple but deliberate: the client's name and overdue status are the first thing anyone's eye should land on, since that's the entire reason the tool exists, and the "log contact" action sits close to that information rather than off in a separate panel, because the whole point of the tool is making that action fast enough that people actually do it. The overdue row styling is a real usability decision, not decoration, red text alone fails colorblind users, so the overdue flag in this app pairs color with a text label and an icon, satisfying a basic accessibility requirement without needing a design background to get right. Every interactive element needs a visible focus state and a label a screen reader can announce, and the layout uses a simple responsive table that collapses sensibly on a narrow screen rather than one that simply gets cut off. None of this requires you to become a designer. It requires the same driver-level competence this book has argued for since Chapter 1: enough to know good from bad, and enough to brief an AI agent clearly on which one you actually want.

Administration and Logistics is the movement most first projects skip entirely, and it is the one that decides whether this thing survives contact with a second person. Concretely, for this app, it is four files. A `requirements.txt` (or `pyproject.toml`) pinning versions rather than floating on latest, so the app you deployed is the app you tested. A `.env.example` listing every environment variable the app needs, with fake values, checked into git, while the real `.env` is in `.gitignore` and never was. A `README.md` at the root, exactly one, with the three commands needed to get from a fresh clone to a running local server. And a `migrations/` directory, generated by Alembic, holding one reviewable file per schema change, so the database's shape has the same version history the code does.

Testing is part of the same movement, and the honest minimum here is smaller than people expect and more targeted than they assume. Three tests cover most of the risk in an app this size:

```python
def test_log_contact_updates_both_tables(client, session):
    c = make_client(last_contacted_at=None)
    resp = client.post(f"/clients/{c.id}/contact", json={"note": "called"})
    assert resp.status_code == 200
    assert session.get(Client, c.id).last_contacted_at is not None
    assert session.query(ContactEvent).filter_by(client_id=c.id).count() == 1

def test_log_contact_rolls_back_on_failure(client, session, monkeypatch):
    c = make_client()
    monkeypatch.setattr(ContactEvent, "__init__", boom)   # force a mid-transaction error
    with pytest.raises(Exception):
        client.post(f"/clients/{c.id}/contact", json={})
    assert session.get(Client, c.id).last_contacted_at is None

def test_log_contact_unknown_client_404s(client):
    assert client.post("/clients/999999/contact", json={}).status_code == 404
```

The middle test is the one that matters and the one an agent will not write unless you ask. The first test proves the happy path, which is the part everybody tests. The second proves the transaction actually rolls back, which is the entire reason the transaction is there, and which is silently broken in a surprising number of real codebases because nobody ever forced a failure to check.

Command and Signal, the last movement, is about knowing what the app is doing once it is no longer on your laptop. For something this size that means three things and not one more. Structured logs on every write endpoint, carrying the client ID and the outcome, so a support question six weeks from now is a query rather than an archaeology expedition. An uptime check hitting a `/healthz` endpoint that actually touches the database rather than just returning 200 from the web layer, because a health check that cannot fail is not a health check. And one alert, on one thing: the write endpoint returning 5xx. Resist adding more until something has actually gone wrong in a way an alert would have caught, since an alert channel nobody reads is worse than no alert at all, and that is exactly the state most projects reach within a month of enthusiastic dashboard building.

The whole app, at this point, is perhaps four hundred lines of Python and two hundred of JSX. That is worth stating plainly, because the Build Order can make a small project sound enormous. It is not the volume of code that took the work. It was deciding what the data actually looked like, what the API had to answer, which write had to be atomic and why, and what you would need to know at three in the morning. The code is what falls out of those decisions once they are made honestly.

---

## DRILL

**Objective:** Build this chapter's client-tracking app, or one structurally identical to it, start to finish, using the Build Order as your actual planning document.

**Manual Drive:** Write your own Situation and Mission for a small internal tool of your choosing, then implement it with a relational database, a small Flask (or equivalent) API, and a React (or equivalent) frontend, including at least one endpoint that performs two related writes inside a single transaction.

**Verification:** Deliberately trigger a failure partway through your transactional endpoint (an invalid ID, a forced exception) and confirm neither write persists, not just that the first one succeeded and the second one happened to also work.

**Auto Cruise:** Ask an AI agent to build the same app from your Build Order document, then review its endpoint design and its transaction handling specifically against the standard this chapter's worked example set.

**Stretch:** Add one accessibility pass to your frontend, keyboard navigation through every interactive element, a visible focus indicator, and a status flag that doesn't rely on color alone, and confirm all three actually work without a mouse.

---

## NOTES

1. Campbell, J., *The Hero with a Thousand Faces* (1949), Pantheon Books; the line is a widely quoted paraphrase of Campbell's own recurring theme rather than a single verbatim sentence from the book, and is presented here as such.
2. Lao Tzu, *Tao Te Ching*, chapter 64, traditionally dated to around the 6th century BCE; translation as commonly rendered in English editions.

