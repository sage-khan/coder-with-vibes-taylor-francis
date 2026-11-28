#!/usr/bin/env bash
# Chapter 7 DRILL, "second drill, running a real database yourself":
# create a real database and role, insert real rows, back up with
# pg_dump, deliberately drop the table, and restore, confirming the
# restore actually reproduces the original data end to end.
#
# The chapter's own version of this asks you to `apt install postgresql`
# directly on a real box, and you should still do that once, per the
# chapter's point about administering a database by hand rather than
# only ever consuming a managed cloud one. This script runs the same
# sequence of real psql/pg_dump commands against a local Docker Postgres
# container instead, so you can rehearse the exact command sequence
# risk-free before doing it against a real installed server, the same
# "practice first, then for real" relationship ch02-safe-disk-practice.sh
# has to the real-USB-drive version of Chapter 2's drill.
#
# Requires Docker. Uses a throwaway container, removed at the end.

set -euo pipefail

CONTAINER_NAME="ch07-postgres-drill"
DB_NAME="drilldb"
DB_USER="drilluser"
DB_PASSWORD="drillpass_local_only"
DUMP_FILE="./ch07-drill-backup.sql"

cleanup() {
    docker rm -f "${CONTAINER_NAME}" >/dev/null 2>&1 || true
}
trap cleanup EXIT

echo "== Step 1: start a real Postgres server =="
docker run -d --rm --name "${CONTAINER_NAME}" \
    -e POSTGRES_PASSWORD="${DB_PASSWORD}" \
    -e POSTGRES_USER="${DB_USER}" \
    -e POSTGRES_DB="${DB_NAME}" \
    -p 15432:5432 \
    postgres:16-alpine >/dev/null

echo "Waiting for Postgres to accept connections..."
for _ in $(seq 1 30); do
    if docker exec "${CONTAINER_NAME}" pg_isready -U "${DB_USER}" >/dev/null 2>&1; then
        break
    fi
    sleep 1
done

echo
echo "== Step 2: create a table and insert real rows =="
docker exec -e PGPASSWORD="${DB_PASSWORD}" "${CONTAINER_NAME}" \
    psql -U "${DB_USER}" -d "${DB_NAME}" -c \
    "CREATE TABLE customers (id SERIAL PRIMARY KEY, name TEXT NOT NULL);"
docker exec -e PGPASSWORD="${DB_PASSWORD}" "${CONTAINER_NAME}" \
    psql -U "${DB_USER}" -d "${DB_NAME}" -c \
    "INSERT INTO customers (name) VALUES ('Ada Lovelace'), ('Grace Hopper'), ('Katherine Johnson');"

echo
echo "== Step 3: back up with pg_dump =="
docker exec -e PGPASSWORD="${DB_PASSWORD}" "${CONTAINER_NAME}" \
    pg_dump -U "${DB_USER}" -d "${DB_NAME}" > "${DUMP_FILE}"
echo "Backed up to ${DUMP_FILE} ($(wc -l < "${DUMP_FILE}") lines)."

echo
echo "== Step 4: deliberately drop the table =="
docker exec -e PGPASSWORD="${DB_PASSWORD}" "${CONTAINER_NAME}" \
    psql -U "${DB_USER}" -d "${DB_NAME}" -c "DROP TABLE customers;"
echo "Table dropped. Confirming it's actually gone:"
docker exec -e PGPASSWORD="${DB_PASSWORD}" "${CONTAINER_NAME}" \
    psql -U "${DB_USER}" -d "${DB_NAME}" -c "\dt" | grep -q customers \
    && echo "ERROR: table still present, something is wrong with this script" \
    || echo "confirmed: customers table no longer exists"

echo
echo "== Step 5: restore from the pg_dump backup =="
docker exec -i -e PGPASSWORD="${DB_PASSWORD}" "${CONTAINER_NAME}" \
    psql -U "${DB_USER}" -d "${DB_NAME}" < "${DUMP_FILE}" >/dev/null

echo
echo "== Step 6: verify the restore actually reproduced the original data =="
docker exec -e PGPASSWORD="${DB_PASSWORD}" "${CONTAINER_NAME}" \
    psql -U "${DB_USER}" -d "${DB_NAME}" -c "SELECT id, name FROM customers ORDER BY id;"

echo
echo "Drill complete. Backup file kept at ${DUMP_FILE}; the container is removed automatically on exit."
