# Chapter 24: Meet Your Helmsman

**Gist:**
- *Kubernetes is Greek for helmsman, and that etymology is the whole chapter: the wheel still needs a hand on it, the machinery just does the steering.*
- *Containerizing a real frontend and backend means two images, not one, a static-file server is not a development server, and a docker-compose.yaml is what actually runs them together.*
- *Podman's daemonless, rootless architecture and its own concept of a pod are not a Docker clone, they're the practical bridge from a laptop to a real Kubernetes cluster.*
- *A small, real CI/CD pipeline: lint and test on every PR, build and tag on merge, traceable back to a commit hash.*
- *This closes the loop back to Chapters 6 and 7, the same discipline, now applied to something that actually ships.*

> "I am the master of my fate, I am the captain of my soul." - William Ernest Henley, Invictus (1888)

Kubernetes, as a word, is not a marketing invention. It comes straight from the Greek κυβερνήτης, kubernḗtēs, the helmsman, the person standing at the wheel of a ship who reads the wind and the current and decides, moment to moment, how to hold a course. It's also the same root "cybernetics" comes from, the study of steering and control in general, whether the thing being steered is a ship, a thermostat, or a fleet of containers. That etymology is not decoration. It is, almost exactly, what the tool actually does: you tell it the course you want held, how many copies of a container should be running, how they should talk to each other, what "healthy" means, and it continuously reads the actual state of the ship against that course and corrects, restarting a crashed container, rescheduling one off a failing machine, without a human hauling on a line every time the wind shifts. Chapter 6 taught you to sail one small boat by hand, a single container, built and run yourself. Chapter 7 pointed at the helmsman from a distance and named what it's for. This chapter is where you actually take the wheel of something real, the two applications you've already built, and hand enough of the steering to the machinery that it stops being a demo and starts being the way these two applications actually get delivered.

### Ship It

Containerizing the Chapter 21 React-and-Flask app means two images rather than one, since a production frontend and a production backend genuinely have different needs: the Flask API gets a Dockerfile following exactly the pattern Chapter 6 taught, a small base image, dependencies installed and cached before code is copied in, running as a non-root user. The React frontend gets built into static files and served by a lightweight web server image, rather than running Node's development server in production, a distinction worth being deliberate about, since a development server and a production-ready static file server solve genuinely different problems and confusing them is a real, common way to ship something slower and less secure than it needed to be. The Chapter 22 Django-and-Celery app needs a third piece beyond its own web-serving container: a separate container running the Celery worker process, since the process handling background feed-polling and the process handling web requests have different scaling needs and different failure modes, and bundling them together would mean a slow feed-fetch could starve an incoming web request for no good reason.

Two or three separate Dockerfiles, each building correctly on its own, still leave you typing three or four separate `docker run` commands by hand, in the right order, with the right network flags, every single time you want to actually run the whole application locally, which is exactly the kind of repetitive, error-prone manual step this book has spent twenty-three chapters arguing you should automate rather than tolerate. A `docker-compose.yaml` file is the fix: one plain-text file, sitting next to your Dockerfiles, that describes every container your application needs and how they relate, and `docker compose up` builds and starts all of them together, correctly networked, in one command. For the Chapter 21 app, that file names two services, `api` and `frontend`, each pointing at its own Dockerfile, with the API's port mapped out to the host and the frontend configured to reach the API by service name rather than a hardcoded address, since Compose gives every service in the file its own resolvable hostname on a shared internal network for free. For the Chapter 22 app, the same file grows a third service, `worker`, built from the same image as the Django `web` service but started with a different command, `celery -A myproject worker` instead of the web server, plus a `depends_on` entry so Compose starts the message broker before the worker ever tries to connect to it. None of this is a new concept, it's the same multi-container reality Chapter 22's own architecture already described, finally written down as the one file that actually runs it.

> **PIT STOP:** write a `docker-compose.yaml` for whichever walkthrough app you've been building, name every service it actually needs, and run `docker compose up` once before you read any further in this chapter. Watching two or three containers boot together, correctly networked, in one command, is worth more than reading about it.

Podman is worth knowing not as "a free Docker clone" but as a genuinely different architecture solving the same problem, and the difference matters practically, not just philosophically. Docker runs as a client-server system: the `docker` command you type talks to a background daemon, a single, long-running, typically root-privileged process that actually does the work, which means a vulnerability in that one daemon is a vulnerability in every container it manages. Podman has no daemon at all. Every `podman` command runs and exits as its own ordinary process, under your own user account by default rather than root, which is why Podman containers ship with fewer default kernel capabilities than Docker's and a meaningfully smaller attack surface out of the box, not as an opt-in hardening step but as the normal way it runs. Podman's own name is short for "Pod Manager," and that's a second, more direct bridge worth noticing: Podman lets you group several containers into a single pod, sharing one network namespace, using precisely the same concept Kubernetes itself is built around, and `podman generate kube` will take a pod you've already built and running by hand and write out an actual Kubernetes manifest describing it, which means the pod you tested on your own laptop this afternoon is, almost for free, the starting point for the manifest a real cluster would run tomorrow.

That manifest is worth seeing in full once, in the same "build one by hand before an AI agent ever writes one for you" spirit Chapter 6 already applied to a Dockerfile. A minimal, real Kubernetes Deployment for the Chapter 21 Flask API looks like this:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: flask-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: flask-api
  template:
    metadata:
      labels:
        app: flask-api
    spec:
      containers:
        - name: flask-api
          image: myregistry/flask-api:a1b2c3d
          ports:
            - containerPort: 8000
          readinessProbe:
            httpGet:
              path: /health
              port: 8000
---
apiVersion: v1
kind: Service
metadata:
  name: flask-api
spec:
  selector:
    app: flask-api
  ports:
    - port: 80
      targetPort: 8000
```

Read it the way Chapter 7 already taught you to read this kind of file, as a description of a wanted state, not a script of steps to run. `replicas: 3` doesn't launch three containers once, it tells Kubernetes to continuously keep three copies of this exact image running, forever, restarting one the instant it disappears. The `selector` and `labels` pair is how the Deployment and the Service below it find each other, a Service being Kubernetes's stable, unchanging network address in front of a set of pods that are themselves constantly being replaced. `readinessProbe` is the health check Chapter 6's known-issues table already warned you never to skip, now doing real work, since Kubernetes uses it to decide whether a given replica is actually ready to receive traffic yet, not just whether its process happens to be running. And `image: myregistry/flask-api:a1b2c3d`, tagged with a commit hash rather than `latest`, is this chapter's own CI/CD pipeline, described below, showing up directly inside the one file that tells a cluster what to actually run.

**TABLE 24.1: Levels of Containerization**

| Layer | Function |
|---|---|
| A single Dockerfile (Chapter 6) | One image, built by hand. Reach for it when you're learning what's inside the box, or shipping one process |
| LXC / Incus (Chapter 6) | A whole lightweight system container. Reach for it when you want several unrelated services feeling like several small servers, cheaply |
| Docker or Podman, run directly | One or a few containers, started and stopped by hand. Reach for it for local development, a quick test, a single-service demo |
| docker-compose.yaml | Several related containers on one machine, networked and started together. Reach for it for the two walkthrough apps in this book, or any real multi-service project on one host |
| Kubernetes | A fleet of containers across many machines, self-healing and self-scaling. Reach for it once a project has genuinely outgrown one server, per Chapter 7's own test |

> "That's one small step for man, one giant leap for mankind." - Neil Armstrong, Apollo 11, July 20, 1969

CI/CD, at the depth this chapter actually needs to give you, means a small, real pipeline, not an enterprise-scale one: on every pull request, run the linting and tests from Chapter 11's validation gates automatically; on merge to `main`, build the container images, tag them with the commit hash so every deployed version is traceable back to an exact, reviewable point in git history, push them to a registry, and deploy. None of this requires a large platform team to set up for a project this size. It requires exactly the same GitOps discipline Chapter 11 already taught, applied to the actual moment code goes from your machine to a server other people rely on.

![](../figures/chapter-24/cicd-pipeline.drawio.png)

**Figure 24-1: The Shared CI/CD Pipeline**

Everything this chapter has actually walked through, a repository as the source of truth, an automated pipeline gating every merge, containers deployed the same way every time, orchestration holding a wanted state faithfully, is what the industry names DevOps: the practice of collapsing the old wall between writing software and running it into one continuous, automated discipline owned by the same people end to end, rather than a development team throwing a finished build over a fence to a separate operations team to actually deploy and keep alive. DevSecOps is the same idea with one more word folded in on purpose: security gates, the secret scanning and dependency verification Chapter 10 already taught, the elevated review requirements Appendix B's checklists lay out, built into the pipeline itself as a required, automated step rather than a separate audit that happens, if it happens at all, after the code has already shipped. Neither term describes a new skill beyond what this chapter and Chapter 10 have already taught you; they're the names for doing both together, continuously, as one pipeline instead of two disconnected processes.

This is not a discipline worth taking on faith, and DORA, the research program Google Cloud has run for over a decade specifically to measure what separates high-performing software teams from the rest, has the numbers to back it. Its 2024 State of DevOps Report finds elite-performing teams deploying on demand, multiple times a day, with a lead time for changes under one day and a change failure rate around 5 percent, against low performers deploying somewhere between weekly and monthly, with lead times stretching from one month to six months, and recovering from a failed deployment on a timescale DORA measures as thousands of times slower than the elite group's under-an-hour. The gap isn't a rounding error, it's teams shipping small, low-risk changes constantly, caught early by exactly the lint-test-build gates this chapter just walked through, against teams batching risk into large, infrequent releases where a single bad deploy costs far more to find and fix. The pipeline in this chapter's DRILL is a small, personal-scale version of the same discipline DORA is measuring at the level of entire engineering organizations, and the mechanism is identical either way: small changes, validated automatically, shipped often, traceable back to exactly what changed and why.

The helmsman metaphor this chapter opened with is worth closing on directly, because it's easy to read a self-healing, self-scaling cluster and conclude the human is no longer needed at the wheel at all. That's exactly backwards. A real helmsman still decides the destination, still decides what "off course" means, still decides what happens when the instruments disagree with what the sea actually looks like. Kubernetes reads your wanted state and holds it faithfully, tirelessly, and without judgment, which is precisely why deciding what that wanted state should be, how many replicas, what counts as healthy, what happens on a bad deploy, stays exactly the kind of decision this book has argued from Chapter 1 onward that a human keeps.

---

## DRILL

**Objective:** Containerize and deploy both walkthrough applications, run them together with Compose, and wire up a minimal but real CI/CD pipeline for at least one of them.

**Manual Drive:** Write Dockerfiles for the Chapter 21 app's frontend and backend, and for the Chapter 22 app's web and worker processes, following Chapter 6's layer-ordering and non-root-user discipline throughout. Write a `docker-compose.yaml` that runs the full set of services for at least one of the two apps together with a single `docker compose up`. Then set up a pipeline that runs lint and tests on every pull request and builds and tags a container image on merge to `main`.

**Verification:** Confirm each container actually runs correctly in isolation, not just that the build completed without an error, by starting each one and exercising its core functionality end to end, and confirm the Compose file brings every service up correctly networked together in one command.

**Auto Cruise:** Ask an AI agent to write the CI/CD pipeline configuration for you, and specifically check whether it tagged images traceably back to a commit hash, and whether it ran tests before building rather than after.

**Stretch:** Install Podman alongside Docker, run the same `docker-compose.yaml` through `podman-compose` (or rebuild it as a Podman pod by hand), and confirm it behaves identically without a daemon running and without root. Then run `podman generate kube` against that pod and read the Kubernetes manifest it produces line by line against this chapter's own worked example, noting anywhere the two disagree and why.

**Second stretch, testing the rollback:** add a rollback step to your pipeline, a documented, ideally automatable way to redeploy the previous known-good image tag if the new deployment turns out to be broken, and actually test that the rollback works before you need it for real.

---

## NOTES

1. DORA, "Accelerate State of DevOps Report 2024," dora.dev/research/2024/dora-report/ (published by Google Cloud) (accessed 2026-08-07 15:20).
2. Henley, W.E. (1888), "Invictus," from *A Book of Verses*, David Nutt, public domain.
3. Podman's daemonless, rootless-by-default architecture, its reduced default kernel-capability set relative to Docker, and its `generate kube` / `play kube` Kubernetes-manifest interoperability are documented in Podman's own project documentation, podman.io, and in the containers/podman project on GitHub (accessed 2026-08-07 15:20).
4. Armstrong, N. (1969). Apollo 11, 20 July 1969. Armstrong maintained he said "one small step for a man," and the indefinite article is inaudible in the transmission as received; NASA's own transcript records it with the "a" in brackets.
