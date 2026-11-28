#!/usr/bin/env bash
# Chapter 4 DRILL, part 2, reference solution.
#
# Reports how many files were added or removed in TARGET_DIR since the
# last run, using a hidden state file to remember the previous listing.
#
# Don't read this before attempting starter.sh yourself.

set -euo pipefail

TARGET_DIR="${1:-.}"
STATE_FILE="${TARGET_DIR}/.dir-monitor-state"

current_listing() {
    find "${TARGET_DIR}" -maxdepth 1 -type f ! -name ".dir-monitor-state" -printf '%f\n' | sort
}

current="$(current_listing)"

if [[ ! -f "${STATE_FILE}" ]]; then
    echo "First run for ${TARGET_DIR}: nothing to compare against yet."
    printf '%s\n' "${current}" > "${STATE_FILE}"
    exit 0
fi

previous="$(cat "${STATE_FILE}")"

added=$(comm -13 <(printf '%s\n' "${previous}") <(printf '%s\n' "${current}") | grep -c . || true)
removed=$(comm -23 <(printf '%s\n' "${previous}") <(printf '%s\n' "${current}") | grep -c . || true)

echo "Since last run: ${added} file(s) added, ${removed} file(s) removed."

printf '%s\n' "${current}" > "${STATE_FILE}"
