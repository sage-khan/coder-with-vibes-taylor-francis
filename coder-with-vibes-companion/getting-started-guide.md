# Getting Started

This doc covers the one gap Chapter 2 ("Speak, Friend, and Enter") deliberately leaves open: it teaches Linux filesystem, permissions, package managers, and boot fundamentals in depth, but never touches Python, virtual environments, or Jupyter. This is that setup, kept short, so the companion repo's notebooks and drills are actually runnable.

## 1. A Linux environment

If you already run Linux, skip to Section 2. If you don't, here's how I'd actually walk you through getting one, in order of how much you want to commit to right now.

### The fast path: a VM, no partitioning at all

This is where I'd tell you to start if you've never done any of this before. A virtual machine gives you a real, complete Ubuntu install running as a program inside your current OS, nothing on your existing disk gets touched, and you can delete the whole thing later with zero risk to anything else. Chapter 6 explains what's actually happening underneath this (a hypervisor carving a slice of your real CPU, memory, and storage off for a guest OS that believes it has a whole machine to itself); this section is just the "how do I actually click through it" version. Ubuntu specifically, and why it's the right first distribution rather than one of the many alternatives, including Kali, which isn't what you want yet, is covered in Chapter 1.

I'd reach for VirtualBox specifically, it's free, it runs the same way on Windows, macOS, and Linux, and it's the tool most beginner tutorials and forum answers assume, which matters the first time something goes wrong and you're searching for help.

1. **Download VirtualBox** from `virtualbox.org` and install it, and separately download an Ubuntu Desktop `.iso` from `ubuntu.com/download/desktop`, the current LTS (Long Term Support) release unless you have a specific reason to want a newer one.
2. **Create a new VM**: open VirtualBox, click New, name it, and point it at the Ubuntu `.iso` you downloaded (recent VirtualBox versions will offer to run the whole Ubuntu install unattended from here, which is fine to accept).
3. **Allocate resources honestly.** Give it at least 4GB of RAM (8GB if your host machine has 16GB or more to spare), at least 2 CPU cores, and a dynamically-allocated virtual disk of at least 25GB. Dynamically allocated means the disk file only grows as you actually use space, so there's no real cost to allocating generously up front.
4. **Boot it and install.** The VM starts, boots from the Ubuntu ISO the same way a real machine would boot from a USB installer, and walks you through Ubuntu's own installer: language, keyboard layout, "Normal installation," and, because this is a VM with an empty virtual disk, "Erase disk and install Ubuntu" is completely safe here, it's only erasing the virtual disk file, not anything on your real machine.
5. **First boot, update everything.** Once it reboots into your new Ubuntu desktop, open a terminal and run `sudo apt update && sudo apt upgrade -y` before you do anything else, the same first move Chapter 2 has you make on any fresh install.

That's a genuinely complete Linux environment, sufficient for every drill and notebook in this repository, and it's the setup I'd point a total beginner toward first.

### The committed path: Linux on real hardware

A VM is real Linux, but it isn't the same as Linux actually managing your real disk, your real boot process, your real hardware, which is a meaningfully different (and more useful) thing to have gone through once, per Chapter 2's whole argument about knowing your own machine. If you want to go there, you have two real options, and I'd steer you toward the second one unless you have a specific reason not to.

**Option A: dual-boot on one physical drive.** You shrink your existing Windows (or macOS) partition to make room, then install Linux alongside it, choosing between the two at every boot. Back up your data first, genuinely, not as a formality. Shrink the existing partition from inside that OS's own disk manager (Windows' own Disk Management, "Shrink Volume") rather than from the Linux live installer, which is a much easier way to lose data than most people expect. If the drive you're shrinking is BitLocker-encrypted, suspend BitLocker protection before you resize anything (`manage-bde -protectors -disable C: -RebootCount 0` from an administrator PowerShell on Windows), since resizing an encrypted partition while its protectors are active is exactly the kind of operation that can leave it in a state only a recovery key gets you out of. Then boot from a Ubuntu installer USB and choose "Install Ubuntu alongside Windows Boot Manager" rather than "Erase disk."

**Option B: a dedicated second drive, existing OS left completely alone.** If your machine has room for a second physical drive (a second internal bay, or even a fast external SSD you're willing to dedicate), this is the safer default I'd actually recommend: install Linux entirely onto that second drive, point the installer's bootloader at it, and your existing OS's drive never gets touched, resized, or put at any risk at all. The two systems coexist as two completely separate disks that happen to share one BIOS/UEFI boot menu. Once Linux is running, you can still reach your other OS's drive from it, mounted as a data drive, which is where the next part of this section actually matters.

### Getting your other OS's drive to actually mount from Linux

Whichever path you took, at some point you'll plug in an external drive, or reach across to your Windows partition, and Linux will refuse to cooperate. I've hit this exact wall on my own dual-boot machine, and it's worth knowing the real cause before you start guessing.

If a Windows (NTFS) partition throws `wrong fs type, bad option, bad superblock` when you try to mount it, the actual culprit almost every time is Windows' own Fast Startup feature, which doesn't fully shut down the OS, it hibernates the kernel and marks the NTFS volume as still "in use" so nothing else touches it. The fix that costs you nothing is mounting with `sudo mount -t ntfs-3g -o ro,remove_hiberfile /dev/yourpartition /mnt/windows`, which clears that hibernation flag safely (Windows just does a normal cold boot next time instead of resuming). The permanent fix is turning Fast Startup off entirely from Windows' own Power Options. For a mount you want available every time you boot, put it in `/etc/fstab` by UUID rather than device name (`sudo blkid /dev/yourpartition` gives you the UUID), and back up `/etc/fstab` before you touch it, a broken fstab can stop your machine from booting at all.

If the drive is BitLocker-encrypted, the modern kernel-native path (`cryptsetup open --type bitlk /dev/yourdrive somename`, then `ntfs-3g /dev/mapper/somename /mnt/wherever`) is faster and more reliable than the older FUSE-based `dislocker` tool, and it's what I'd actually reach for now.

## 2. Python: `venv` versus Miniconda, and which one you actually want

Check what's already there:

```bash
python3 --version
```

Anything 3.10 or newer works for every notebook in this repo. If Python isn't installed, use your distro's package manager (`apt`, `dnf`; see Appendix D).

There are two real ways to get an isolated Python environment, and I want to give you an actual opinion here rather than presenting both as equally good, because most "here's how to set up Python" guides won't.

**`venv`, Python's own built-in tool, is what I'd default to, and it's what the rest of this repository assumes.** It's already installed with Python, it's lightweight, and it does exactly one job: keeping one project's installed packages separate from every other project's, so `pip install`ing something for a client demo doesn't quietly break a different project on the same machine.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
```

Chapter 12 covers why this matters beyond convenience: a `requirements.txt` or `pyproject.toml` sitting next to a `.venv` is what makes an environment reproducible for the next person, human or agent, who has to run your code.

**Miniconda earns its place in one specific situation `venv` doesn't cover: when you need more than one actual version of Python itself, or a package with real non-Python dependencies underneath it** (some scientific and machine-learning libraries bundle compiled C or Fortran code that conda manages more reliably than pip alone). If you're doing serious data-science or ML work outside this book's own scope, you'll likely want it eventually. The equivalent flow:

```bash
# after installing Miniconda from docs.conda.io
conda create -n myproject python=3.11
conda activate myproject
```

For everything in this specific repository, every notebook, every drill, every scenario, `venv` is genuinely sufficient, and it's what the rest of this doc, and every notebook's own setup instructions, assume. Don't reach for Miniconda here unless you already know why you need it.

## 3. Jupyter, and what the notebooks actually need

```bash
pip install jupyter
```

The six notebooks under `notebooks/` require almost nothing beyond that:

| Notebook | Required | Optional (has a fallback if missing) |
|---|---|---|
| `ch03-data-manipulation.ipynb` | standard library only | `pandas` |
| `ch09-time-complexity.ipynb` | standard library only | `matplotlib` |
| `ch13-tokens-and-attention.ipynb` | standard library only | `tiktoken` |
| `ch16-token-economics.ipynb` | `tiktoken` | |
| `ch20-database-decision-table.ipynb` | standard library only | |
| `ch30-ai-incident-database.ipynb` | standard library only | |

Install everything at once:

```bash
pip install tiktoken pandas matplotlib
```

None of the six notebooks call a real API, need a GPU, or require any account or API key. They're safe to run offline.

## 4. Running a notebook

```bash
cd notebooks
jupyter notebook
```

This opens a browser tab. Pick a notebook, run cells top to bottom with Shift+Enter. To re-run a whole notebook from the command line the same way this repo's own build process does (and confirm it still executes cleanly after you've edited it):

```bash
jupyter nbconvert --to notebook --execute --inplace ch16-token-economics.ipynb
```

## 5. Next steps

- `prompt-library/` for ready-to-copy prompts referenced throughout the book.
- `checklists/` for the security cheat sheets from Appendix B.
- `rule-file-templates/` for a starting CLAUDE.md, `.cursorrules`, or AGENTS.md for your own project.
- `scenarios/` for multi-stage practice engagements, including the full project bank in `scenarios/project-bank.md`.
