# Chapter 7 DRILL support: cron, systemd, and a real database, all locally testable first

Chapter 7's actual DRILL wants real infrastructure, an EC2 instance and a simpler VPS side by side. This directory doesn't provision that for you (a real cloud VPS is a real cost and a real credential this repository has no business creating on your behalf); it gives you every script and template so the cron, systemd, and Postgres portions of the drill are already written and locally rehearsed before you run them against a real box.

## Cron half: `backup.sh` + `restore.sh` + `example.crontab`

```bash
mkdir -p /tmp/ch07-demo/data && echo "test" > /tmp/ch07-demo/data/file.txt
./backup.sh /tmp/ch07-demo/data /tmp/ch07-demo/backups
rm -rf /tmp/ch07-demo/data           # the chapter's own "delete it entirely" step
./restore.sh /tmp/ch07-demo/backups/backup-*.tar.gz /tmp/ch07-demo/restored
cat /tmp/ch07-demo/restored/data/file.txt   # should print "test"
```

Once that works, install `example.crontab` for real on your box (edit the two placeholder paths first) with `crontab -e`.

## Systemd half: `watcher.sh` + `watcher.service`

```bash
chmod +x watcher.sh
# edit ExecStart in watcher.service to the real absolute path to watcher.sh
sudo cp watcher.service /etc/systemd/system/watcher.service
sudo systemctl daemon-reload
sudo systemctl enable --now watcher.service
systemctl status watcher
journalctl -u watcher -f
```

Then the chapter's own Verification step: find the PID from `systemctl status watcher`, `sudo kill -9 <pid>`, and confirm systemd restarts it within `RestartSec` (2 seconds here) on its own.

## Database half: `postgres-backup-restore-drill.sh`

The chapter asks you to `apt install postgresql` directly and administer it by hand; do that once, for real, since installing and administering the actual package is part of the point. This script rehearses the exact same command sequence, create a table, insert real rows, `pg_dump`, deliberately drop the table, restore, verify, against a throwaway local Docker Postgres container instead, so you can watch the whole sequence work once before doing it against a real installed server.

```bash
./postgres-backup-restore-drill.sh
```

Requires Docker. The container is removed automatically when the script exits.

## What this doesn't do for you

Provisioning a real AWS EC2 instance and a real simpler-provider VPS, and noting how long each took and how many decisions each forced, is the actual first half of Chapter 7's DRILL, and it has to happen on infrastructure you're deliberately choosing and paying for yourself. Everything above is what you run on top of that infrastructure once it exists.
