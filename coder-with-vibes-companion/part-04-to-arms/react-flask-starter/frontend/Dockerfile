# Multi-stage: the build stage needs the full Node toolchain to produce a
# static bundle, but the runtime image only needs to serve those static
# files, so it doesn't carry Node, npm, or node_modules at all.

FROM node:20-alpine AS build

WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm install

COPY . .

# Vite bakes VITE_* variables in at build time, not at container start, so
# the backend's address has to be known here. docker-compose.yml passes
# this in as a build arg; override it with --build-arg if the backend
# lives somewhere else.
ARG VITE_API_BASE_URL=http://localhost:5000
ENV VITE_API_BASE_URL=$VITE_API_BASE_URL

RUN npm run build

# nginx-unprivileged runs as a non-root user out of the box (listens on
# 8080, not 80) rather than needing a hand-rolled USER/chown setup on top
# of the stock nginx image.
FROM nginxinc/nginx-unprivileged:alpine

COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 8080
