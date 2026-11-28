"""Production WSGI entry point.

The Dockerfile runs `gunicorn --bind 0.0.0.0:5000 wsgi:app`, importing this
module rather than app.py directly, so the app (and its first database
connection) is built exactly once, by gunicorn, at the point it's actually
needed, not as a side effect of anything else importing from app.py (the
test suite included).
"""

from app import create_app

app = create_app()
