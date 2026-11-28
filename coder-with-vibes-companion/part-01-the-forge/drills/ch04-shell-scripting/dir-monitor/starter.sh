#!/usr/bin/env bash
# Chapter 4 DRILL, part 2: adapted from one of Rahim's original assignments.
#
# Monitor a directory and report, once per run, how many files were added
# or removed since the last time the script ran, using a saved state file
# to remember the previous count (and, for a real answer, the previous
# file list, a count alone can't tell added from removed if both happened
# in the same run).
#
# Fill in the TODOs yourself before looking at solution.sh.

set -euo pipefail

TARGET_DIR="${1:-.}"
STATE_FILE="${TARGET_DIR}/.dir-monitor-state"

# TODO: list the current files in TARGET_DIR (not the state file itself),
# one per line, sorted, into a variable or temp file.

# TODO: if STATE_FILE doesn't exist yet, this is the first run. Save the
# current listing as the new state and report "first run, nothing to
# compare against" rather than a false "N files added."

# TODO: if STATE_FILE exists, compare the previous listing against the
# current one. Report how many files were added and how many were
# removed (comm -13 / comm -23 against two sorted lists is the standard
# tool for this, look up its three flags before reaching for anything
# more complicated).

# TODO: overwrite STATE_FILE with the current listing so the next run
# compares against this one.

echo "TODO: implement the report above."
