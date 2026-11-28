#!/usr/bin/env bash
# Chapter 7 DRILL: the restore half. Deliberately a separate script from
# backup.sh, because the chapter's own Verification step is "delete your
# test data entirely and restore it purely from your cron-generated
# backup, confirming the restore actually works end to end", and that
# only proves anything if restore doesn't share code with backup.

set -euo pipefail

ARCHIVE="${1:?usage: restore.sh ARCHIVE RESTORE_TO_DIR}"
RESTORE_TO_DIR="${2:?usage: restore.sh ARCHIVE RESTORE_TO_DIR}"

mkdir -p "${RESTORE_TO_DIR}"
tar -xzf "${ARCHIVE}" -C "${RESTORE_TO_DIR}"
echo "Restored ${ARCHIVE} -> ${RESTORE_TO_DIR}"
