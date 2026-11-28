#!/usr/bin/env bash
# Chapter 4 DRILL, part 1: back up every .conf file in a target directory.
#
# From the chapter's own description: iterate over every .conf file in a
# target directory, copy each to a timestamped backup, log the action, and
# handle the case where no matching files exist without erroring out.
#
# This is the starter. Fill in the TODOs yourself before looking at
# solution.sh. The chapter's own point is that you should be able to
# explain every line, so writing it once yourself is the actual exercise,
# not reading someone else's twenty lines.

set -euo pipefail

TARGET_DIR="${1:-.}"
BACKUP_DIR="${TARGET_DIR}/backups"
LOG_FILE="${BACKUP_DIR}/backup.log"

# TODO: back up a single file to a timestamped copy inside BACKUP_DIR,
# and append one line to LOG_FILE recording what was backed up and when.
# Reference the chapter's own function example: backup_file() { cp "$1" "$1.bak"; }
# Yours needs a timestamp in the destination name and a log line, not
# just a plain .bak copy.
backup_file() {
    local source_file="$1"
    # TODO
    :
}

# TODO: create BACKUP_DIR if it doesn't exist yet.

# TODO: find every *.conf file directly inside TARGET_DIR (not backups/
# itself, don't recurse into the backup directory you just created).
# If there are none, print a clear message and exit 0, not an error.

# TODO: loop over the matching files and call backup_file on each.

echo "Backup complete. See ${LOG_FILE}."
