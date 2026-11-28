#!/usr/bin/env bash
# Chapter 2 DRILL support: a disposable practice disk for the partitioning drill.
#
# Chapter 2's "second drill" asks you to partition a spare or disposable USB
# drive from scratch: two partitions, one NTFS, one FAT32, mounted and
# tested. That's the right exercise to do on real hardware at least once,
# per the chapter's own point about `dmesg` and real device detection. But
# a wrong device name at the `fdisk`/`parted` step means data loss on the
# wrong disk, and not everyone has a spare USB drive on hand to practice on
# safely before doing it for real.
#
# This script builds the same drill against a loop-device-backed disk
# image instead: a plain file on your existing filesystem that the kernel
# will treat as a real block device once attached with `losetup`. Every
# fdisk/mkfs/mount command you'd run against a real USB drive works
# identically against it, and the absolute worst case if you get a device
# name wrong is a corrupted 512MB file you can just delete and recreate,
# not a wiped real disk.
#
# This does NOT replace the real-hardware version of the drill. Chapter 2
# is explicit that dmesg confirming a real device's hot-plug detection is
# part of the point. Do this first to build the muscle memory risk-free,
# then do it again for real on an actual spare drive.
#
# Requires root (loop devices and mkfs both need it). Run with sudo.

set -euo pipefail

IMAGE_PATH="${1:-./practice-disk.img}"
IMAGE_SIZE_MB=512

if [[ $EUID -ne 0 ]]; then
    echo "This needs root, loop devices and mkfs both require it. Re-run with sudo." >&2
    exit 1
fi

echo "== Step 1: create a disposable disk image =="
echo "Creating a ${IMAGE_SIZE_MB}MB file at ${IMAGE_PATH}. This plays the role your spare USB drive would."
dd if=/dev/zero of="${IMAGE_PATH}" bs=1M count="${IMAGE_SIZE_MB}" status=progress

echo
echo "== Step 2: attach it as a loop device =="
LOOP_DEV=$(losetup --find --show "${IMAGE_PATH}")
echo "Attached as ${LOOP_DEV}. Run 'lsblk' now, the same way Chapter 2 asks you to before"
echo "touching a real drive, and confirm ${LOOP_DEV} is what you expect before continuing."
read -rp "Press Enter once you've confirmed ${LOOP_DEV} with lsblk, or Ctrl-C to abort: "

echo
echo "== Step 3: partition it =="
echo "Creating two partitions on ${LOOP_DEV}, the same 'fdisk from scratch' step Chapter 2 asks for."
parted --script "${LOOP_DEV}" \
    mklabel gpt \
    mkpart primary ntfs 1MiB 256MiB \
    mkpart primary fat32 256MiB 100%

# Loop devices expose partitions as <dev>p1, <dev>p2 once partprobe re-reads the table.
partprobe "${LOOP_DEV}"
sleep 1

PART1="${LOOP_DEV}p1"
PART2="${LOOP_DEV}p2"

echo
echo "== Step 4: format each partition =="
echo "Formatting ${PART1} as NTFS..."
mkfs.ntfs --quick --label PRACTICE_NTFS "${PART1}"
echo "Formatting ${PART2} as FAT32..."
mkfs.vfat -F 32 -n PRACTICE_FAT "${PART2}"

echo
echo "== Step 5: mount both and write a test file to each =="
MOUNT_NTFS=$(mktemp -d)
MOUNT_FAT=$(mktemp -d)
mount "${PART1}" "${MOUNT_NTFS}"
mount "${PART2}" "${MOUNT_FAT}"
echo "This is the NTFS partition." > "${MOUNT_NTFS}/test.txt"
echo "This is the FAT32 partition." > "${MOUNT_FAT}/test.txt"
echo "Wrote a test file to each. Mounted at:"
echo "  NTFS: ${MOUNT_NTFS}"
echo "  FAT32: ${MOUNT_FAT}"

cat <<'EOF'

== Now do the part this script can't do for you ==

Chapter 2's DRILL asks you to explain, in two sentences, why NTFS and
FAT32 actually differ in practice (journaling, maximum file size,
cross-OS compatibility), not just name them as two options. Do that now,
in your own words, while both partitions are still mounted in front of you.

== Cleanup ==

When you're done:

    umount MOUNT_NTFS_PATH MOUNT_FAT_PATH
    losetup -d LOOP_DEV_PATH
    rm practice-disk.img

(the actual paths were printed above; this script does not auto-clean
so you have time to inspect both partitions first)
EOF
