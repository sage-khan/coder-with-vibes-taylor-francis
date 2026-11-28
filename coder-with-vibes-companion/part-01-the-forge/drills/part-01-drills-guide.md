# Part I Drills: The Forge

Part I (Chapters 1-7) is the Linux foundation part, and it's where most of this repository's genuinely hands-on drill scaffolding lives, since almost every DRILL in this part asks you to do something to a real machine.

- `ch02-safe-disk-practice.sh`: a loop-device-backed disposable disk, so Chapter 2's partition/format/mount drill (NTFS and FAT32, `fdisk`, `mkfs`) can be rehearsed risk-free before you do it for real against a spare USB drive. Requires root.
- `ch04-shell-scripting/config-backup/` and `ch04-shell-scripting/dir-monitor/`: starter/solution pairs for the two scripts Chapter 4's DRILL asks you to write from scratch (a `.conf`-file backup script, a directory-change monitor with a saved state file). Write your own against `starter.sh` first; `solution.sh` is there to check yourself against afterward, not to read first.
- `ch05-ssh-hardening-runbook.md`: a step-by-step runbook for Chapter 5's DRILL (key-based SSH with password login disabled, an SSH config alias, Tailscale/WireGuard closing SSH off from the public internet). This one needs a real VPS, so it's a checklist to follow against your own box, not a script.
- `ch06-docker-mistakes/`: a deliberately bad Dockerfile and a fixed one, side by side, covering all five of Chapter 6's named issues (root user, bloat, a leaked secret, an unpinned tag, no health check), each fix verified with a real `docker history` / `docker inspect` command, not just asserted. See its own README for the exact commands and the actual measured results.
- `ch07-cron-and-systemd/`: real cron backup/restore scripts, a systemd unit and the small process it manages, and a Postgres backup/restore drill runnable locally against a throwaway Docker container before you do the same sequence against a real installed server, per Chapter 7's DRILL.

Chapters 1 and 3 don't get a separate scaffold here: Chapter 1's DRILL is run directly (`uname -a`, `cat /etc/os-release`) with nothing to build around it, and Chapter 3 already has a full notebook at `../../notebooks/ch03-data-manipulation.ipynb`.
