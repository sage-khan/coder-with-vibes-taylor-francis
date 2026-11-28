#!/usr/bin/env bash
# Chapter 7 DRILL: the small long-running process the systemd half
# manages. It does nothing more interesting than logging a heartbeat
# once a second, on purpose, so the drill's focus stays on systemd's
# behavior (restart on crash, status, journalctl output), not on the
# process itself.

set -euo pipefail

while true; do
    echo "$(date --iso-8601=seconds) watcher heartbeat, pid $$"
    sleep 1
done
