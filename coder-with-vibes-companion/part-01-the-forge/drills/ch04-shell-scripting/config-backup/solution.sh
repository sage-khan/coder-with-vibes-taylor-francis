#!/usr/bin/env bash
# Chapter 4 DRILL, part 1, reference solution.
#
# Back up every .conf file in a target directory to a timestamped copy,
# log each action, and exit cleanly (not with an error) when there's
# nothing to back up.
#
# Don't read this before attempting starter.sh yourself. The value of
# this drill is being able to explain every line, and that only happens
# if you wrote it, or genuinely struggled with it, first.

set -euo pipefail

TARGET_DIR="${1:-.}"
BACKUP_DIR="${TARGET_DIR}/backups"
LOG_FILE="${BACKUP_DIR}/backup.log"

backup_file() {
    local source_file="$1"
    local base_name
    base_name="$(basename "${source_file}")"
    local timestamp
    timestamp="$(date +%Y%m%d-%H%M%S)"
    local dest="${BACKUP_DIR}/${base_name}.${timestamp}.bak"

    cp "${source_file}" "${dest}"
    echo "$(date --iso-8601=seconds) backed up ${source_file} -> ${dest}" >> "${LOG_FILE}"
}

mkdir -p "${BACKUP_DIR}"

shopt -s nullglob
conf_files=("${TARGET_DIR}"/*.conf)
shopt -u nullglob

if [[ ${#conf_files[@]} -eq 0 ]]; then
    echo "No .conf files found in ${TARGET_DIR}. Nothing to back up."
    exit 0
fi

for conf_file in "${conf_files[@]}"; do
    backup_file "${conf_file}"
done

echo "Backed up ${#conf_files[@]} file(s). See ${LOG_FILE}."
