FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# The actual command each service runs is set per-service in
# docker-compose.yml (runserver, celery worker, celery beat), this
# default is just a sane fallback for `docker run` on its own.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
