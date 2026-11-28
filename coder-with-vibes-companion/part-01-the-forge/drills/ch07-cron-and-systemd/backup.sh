#!/usr/bin/env bash
# Chapter 7 DRILL: the cron backup half.
#
# Copies SOURCE_DIR to a timestamped tar archive under BACKUP_DIR. Meant
# to be run nightly from cron (see example.crontab in this directory),
# but run it directly first and prove the restore half works before you
# ever trust it on a schedule, per the chapter's own point: "a backup
# nobody has ever tried to restore from is not a backup, it's a hope."

set -euo pipefail

SOURCE_DIR="${1:?usage: backup.sh SOURCE_DIR BACKUP_DIR}"
BACKUP_DIR="${2:?usage: backup.sh SOURCE_DIR BACKUP_DIR}"

mkdir -p "${BACKUP_DIR}"
timestamp="$(date +%Y%m%d-%H%M%S)"
archive="${BACKUP_DIR}/backup-${timestamp}.tar.gz"

tar -czf "${archive}" -C "$(dirname "${SOURCE_DIR}")" "$(basename "${SOURCE_DIR}")"
echo "Backed up ${SOURCE_DIR} -> ${archive}"
