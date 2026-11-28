# Chapter 6 DRILL, "second stretch": every known issue, side by side

Chapter 6 names five recurring Dockerfile mistakes: running as root, a bloated image with no multi-stage build, a secret leaked into a layer, an unpinned `latest` tag, and a missing `HEALTHCHECK`. `Dockerfile.bad` commits all five on purpose; `Dockerfile.fixed` is the same tiny Flask app (`app/`) with every one of them fixed. Build both and run the verification commands below yourself; every number here was actually measured while writing this drill, not asserted.

## Build both

```bash
docker build -f Dockerfile.bad -t ch06-drill:bad .
docker build -f Dockerfile.fixed -t ch06-drill:fixed .
```

Docker's own build linter will already flag one issue in `Dockerfile.bad` before you've inspected anything: `SecretsUsedInArgOrEnv: Do not use ARG or ENV instructions for sensitive data`. Worth noticing on its own, since it means some of this chapter's advice is now enforced by tooling, not just convention.

## Fix 1 and 3: image size (bloat, multi-stage)

```bash
docker images ch06-drill --format "table {{.Tag}}\t{{.Size}}"
```

Measured while building this drill: `bad` came in at 1.13GB, `fixed` at 128MB, the full, un-slimmed `python:latest` base plus no multi-stage build against a pinned `slim` base with a throwaway build stage.

## Fix 2: the leaked secret

```bash
docker history --no-trunc ch06-drill:bad | grep -i API_KEY
docker history --no-trunc ch06-drill:fixed | grep -i API_KEY
```

The first command finds it, twice, once in the `ARG` layer and once in the `RUN` layer that echoed it to a file, permanently recoverable from that layer even though the file it wrote to is never read again. The second command finds nothing, because the fixed Dockerfile never bakes a secret into a layer in the first place; a real deployment would pass one at runtime (`docker run -e API_KEY=...`) instead.

## Fix 4: running as root

```bash
docker inspect ch06-drill:bad --format '{{.Config.User}}'
docker inspect ch06-drill:fixed --format '{{.Config.User}}'
```

`bad` prints nothing, an empty `User` field means the container runs as root by default. `fixed` prints `appuser`, the dedicated, unprivileged user created explicitly in the Dockerfile.

## Fix 5: the missing health check

```bash
docker inspect ch06-drill:bad --format '{{.Config.Healthcheck}}'
docker inspect ch06-drill:fixed --format '{{.Config.Healthcheck}}'
```

`bad` prints `<nil>`. `fixed` prints the actual configured check. Confirm it's not just declared but working:

```bash
docker run -d --rm --name ch06-drill-test -p 18000:8000 ch06-drill:fixed
sleep 6
docker inspect --format='{{.State.Health.Status}}' ch06-drill-test   # should read "healthy"
curl -s http://localhost:18000/health
docker stop ch06-drill-test
```

## Your turn

Chapter 6's own Auto Cruise step asks you to have an AI agent containerize the same application and compare its Dockerfile against yours line by line. Do that here: ask an agent to containerize `app/app.py` from scratch, without showing it either Dockerfile in this directory, then diff its output against `Dockerfile.fixed` and see how many of the five issues it avoided unprompted versus how many you'd have had to catch yourself.
