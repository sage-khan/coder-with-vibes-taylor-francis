# Chapter 4: The Sorcerer's Apprentice

**Gist:**
- *A shell script is just a text file of commands you already know, plus variables, conditionals, loops, and functions to make them reusable.*
- *There's a real, nameable line where bash stops being the right tool and Python starts, know it before you're fifty lines deep doing Python's job badly.*
- *Several of this chapter's exercises are Rahim's own, reused directly because they were his and there's no better way to honor a teacher.*

> "Luck is what happens when preparation meets opportunity." - Often attributed to Seneca

A wizard in most of the stories I grew up loving does not carry a spell for every single occasion memorized on a shelf somewhere. He knows the underlying grammar of magic well enough to write a new one on the spot, for the specific problem in front of him. A shell script is exactly that kind of spell, and this chapter is about learning the grammar well enough to write your own instead of copying somebody else's incantation from a forum post and hoping it doesn't summon the wrong thing. And a wizard, as we all know, is never late, nor is he early. He arrives precisely when he means to. I put that in for old time's sake, but it also happens to be the exact property you want out of a script: it does precisely what it means to do, which is to say precisely what you meant when you wrote it.

Right now, though, you're the apprentice, not the wizard, and this chapter's actual title is a warning as much as a promise. Goethe's apprentice, the one this chapter takes its title from, knew one incantation well enough to set a broom to work fetching water, and not nearly well enough to stop it once the workshop was flooding. He'd copied the spell without understanding its grammar deeply enough to control what he'd started. That's precisely the failure mode waiting for you the first time you paste a script an AI agent handed you into a production system without reading it, and it's exactly the gap this chapter exists to close before it costs you something real.

### Shell Scripting for Developers

Everything you did by hand in the last two chapters, one command at a time, can be written down as a script and run as a single unit, repeatably, the same way every time. A script is nothing more exotic than a text file of shell commands with a line at the top, `#!/bin/bash`, telling the system which interpreter should read it, and execute permission set on the file so it can actually be run rather than just opened. Everything else is the same handful of programming constructs you'll recognize from any language, expressed in bash's slightly odd but learnable syntax.

Variables hold values you'll reuse: `name="value"`, no spaces around the equals sign, and `$name` to read it back. Conditionals let a script make a decision: `if [ -f "$file" ]; then ... fi` runs a block only if a file exists, and the square brackets are actually a command in their own right (technically `test`), not decorative punctuation, which is why the spacing inside them matters and trips up almost everyone the first time. Loops repeat work across a list: `for item in "${list[@]}"; do ... done` walks through every element once. Functions bundle a sequence of commands under a name you can call again: `backup_file() { cp "$1" "$1.bak"; }` defines a function that takes one argument, referenced inside the function as `$1`, and calls it with `backup_file important.conf`.

> **PIT STOP:** write a four-line script that uses all four constructs at once, a variable holding a directory name, a loop over the files in it, a conditional skipping anything that isn't a `.txt`, and a function that prints each surviving filename. Run it. If it works first time, you understood the paragraph above; if it didn't, the error message will tell you which of the four you didn't.

> "The spirits that I summoned, I now cannot rid myself of again." - Johann Wolfgang von Goethe, The Sorcerer's Apprentice

None of this is worth learning as an abstract exercise, so here is a real piece of automation, not a toy example, built the way you'd actually build it. Say you want a script that backs up every `.conf` file in a directory, timestamps each copy, and logs what it did. It needs a variable for the backup directory, a loop over the matching files, a conditional to skip the run cleanly if no config files exist at all, and a function to do the actual copy-and-log step so the logic isn't duplicated for every file. Here it is in full, because a scripting chapter that describes a script instead of showing you one has done exactly what this book keeps telling you not to do.

```bash
#!/bin/bash
set -euo pipefail

SOURCE_DIR="${1:-/etc}"
BACKUP_DIR="${HOME}/conf-backups"
LOG_FILE="${BACKUP_DIR}/backup.log"
STAMP=$(date +%Y%m%d-%H%M%S)

mkdir -p "$BACKUP_DIR"

log() {
    printf '%s  %s\n' "$(date --iso-8601=seconds)" "$1" | tee -a "$LOG_FILE"
}

backup_one() {
    local src="$1"
    local dest="${BACKUP_DIR}/$(basename "$src").${STAMP}.bak"
    cp -p "$src" "$dest"
    log "backed up ${src} -> ${dest}"
}

shopt -s nullglob
files=("$SOURCE_DIR"/*.conf)

if [ ${#files[@]} -eq 0 ]; then
    log "no .conf files found in ${SOURCE_DIR}, nothing to do"
    exit 0
fi

for f in "${files[@]}"; do
    backup_one "$f"
done

log "done, ${#files[@]} file(s) backed up"
```

Read it once against the four constructs above and you will find every one of them: a variable, a conditional, a loop, and a function. Three lines are doing work you would not have written on a first attempt, and they are the three worth understanding rather than copying. `set -euo pipefail` makes the script stop on the first error, treat an unset variable as an error, and fail a pipeline if any stage in it fails, which is the difference between a script that stops when something goes wrong and one that cheerfully continues doing the wrong thing to the rest of your files. `shopt -s nullglob` is what makes the empty-directory case work at all: without it, a glob matching nothing expands to the literal string `/etc/*.conf`, and your loop dutifully tries to back up a file with that name. And `${1:-/etc}` takes the first argument if there is one and falls back to `/etc` if there isn't, which is how a script stops being usable in exactly one situation.

That is roughly twenty lines, every one of which you can now read and explain, and it is also, in miniature, exactly the kind of task a reader two chapters from now will be tempted to hand an AI agent without checking. Write it yourself first. Then, once you trust that you understand every line, ask an AI agent to write the same script and read its output as critically as you would read a junior colleague's first pull request. In my experience the agent gets the loop and the function right on the first try, and forgets `nullglob` almost every time, which is precisely the class of mistake you can only catch if you already knew it was there.

There is a real line where bash stops being the right tool, and it's worth naming precisely rather than leaving you to guess. Bash is excellent at gluing commands together, moving files around, checking conditions, and running things on a schedule, exactly the territory this part of the book lives in. It gets uncomfortable fast the moment you need real data structures beyond simple arrays, string manipulation more complex than a `sed` substitution, error handling that needs to do more than check an exit code, or anything that will need to be tested with an actual test framework rather than run and eyeballed. The moment a script you're writing starts to feel like it wants classes, or a proper dictionary, or a library to parse something structured like JSON, that is the signal to graduate to Python, not a sign that you did the bash version wrong. Knowing where that line sits, and switching before you're fifty lines deep into bash doing Python's job badly, is itself a piece of the engineering judgment this book keeps insisting matters more than which language you happen to reach for first.

Rahim built a set of shell-scripting assignments for his own students long before this book existed, and several of them are reproduced in this chapter's DRILL and in the companion repository essentially as he wrote them, since they were his own original material and there's no better way to honor a teacher than to keep using what he actually taught. He also had a standing observation he repeated to every student who panicked at the idea of learning a new programming language: it's easier than it looks, because the actual grammar of programming barely changes from one language to the next. Once you understand variables, conditionals, loops, and functions, the way this chapter just taught them in bash, you already understand the skeleton of Python, JavaScript, Go, or anything else you'll encounter later in this book. What changes between languages is syntax and idiom, how you spell the same four ideas, not the ideas themselves. This is worth believing early, because the fear of a new language is almost always the fear of unfamiliar syntax wearing the costume of a much bigger problem.

---

## DRILL

**Objective:** Write a real, multi-part shell script from scratch, using variables, a conditional, a loop, and a function, then compare it against an AI-generated equivalent.

**Manual Drive:** Write the config-backup script described above: iterate over every `.conf` file in a target directory, copy each to a timestamped backup, log the action, and handle the case where no matching files exist without erroring out. Then, separately, complete this adapted version of one of Rahim's original assignments: write a script that monitors a directory and reports, once, how many files were added or removed since the last time the script ran, using a saved state file to remember the previous count.

**Verification:** Run your backup script against a directory with no `.conf` files first, and confirm it exits cleanly with a sensible message rather than an error. Then add a file and rerun it, and confirm the backup and the log entry are both correct.

**Auto Cruise:** Ask an AI agent to write both scripts from the same plain-English description you worked from. Compare its error handling against yours specifically, since that's the part most first-draft scripts, human or AI-written, get wrong first.

**Stretch:** Rewrite the directory-monitoring script in Python instead of bash, and write one paragraph explaining, concretely, which part of the task got easier in Python and which part, if any, got needlessly more verbose.

---

## NOTES

1. "Luck is what happens when preparation meets opportunity" is widely attributed to Seneca, but the line does not appear verbatim anywhere in his surviving work and the attribution is disputed; treated here as a widely circulated maxim rather than a confirmed quotation.
2. Goethe, J. W. von (1797). "Der Zauberlehrling" ("The Sorcerer's Apprentice"). Quoted here in common English translation.
