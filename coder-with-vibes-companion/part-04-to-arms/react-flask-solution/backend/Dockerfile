# Small internal tool, so this stays a single stage: install requirements,
# copy the app, run it under gunicorn as a non-root user. There's no build
# step for a pure Python backend, so a multi-stage split wouldn't buy
# anything here (the frontend Dockerfile is where multi-stage earns its
# place, see ../frontend/Dockerfile).
FROM python:3.12-slim

WORKDIR /app

RUN groupadd --system app && useradd --system --gid app --no-create-home app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chown -R app:app /app
USER app

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "wsgi:app"]
