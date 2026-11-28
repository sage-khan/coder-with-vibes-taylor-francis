"""A deliberately tiny app for the Chapter 6 Dockerfile-mistakes drill.

The point of this drill is the Dockerfile, not the application, so this
is as small as a real, runnable web process can be: one dependency
(Flask), one route, one health endpoint for HEALTHCHECK to call once
the fixed Dockerfile adds one.
"""

from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return {"status": "ok", "message": "Chapter 6 Dockerfile drill"}


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
