"""Celery application for digest_project.

Feed polling and digest generation run here, as background tasks, rather
than inline with a web request. Fetching a dozen external feeds and
composing an email is exactly the kind of slow, schedulable work that has
no business blocking a user-facing request, per Chapter 22.
"""

import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "digest_project.settings")

app = Celery("digest_project")

# Read CELERY_* settings from Django's settings.py (the "CELERY_" prefixed
# ones), so there is exactly one settings file for the whole project.
app.config_from_object("django.conf:settings", namespace="CELERY")

# Auto-discover tasks.py in every installed app (feeds/tasks.py here).
app.autodiscover_tasks()
