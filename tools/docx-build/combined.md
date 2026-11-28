---
title: "CODER WITH VIBES, NOT A VIBE CODER"
subtitle: "How to Do Your Work Using AI Without Outsourcing Your Mind and Soul"
author:
  - "Dan \"Sage\" Khan"
  - "Rahim Ali"
  - "Syeda Ayesha Zeeshan"
date: "In memoriam Rahim Ali (d. December 2025)"
---




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Hail to the Victorious Dead: An Unread Letter to My Mentor

Dear Sir Rahim,

Most people simply spend their lives. You truly lived yours. You did not live for yourself. You lived for those you loved: your family, your friends, and your students. I count myself fortunate to have learned from you face to face. Your legacy lives on through us, through the books you wrote, and through the books we will write in the years to come.

You spent more than twenty years of your life deep within the Linux kernel and the communities built around it. That is the kind of career measured not in titles or accolades, but in patches reviewed, mailing list debates won and lost, and systems kept running so reliably that nobody else ever had to think about why. You could diagnose a kernel panic before you had finished reading the stack trace, then explain it to us patiently, sometimes twice, never once making anyone feel small for asking.

You were never only the kernel. You'd sit down at a chessboard and think four moves past whatever I was seeing, and you gave lectures on the history and civilization of the Muslim world with the same patient rigor you brought to a stack trace, because to you a system's history explained it the same way a codebase's did. I owe much of what I know in this field to you. A great mentor can teach in two years what might otherwise take a decade to learn. That is exactly what you did for me. I came to you with no vision, no experience, only the determination to learn. You saw potential in your students. You saw something in me that I could not yet see in myself. I only hope I have lived up to the expectations and the vision you had for me.

When we spoke after your chemotherapy, following far too long without talking, this book was your idea. We had just finished *Open for Business*, and together we laid the foundation for what would become this work. I still remember debating whether a beginner needed to understand `systemd` before writing a single line of application code. Those conversations shaped this book more than you will ever know.

It breaks my heart that you left this world in December 2025 after your battle with cancer. You never got to see this manuscript completed. Yet I believe that wherever you are, you know I have kept my promise to continue sharing the knowledge you so generously gave us.

Everything in the first part of this book that insists Linux is not optional, that the terminal is not something to fear, that understanding the machine beneath the software is what separates someone who can truly direct an AI agent from someone who is merely hoping it works, those ideas are yours far more than they are mine. I have simply tried to present them the way you would have wanted a beginner to hear them: patiently, without condescension, and without ever pretending that the fundamentals are optional simply because modern tools have become remarkably good at disguising a lack of understanding.

Your work will continue through all of us who had the privilege of learning from you. I am especially grateful that Ms. Shazia, your partner in life, has entrusted me with carrying forward a small part of what comes next, including this book. That continuity means more than any formal acknowledgment could express, so I wanted to state it plainly rather than leave it buried in a footnote.

You often reminded us that knowledge is only valuable when it is shared. Every page that follows carries a piece of that belief, and because of that, a piece of you.

I know you are in a better place now.

Peace, Strength, and Honor.

Truly,

Dani





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Preface

This book has three authors, and it is worth being honest about what each of us actually contributed, rather than letting a cover credit flatten three different histories into one.

I am Dan "Sage" Khan, and the core argument in this book comes out of a career that has never sat still in one lane long enough to specialize narrowly. I served in the navy, where I learned that competence you can perform under pressure is built by doing things yourself first, by hand, until they stop being frightening. I have since worked across cybersecurity, AI engineering, and technology policy, and I am currently a Marie Skłodowska-Curie PhD scholar at the University of Granada, researching secure AI frameworks for autonomous systems using blockchain and knowledge graphs. This is my third book with Taylor & Francis. The first, *Open for Business*, was about the corporate case for open source, and the second, *Third-Party Risk Assessment with AI*, was about what happens to a supply chain when the vendors in it start running on models nobody in the room fully understands. This one is about something closer to the heart, what it actually takes to remain the architect of your own work when the tools around you are good enough to make you forget you're allowed to be one.

And then there is Rahim Ali, who is credited here in memoriam, and whose absence from the finishing of this book is not a formality. Rahim was a solutions architect who spent his career across the financial and technology industries. He worked on open source, most notably as a Linux kernel developer with twenty years in the field, and the original idea that Linux fundamentals should be the non-negotiable spine of a book about AI-assisted development, not a footnote, not an appendix, but the foundation everything else stands on, was his before it was mine. We built the outline for this book together across most of 2025. He passed away in December 2025. What you are reading is the book we designed together, carried the rest of the way by the two of us who are still here to finish it, with his sequencing, his case studies, and his insistence on rigor preserved wherever we could preserve them faithfully rather than merely gesture at them.

Syeda Ayesha Zeeshan is the third co-author, a software engineer based in Karachi, and the person who kept this book honest about what a working developer's day actually looks like when the theory in Part III meets the deadline pressure in Part IV. Where I bring the Linux-and-systems-discipline argument and the philosophical throughline, Ayesha brought the insistence that every worked example in this book actually run, that every piece of code shown is code that was tried, not code that merely looks plausible.

The book you're holding was not, for most of its life, this book. It lived in our notes and in our experience, in our heads and in our hands. The AI boom was just getting under way, and that is when Rahim and I decided that the way the two of us actually solved problems, with AI and with computers both, needed to be put on paper before the learning died with us. What follows is a five-part, thirty-two chapter structure that opens with Linux as an absolute foundation (Part I, *The Forge*), moves through the engineering discipline every developer owes before letting an AI agent near a codebase (Part II, *The Oath*), explains how large language models actually work well enough to use them with intention instead of superstition (Part III, *The Oracle*), walks the reader through building real, working software end to end using a repeatable framework we call the Build Order (Part IV, *To Arms!*), and closes with the argument that made this book worth writing in the first place, that learning to use AI well is the precondition for not being quietly controlled by it (Part V, *Who Watches the Watchmen*).

This is not an anti-AI book, nor is it a pro-AI one. All three of us use AI coding agents daily, and this book would have taken considerably longer to research and organize without them. It is also not a book that pretends the fundamentals don't matter anymore because a model can now write passable code from a one-line prompt. Both of those positions are, in their own way, a refusal to think clearly about the tools in front of us. What this book argues, chapter after chapter, is narrower and more useful than either extreme: you can only safely delegate what you already understand, and the depth of that understanding is what determines whether AI makes you faster or simply makes you dependent. In short, no matter how advanced technology becomes, you never outsource your ability to think and solve problems.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# How to Use This Book

This book was written to be useful to four different readers at once, and it's worth naming them so you know which parts to slow down on and which parts you can move through quickly.

**The complete beginner.** You've never opened a terminal on purpose. Part I is written for you specifically, and it does not assume prior exposure to anything. Take it slowly, run every command yourself, and resist the urge to skip ahead to the AI chapters. The whole argument of this book is that the AI chapters don't work without Part I underneath them.

**The bootcamp graduate.** You can build a CRUD app and you've been told AI will either make you obsolete or make you ten times more productive, and nobody has explained which parts of that are true. You may be able to move faster through Part I, but don't skip it. Most bootcamp curricula skip Linux and systems entirely, and that gap is exactly the one this book exists to close.

**The self-taught developer.** You've been writing code for money for a while, you're comfortable with a terminal, and you picked this book up because you want a framework for using AI agents deliberately instead of by instinct. You can likely move quickly through Parts I and II and spend most of your time in Parts III and IV.

**The engineering manager.** You're not the one typing the prompts, but you're the one deciding how your team is allowed to use AI agents, what gets reviewed, and what the guardrails look like. Part V and Chapter 17 (governance and guardrails) are written with you specifically in mind, though the rest of the book will make you a better reviewer of the work your team produces.

Wherever you land on that list, the book is designed to be read start to finish once, and then kept on a shelf as a reference you come back to chapter by chapter when a specific problem shows up in your actual work.

## Transmission Control

Every hands-on exercise in this book, starting in Part I and continuing through every chapter after it, follows the same two-step pattern.

**Manual Drive** means you do the thing yourself, by hand, with no AI assistance. You type the command. You watch it fail the first time, because it usually will. You fix it, and you understand why the fix worked before you move on. This is not nostalgia for typing. It's the only way to build the number sense that lets you catch an AI agent when it's confidently wrong later.

**Auto Cruise** means you do the same task again, this time delegating it to an AI agent, and you compare the two. Did the agent do what you expected? Did it take a shortcut you wouldn't have taken? Did it quietly make a decision you should have made yourself? You can only answer those questions honestly if you've already done the task on Manual Drive.

The name is a small, deliberate echo of KITT and Michael Knight from *Knight Rider*, an AI that helps, but only after the driver has actually driven. Chapter 14 picks this comparison back up by name once you've met the current generation of AI coding assistants directly.

## The DRILL box

Every chapter, not just the Linux chapters in Part I, closes with a boxed exercise in a fixed five-part format:

- **Objective.** One sentence. What you're actually trying to accomplish.
- **Manual Drive.** Do it yourself, by hand, no AI.
- **Verification.** How you know you got it right, not just that a command ran without an error. These are two different things, and confusing them is one of the most common ways developers, human or AI-assisted, ship something broken with confidence.
- **Auto Cruise.** Do the same task again, this time with an AI agent, and compare the result against what you did by hand.
- **Stretch.** An optional, harder variant for readers who want to push further before moving to the next chapter.

A handful of chapters carry more hands-on ground than one exercise can honestly cover, and those add a sixth block after Stretch, a second drill or a second stretch on a different part of the same material. Treat it the way you'd treat the Stretch itself, worth doing if the chapter's subject is one you actually intend to work in, safe to skip on a first pass if it isn't.

Starting in Part IV, every DRILL box is also explicitly structured as a miniature version of THE BUILD ORDER, the project-planning framework introduced in Chapter 20. By the time you reach the end of the book, running a Build Order should feel like a habit, not a framework you have to consciously recall.

## A note on the code and the companion repository

Every piece of code shown in this book was actually run, not merely written to look plausible. The book has a companion repository containing full starter code, solution branches for both walkthrough projects in Part IV, rule-file templates, and every checklist referenced in the text, structured, deliberately, the same way Chapter 11 teaches you to structure your own projects. Details on accessing it are in Appendix C.

One last thing before you start, because it sets the standard the rest of this book is written to. Be competent first, and be a good person alongside it. Competence without character is a liability, and character without competence does not carry the weight people need it to. This book can only help you with the first half. It is written on the assumption that you are already working on the second.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# PART I: THE FORGE

> "One Ring to rule them all, One Ring to find them, One Ring to bring them all, and in the darkness bind them." - J.R.R. Tolkien, The Lord of the Rings

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/part-01/part-01-the-forge-opener.png)

### The Ground Everything Else Stands On

Here is the thesis of this entire part, stated plainly before we do anything else with it: if you are going to write code, even a weekend proof of concept, you learn Linux first.

Not because every job will require it. Not because a bootcamp curriculum said so. Because you cannot reason about what an AI agent writes, deploys, or breaks if you do not understand the operating system everything you're building ultimately runs on. Of the world's websites whose operating system is publicly known, Unix-family systems, Linux chief among them, run somewhere north of nine in ten. Nearly all serious open-source infrastructure, the containers, the orchestration layers, the cloud platforms themselves underneath their friendly consoles, is built on it. When your AI coding agent writes a Dockerfile, provisions a virtual machine, or configures a deployment pipeline, it is writing instructions for a Linux box, whether you ever see that box directly or not. You can let that fact stay invisible to you, or you can learn it, and only one of those choices lets you catch the agent when it gets something wrong.

This part also opens the book's ownership argument, and it's worth stating directly rather than leaving it as background hum. Windows collects and reports telemetry about how you use your own machine as a matter of default configuration. Apple designs hardware and software together in a way that reliably nudges you toward buying new hardware on a schedule you did not choose. Linux, whatever its rough edges, is a system you can actually inspect, modify, audit, and run for as long as the hardware holds out, because the source code is not a trade secret someone else is keeping from you. That is not a lifestyle preference. It is the difference between renting your own competence from a vendor and owning it outright, and it is the same distinction this book returns to, at a much larger scale, when Part V asks who actually controls your infrastructure bill.

Seven chapters make up this part: the case for Linux itself, the shell as your working environment, the Unix philosophy of small composable tools, shell scripting as real automation, networking and remote machines, virtualization and containers, and orchestration together with the cron jobs, services, and cost awareness that keep a running system alive. None of it is designed to turn you into a full-time systems administrator. All of it is designed to close the gap between a driver and a mechanic, which is the actual argument Chapter 1 opens with.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 1: One thing to Vibe (with) them All

**Gist:**

- *If you're going to write code, even a weekend proof of concept, learn Linux first, not because every job requires it, but because you can't catch an AI agent's mistakes on a system you don't understand.*
- *Three personal stories set the book's real standard: competence built by doing it yourself first, not manual labor forever.*
- *The honest complication: the calculator argument is real, and this book's argument survives it anyway.*

> "An army of sheep led by a lion is better than an army of lions led by a sheep." - Attributed to Alexander the Great

### Linux is not optional

I remember one particular senior from my time in the navy, the officer everyone quietly wanted running a sea evolution when something went sideways. Sea evolutions are exactly the kind of event that reveals who actually knows a ship and who is merely stationed on one: multiple things happening at once, a schedule that does not care whether you're ready, equipment that occasionally has its own opinion about cooperating. Officers who had never done the physical work themselves, who had learned procedures from a manual instead of from doing them, were the ones who panicked when something deviated from the manual's version of events. This particular senior never did. He had done nearly every task himself at some point, by hand, often in worse conditions than the ones we were currently in, and that meant he could read a developing problem the instant it started rather than a few minutes later once someone finally explained it to him in a briefing.

That is not a story about my time in the navy. It is the entire argument of this book, and I am putting it in the first pages on purpose so you don't have to wait two hundred pages to find out what the point was. Competence built by doing something yourself, first, by hand, is what lets you stay calm and useful when the automated version of that thing starts behaving strangely. An AI coding agent is, in this specific sense, no different from a sea evolution running slightly off-script. The people who can direct it, catch its mistakes, and stay calm while doing so are the people who already know, in their hands, what the agent is actually doing under the hood. Everyone else is reading the manual for the first time while the ship is already moving.

If you picked up a book with "coder" in the title expecting the first real chapter to be about a programming language, this is the part where I ask you to trust the detour. This book will get to languages, frameworks, prompting, and AI agents in enormous, hands-on detail. But every one of those things runs on top of something, and that something is, in the overwhelming majority of professional and production cases, Linux.

The number is not close. Unix-family systems, Linux chief among them, run 91.9 percent of the world's websites where the operating system is known, and every one of the TOP500 supercomputers has run Linux since November 2017 (W3Techs; TOP500.org). Nearly the entire stack of tools this book will spend the rest of its pages on, Docker, Kubernetes, the cloud platforms whose consoles make everything look like a friendly web dashboard, the CI/CD pipeline that ships your code, sits on top of a Linux kernel somewhere, whether or not the interface in front of you ever shows you that fact directly. When your AI coding agent writes a Dockerfile, provisions a virtual machine, configures a systemd service, or debugs a deployment failure, it is reasoning about a Linux system. If you don't understand that system, you have no way to know whether the agent's reasoning about it was any good, only whether the output looked plausible. Those are very different things, and confusing them is the single most common failure mode this entire book is trying to prevent.

This is also, not incidentally, an argument about ownership. Windows ships with telemetry collection as a default, not an opt-in. Apple designs its hardware and software together in a way that reliably nudges you toward buying new hardware on a schedule the company chose, not you. Linux is not perfect, and it will occasionally make you work harder for something a polished commercial operating system would have handled invisibly. But it is a system you can actually inspect down to the source code, modify to suit your own needs, audit for what it is actually doing with your data, and run for as long as the hardware physically holds out. For a developer specifically, that translates into something concrete: you can run a full production-grade stack, a database, a web server, a container runtime, on a machine you completely control, without asking anyone's permission or reporting your usage back to a vendor whose business model may not be aligned with yours. Freedom, competence, and independence, the three words I keep coming back to throughout this book, are not abstractions here. They mean you decide what your machine does, you understand why it does it, and you are not economically or technically trapped by a company that would prefer you didn't have those first two things.

> **PIT STOP:** open whatever machine you actually use daily and check, concretely, one piece of telemetry or forced-obsolescence behavior it exhibits, a settings page listing what usage data gets sent back, or a hardware requirement bump on the last major OS update, and write one sentence on what owning that same layer on Linux would look like instead.

Let me be explicit about what this book is not about, because I want to say it once, clearly, and not have to keep circling back to it. This is not a book about getting stuck on syntax, missing full stops or commas or dashes or semicolons, or the difference between single and double quotes in a shell script. Those things matter, but an AI agent will handle most of them for you today, and it will handle more of them tomorrow. This book is about understanding the nuts and bolts of how software actually runs well enough that you can build real, scalable systems in partnership with AI, and know the moment it is lying to you, whether that lie is a hallucinated API, a security hole disguised as a working feature, or an architecture decision that will quietly cost you a great deal of money eleven months from now. A weekend proof of concept and a production system can look identical in a demo and still be worlds apart underneath, and Chapter 8 names exactly where that gap first breaks, publicly and expensively, for people who skipped the argument this book is about to make.

I want to give you a second story, because the first one explains why competence matters, and this one explains exactly how much competence, and why. On one of my postings, the commanding officer had a standing requirement that every deck officer memorize the ship's engine plant, its weapons systems, and its bridge instrumentation, down to individual knobs and switches, in full. Nobody expected a bridge watchkeeper to personally run the engine room on a routine watch. That was never the point. The point was that knowing the ship that completely is what lets an officer become, in the phrase we actually used, one with the ship. Which, I am fairly sure, is what Yuri is doing to you in the old Red Alert game every time he says "Be one with Yuri." The idea is to be able to read a developing problem the instant its first symptom appears, rather than several minutes later once someone from below decks radios up an explanation. An officer who had merely read the manual, without that depth, was a liability the moment something happened that the manual hadn't quite anticipated, which is most real emergencies.

This is where the driver-and-mechanic distinction in this book actually comes from, and I want to state it precisely, because it is easy to hear it as "learn to do everything by hand forever," which is not what I'm arguing and would be bad advice if I were. You do not need to be a mechanic to be a good driver. You do not need to personally rebuild a transmission to drive well and safely at speed. But you do need to know, at minimum, what the parts under the hood are, roughly how they work together, and what it feels like when something is wrong, a strange sound, a pull to one side, a smell that shouldn't be there. That knowledge is what lets you catch a problem before it strands you, and it's what lets you tell a mechanic exactly what's wrong instead of handing over your car and hoping. An AI coding agent is the mechanic in this analogy. A good one is fast, competent, and usually right. But "usually right" is not the same as "always right," and the entire value of this book is teaching you to be a driver good enough to notice the difference, every time it matters. Chapter 20 picks this distinction back up directly, with a third layer added above driver and mechanic both.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-01/driver-mechanic-architect.drawio.png)

**Figure 1-1: Driver, Mechanic, Architect**

That is the actual justification for what this book calls Manual Drive, which you'll meet formally in a moment. It is not nostalgia for typing commands by hand. It is the discipline of building, once, deliberately, the number sense that lets you catch an AI agent when it is confidently, fluently wrong. Put plainly, in a line worth carrying through the rest of this book: a ship is only ever as good as the officer who commands her, and an AI agent is only ever as good as the developer directing it. Notice, too, that none of this is an argument for refusing the calculator, or refusing the AI agent, any more than it's an argument for refusing to ever get on a ship you didn't personally build. It's an argument for the middle ground between those two extremes, competent enough to catch the tool when it's wrong, humble enough to actually use it once you can.

> "Nothing in excess." - The Delphic maxims, Temple of Apollo at Delphi

I want to name a complication in this argument directly, rather than let a sharp reader spot it first and conclude I'm being naive. My schoolteachers made me memorize multiplication tables, elevens, twelves, the whole set, on the explicit grounds that I would not always have a calculator on hand. They were wrong about that specific prediction. I have a calculator with me literally every day of my adult life. It's called a mobile phone, or a cell phone for most of you, or a celly if you're a teenager. It is more powerful than the calculators my teachers were imagining, and it is never more than an arm's length away. It also tells me the date and the time, both of which we were expected to keep in our heads during class. Wrist watches are now nothing more than a style choice.

So were they simply wrong, and is this book's argument about Linux the same kind of outdated caution, worth ignoring the moment a good enough AI agent shows up? I don't think so, and here is why. My teachers were reaching for something real, they just never articulated it well, and the specific prediction they made turned out false while the underlying instinct turned out true. Memorizing those tables built a number sense that lets me catch a calculator the instant it's wrong: a misplaced decimal, a typo'd digit, a total that's obviously off by a factor of ten because I already know, roughly, what the answer should look like before the calculator tells me. Without that number sense, a wrong answer from a calculator looks exactly as authoritative as a right one.

That is precisely the claim this book is making about Linux, and I want to be exact about its shape, because the shape is the whole argument. The claim is not "you will never have AI to help you," which would be false in the same way "you will never have a calculator" turned out to be false. The claim is: you need enough number sense about your own systems, your shell, your filesystem, your processes, your network, to catch an AI agent the moment it is confidently wrong, because a wrong answer from a fluent AI coding agent looks exactly as authoritative as a right one, and considerably more authoritative than it deserves to. Naming this complication directly, instead of pretending it doesn't exist, is what keeps this book's central argument honest rather than merely nostalgic for a version of software development that AI has genuinely, permanently changed.

### A real history lesson

There is a temptation, in a book like this one, to reach for Linux purely as a metaphor, a stand-in for "learn the fundamentals," and move on. I want to resist that, because the actual history of how Linux and Git were built is a genuine case study in engineering discipline, not just a convenient story, and it deserves to be told as one.

Linux began as a hobby project. Linus Torvalds started it as a personal operating system kernel, initially with no grand ambition of running most of the world's servers three decades later, and released it to a small community rather than keeping it closed. What made it durable was not the original code, most of which has long since been replaced, but the review culture that grew up around it: a public mailing list where patches were submitted, argued over bluntly, sometimes rejected outright regardless of who submitted them, and only merged once they survived that scrutiny. Reputation bought you a hearing, not an exemption. That culture of blunt, public, patch-by-patch review is a large part of why a kernel maintained by thousands of contributors across three decades has remained as stable and trustworthy as it has. Discipline, applied consistently and without deference to seniority, produced a result that no individual genius could have produced alone.

Git is the second half of this story, and it is, if anything, a sharper example. In 2005, the Linux kernel project lost access to the proprietary version-control tool it had been using, on short notice, for licensing reasons outside the community's control. Torvalds' response was to write a new version-control system essentially from scratch, in roughly ten days, driven by necessity rather than any long-simmering ambition to enter the version-control-software business. What matters for this book is not the speed, impressive as it was, but the design choices that speed forced into the open. Git is distributed, meaning every clone of a repository is a complete copy of its history, not a thin client dependent on one central server staying alive. Every object in a Git repository, every commit, every file at every point in its history, is identified by a cryptographic hash of its own content, which means history cannot be silently rewritten without the rewrite being immediately, mathematically detectable. Those are not arbitrary engineering preferences. They are a direct expression of the same values as the review culture that produced Linux itself: no single point of failure, no unverifiable authority, everything checkable by anyone who cares to check it.

I'm telling you this not as trivia, but because it is the same standard this book is going to hold AI-assisted development to, starting in Part II and running through the rest of the book. A tool built by a culture of rigorous, unglamorous review produces something durable. A codebase built by "trust me, it works" produces something that looks fine until, at the worst possible moment, it isn't. You are going to spend a great deal of this book learning to be the reviewer Linux's mailing list culture already knew it needed, applied to whatever an AI agent hands you.

> **PIT STOP:** you don't need git installed or a terminal open for this one, a web browser is enough. Open any public project on github.com, your own if you have one, or a well-known open-source project if you don't, and click into its "commits" tab. Read the last twenty commit messages and check whether they actually explain why a change was made, the way Linux's own review culture demanded, or just what changed. Find one weak commit message that only says what changed, and write, in one sentence, what a stronger version explaining the reason would have said instead.

Before I hand you off to Chapter 2, one practical question needs a straight answer, because the DRILL at the end of this chapter is about to ask you to have a Linux environment already running, and "which one" is a genuinely confusing question to google your way through. There are dozens of distributions, and most articles ranking them are written by people who already know enough Linux that they've forgotten what it's like not to.

So here's my actual answer, not a hedge: if you're starting from nothing, install Ubuntu. Don't overthink this. Ubuntu has the largest community of any desktop Linux distribution, which matters enormously in practice, because it means that when something breaks, and something will break, the exact error message you're staring at has almost certainly been posted, answered, and archived somewhere already. It's built on Debian, which is why Chapter 2's `apt` commands work on it directly, and it defaults to a Long Term Support release every couple of years, meaning you get years of security updates without being forced to reinstall your whole system to stay current. It's also, not coincidentally, the distribution most AI coding agents have seen the most of in their own training, which means the commands they suggest you run are more likely to actually match what's in front of you.

Once you've spent real time on Ubuntu, and only once you have, it's worth knowing what else is out there, because you'll eventually want to make an informed choice instead of just staying put out of inertia.

**TABLE 1.1: Picking Your First Distro**

| Distribution | Use case |
|---|---|
| Ubuntu | Everyone starting out: the biggest community, the most documentation, the most AI-agent familiarity, and an `apt`-based package system you'll reuse everywhere else in this chapter |
| Linux Mint | A reader coming straight from Windows who wants the gentlest desktop: built on Ubuntu, with a deliberately traditional layout and even fewer surprises |
| Debian | Someone who's outgrown Ubuntu's defaults and wants the thing Ubuntu itself is built on: more minimal, more manual, rock-solid stability, a genuinely good second distribution |
| Fedora | A developer who wants newer software and a Red Hat-family system (`dnf` instead of `apt`): closer to what a lot of enterprise Linux (RHEL) actually looks like, useful if that's where your career is headed |
| Arch (or Manjaro) | Someone who actually wants to learn Linux internals by being forced to configure everything by hand: nothing is decided for you, which is exactly the point, and exactly why it's a bad first distribution |
| Kali Linux | A cybersecurity or penetration-testing specialist, not a general developer: ships preloaded with a full offensive-security toolkit you almost certainly don't need yet, and is missing a lot of the ordinary desktop convenience a beginner actually wants |

That last row deserves a direct word, because Kali is famous enough that a lot of beginners assume it's simply "the Linux for people who are serious." It isn't. It's a specialized distribution built for a specialized job, security auditing and penetration testing, the territory Part II of this book will actually get into. Installing it as your first, only, daily-driver Linux system is a little like buying a fully outfitted tactical vehicle to learn how to parallel park. You'll get there eventually if that's the direction your career actually takes, and when it does, you'll already know enough Linux, from having started on something simpler, to actually understand what Kali's tools are doing instead of just running them because a tutorial said to. Start on Ubuntu. Everything else on this list is a "later," not a "day one."

Here is the plan, concretely. The rest of Part I takes you through the shell as a working environment rather than a black box, the Unix philosophy of small composable tools, real shell scripting, networking and remote machines, virtualization and containers, and orchestration together with the cron jobs, services, and basic cost awareness that keep a real system alive day to day. None of this is designed to turn you into a full-time systems administrator. All of it is designed to close the specific gap between a driver and a mechanic that the knobology story above describes.

Two devices will run through every chapter from here forward, and I want to introduce them now so they don't feel like an unexplained running joke later.

**Manual Drive and Auto Cruise.** Every hands-on exercise in this book is done twice. First on Manual Drive: you type the command yourself, you watch it fail the way commands do the first time, you fix it, and you understand why the fix worked before moving on. Only once that is comfortable does the book show you Auto Cruise: the same task, delegated to an AI agent, so you can compare what the agent did against what you already know from having done it yourself. The name is a quiet nod to Michael Knight and KITT, an AI that helps, but only because the driver had already driven before trusting the car at speed. You'll meet that comparison by name directly in Chapter 14, once you've actually met the current generation of AI coding assistants.

**The DRILL box.** Every chapter in this book, all the way through Part V, closes with a boxed exercise in the same five-part shape: an Objective stated in one sentence, a Manual Drive step done without AI, a Verification step that checks you actually got it right rather than merely watching something run without an error, an Auto Cruise step done with AI assistance for comparison, and an optional Stretch variant for readers who want to push further. This is what keeps the theory in this book and the practice of it welded together, chapter by chapter, instead of exiled to a workbook nobody opens.

You now have the whole shape of the argument: why Linux, why by hand first, and why that's not nostalgia. Chapter 2 puts you in front of an actual terminal.

---

## DRILL

**Objective:** Confirm you have a working Linux environment you can return to for every exercise in Part I, and take your first honest look at what's actually running underneath it.

**Manual Drive:** If you don't already have one, set up a Linux environment now, a virtual machine, a cloud VPS, or Windows Subsystem for Linux if you're not ready to leave Windows entirely yet (you will be, by the end of Part I). Once you have a terminal open, run `uname -a` and read the output line by line until you can explain what each field means. Then run `cat /etc/os-release` and identify your distribution and version.

**Verification:** You should be able to state, without looking anything up a second time, which kernel version you're running and which Linux distribution you're on, and explain in one sentence what a kernel actually is.

**Auto Cruise:** Ask an AI coding agent to explain the output of both commands back to you, then compare its explanation against your own. Where did it add detail you didn't have? Where, if anywhere, did it get something subtly wrong? Key thing is that even if AI is doing it for you, you should be in control and you should know what has happened so that in case of issues you can work your way back to solve them. On ships, we used to run fire drills as Officer of the Day. The OOD is not going to fight the fire personally. But the OOD is supposed to know how the extinguishers work, how the ship's firefighting system works, how the parties are organized and who reports to whom. Everyone else does the actual work, and the OOD still has to keep a grip on what is happening. That is exactly what you are doing here on Auto Cruise.

**Stretch:** Find and read the `README` or top-level documentation for the specific Linux distribution you chose. Identify one design decision that distribution made differently from a major alternative, and write one sentence on why that decision might matter for a developer.

---

## NOTES

1. The line "an army of sheep led by a lion is better than an army of lions led by a sheep" is widely attributed to Alexander the Great across popular and business-advice sources, but no reliably documented primary source for the attribution exists; treated here as folklore with a real point, not a sourced historical quote. However, I am going to use this quote anyways because this is really practical advice.
2. W3Techs, "Usage Statistics and Market Share of Unix for Websites," w3techs.com (accessed 2026-08-07 13:03) (Unix-family operating systems run 91.9 percent of websites where the OS is known; this is a live, continuously updated figure and should be re-checked against the current page rather than treated as fixed).
3. TOP500.org, November 2017 list announcement; OMG! Ubuntu and it's FOSS, contemporaneous coverage confirming all 500 of the world's top supercomputers have run Linux since that list.
4. The Linux kernel's mailing-list review culture and Git's 2005 origin (Torvalds writing a new version-control system after losing free access to BitKeeper, functional within roughly ten days) are widely documented; see git-scm.com's own "A Short History of Git" and the GitHub Blog's 20th-anniversary interview with Torvalds for a primary-source-adjacent account directly from the person involved (accessed 2026-08-07 15:20).
5. "Nothing in excess" (Meden agan) was one of the maxims inscribed at the entrance of the Temple of Apollo at Delphi, attested from at least the fifth century BC; ancient sources including Pausanias credit its authorship variously to the Seven Sages of Greece or to Apollo himself, with no single author reliably documented, the same folklore-with-a-real-point status this chapter already gives the Alexander the Great line above.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 2: Speak, Friend, and Enter

**Gist:**

- *The terminal isn't a locked door with a trick to it. It's a direct, programmable way to tell your computer what you want.*
- *The filesystem, permissions in real octal math, and package management are the actual vocabulary of "knowing your own system," and every major directory in the tree, not just the four or five everyone mentions, has a real, nameable job.*
- *Knowing which distribution family (Debian, Red Hat, Arch, and the rest) you're actually running tells you which package manager applies before you type a single command.*
- *Daemons, `systemctl`, and `journalctl` are how you see what your system is actually doing in the background, and which log to check depends on which question you're actually asking.*
- *Lean on `man` before a search engine; the answer on your machine, today, beats a stranger's five-year-old forum post.*

> "If you know the enemy and know yourself, you need not fear the result of a hundred battles." - Sun Tzu, The Art of War

There's a moment in *The Lord of the Rings* where Gandalf stands in front of the Doors of Durin for what feels like an unreasonably long time, convinced the entrance requires a password, when the actual instruction carved above the door was never a riddle at all. It says, plainly, "speak, friend, and enter." The door opens the moment someone simply says the word "friend" in Elvish. Gandalf overcomplicates it because he assumes a locked door must guard something with a trick to it.

### The Shell Is Your Cockpit

New developers do almost exactly this with the terminal. They assume it must be some cryptic, hostile interface designed to keep them out, when it is, underneath the intimidating black screen, a remarkably direct way of telling your computer exactly what you want, without a graphical interface's layer of buttons and menus standing between your intention and the machine actually doing it. This chapter's job is to make the shell feel like what it actually is: your cockpit, not a locked door.

Linux organizes almost everything you will ever touch as a file, in a single tree rooted at `/`. Not just your documents and code, but devices, running processes, and kernel configuration all show up somewhere in that same tree, represented as files you can read, and sometimes write to, using the exact same tools. This is not a cute design flourish. It means the skills you build to navigate and manipulate ordinary files, `ls`, `cd`, `cat`, `cp`, `mv`, work, with very little modification, on things that a graphical operating system would hide behind entirely separate, special-purpose control panels.

Most tutorials stop at four or five of these directories and leave the rest as unexplained scenery you're supposed to absorb by osmosis. That's backward for a book built around AI-assisted work specifically, because an agent editing a file under `/etc` and an agent editing a file under `/opt` are doing two very different things, one touching system-wide behavior every user and process depends on, the other touching one vendor's self-contained add-on, and you need to recognize which is which before you approve either change. Treat the table below as a real reference to come back to, not a one-time read, with a concrete scenario attached to each entry rather than a bare definition.

**TABLE 2.1: The Linux Directory Tree**

| Directory | Purpose |
|---|---|
| `/` | The root of the entire tree; everything else, including other physical drives once they're mounted, is a subdirectory of this one. You'll almost never work directly in `/` itself; it's just what everything else in this table is relative to. And yes, the running joke in Linux circles is that our slashes point forward while Windows points its slashes back, which tells you which of the two is moving ahead |
| `/home` | Personal directories for each user on the system, `/home/dan`, `/home/ayesha`. Your own dotfiles, downloads, and project checkouts live under here; it's the one part of the tree that's entirely yours |
| `/etc` | System-wide configuration files, mostly plain text, mostly readable, which is why Chapter 7 has you editing files under it directly rather than clicking through a settings app: editing `/etc/ssh/sshd_config` to disable password authentication (Chapter 5), or `/etc/fstab` to make a drive mount automatically at boot |
| `/var` | Data that changes constantly while the system runs: logs, mail spools, cached package data, databases' own data files. `/var/log/syslog` or `/var/log/journal` is the first place you look the moment a service crashes and you need to know why |
| `/bin` and `/sbin` | Essential executable programs (`/bin`) and essential system-administration programs (`/sbin`), needed even in a minimal boot environment; on most modern distributions these are now just symlinks into `/usr/bin` and `/usr/sbin`, which running `which ls` and following the path will show you directly |
| `/usr` | The bulk of installed software and its supporting data: `/usr/bin` for the programs themselves, `/usr/lib` for the libraries they depend on, `/usr/share` for documentation and icons, `/usr/local` reserved for software you compile and install yourself, outside your package manager's control. When `apt install`'s output tells you where a new tool landed, it's almost always somewhere under here |
| `/opt` | Optional, self-contained third-party software a vendor prefers to keep bundled together rather than scattered across the standard `/usr` layout. A commercial application or a large standalone tool installs itself entirely under `/opt/vendor-name/` so a clean uninstall is just deleting that one folder |
| `/tmp` | Scratch space, world-writable, that typically gets cleared on reboot: a place to write a throwaway intermediate file, never a place to store anything you'd be upset to lose |
| `/dev` | Device files, the actual mechanism behind "everything is a file" applied to hardware: `/dev/sda` for a whole disk, `/dev/null` for a destination that discards anything written to it, as in `command > /dev/null 2>&1`, a genuinely common pattern in scripts and cron jobs (Chapter 7) |
| `/proc` | A virtual filesystem, generated live by the kernel, exposing running process and kernel state as if it were ordinary files, even though none of it exists on disk. `cat /proc/cpuinfo` or `cat /proc/meminfo` reads live hardware detail directly from the kernel, no separate command needed |
| `/sys` | Another virtual, kernel-generated filesystem, narrower and more structured than `/proc`, exposing devices and kernel subsystems for inspection and, in some cases, live tuning, like checking a laptop's current battery charge threshold by reading a file under `/sys/class/` |
| `/boot` | The Linux kernel image itself, the initial RAM filesystem (`initramfs`), and the bootloader's own configuration. You'll rarely touch this by hand, but it's the literal answer to "where does GRUB actually find the kernel to load," the second step in the boot chain this chapter walks through below |
| `/root` | The superuser's own home directory, deliberately kept separate from `/home` so a misconfigured or full `/home` partition can never lock the one account that can fix it. Logging in as `root` directly (rare, and usually a sign you should have used `sudo` instead) lands you here, not in `/home` |
| `/run` | Runtime data that needs to exist only while the system is up: process IDs of running services, sockets, other state a service needs to find quickly, rebuilt fresh every boot, like a service's own PID file letting `systemctl` know it's already running without scanning the whole process table |
| `/srv` | Data a system is actively serving to others, a web server's own site content, an FTP server's shared files. Hosting a small static site under `/srv/www/` rather than burying it somewhere under `/home` means a backup of "everything this machine serves" is one clean directory to point at |
| `/media` and `/mnt` | Where removable and temporarily mounted filesystems get attached: `/media` for automatically mounted removable drives (a plugged-in USB stick), `/mnt` conventionally reserved for something you mount by hand for a specific, temporary reason, exactly where this chapter's own USB partitioning drill expects your NTFS and FAT32 partitions to show up |

One shorthand is worth nailing down before you go any further, because you'll see it in nearly every command example from here forward: `~` is a shell shortcut for your own home directory, `/home/<your username>`, nothing more mysterious than that. `cd ~` and `cd /home/dan` do exactly the same thing if you're logged in as `dan`; `~/projects` means `/home/dan/projects`. It exists purely so you never have to type or hardcode your own username into a path, and it's why you'll see `~/.bashrc` or `~/.ssh/` referenced constantly without anyone bothering to spell out the full `/home/...` path first.

Navigating this tree is a small number of commands used constantly: `pwd` to print where you currently are, `cd` to move somewhere else, `ls` to see what's in the directory you've moved to, and `-l` or `-a` as flags on `ls` when you want more detail or want to see hidden files, the ones whose names start with a dot. Run these commands until moving through a filesystem from the command line feels as natural as clicking through folders in a graphical file browser, because it needs to, before the next chapter asks you to start chaining commands together.

One small piece of job control is worth knowing cold, because it's the single most common panic moment for anyone new to a terminal-native AI coding agent like Claude Code: `Ctrl-Z` doesn't quit or kill the process running in your terminal, it suspends it, pausing it in place and handing you back your prompt. The process is still there, paused, not gone, and `fg` brings it right back to the foreground exactly where it left off. This is genuinely easy to trigger by accident, reaching for a shortcut you meant for something else, and the panicked instinct to close the terminal entirely and start over is almost always the wrong move compared to just typing `fg`. `jobs` lists everything currently suspended or running in the background if you've lost track, and `bg` resumes a suspended job in the background instead of the foreground, if that's what you actually wanted.

Learn to lean on `man` early rather than reaching for a search engine every time. Every standard command ships with a manual page, accessed by typing `man` followed by the command's name, and reading it is a faster, more reliable habit than guessing at flags from a five-year-old forum post. `man ls` will tell you, accurately and completely, every flag `ls` supports, on your system, today, not on whatever system a stranger on the internet happened to be using when they wrote their answer.

This is also the right chapter to plant a joke that's funnier the more Linux you actually know, because the punchline depends on knowing better: if someone ever tells you that `rm -fr /` will remove French from your machine, since `-fr` so obviously stands for "French," do not follow their instructions, and quietly reconsider taking any further advice from them. The flags are `-f` for force and `-r` for recursive, in either order, and what that command actually does is force-delete everything it can reach starting from the root of your filesystem. No language pack involved. Knowing that cold, instantly, without needing to look it up, is exactly the kind of number sense this book keeps arguing for.

Linux was built from the beginning as a multi-user system, which means every file and every process belongs to someone, and permission to touch it is checked, every time, before anything happens. Every file has an owning user and an owning group, and three categories of people who might want to interact with it: the owner, the group, and everyone else. For each of those three categories, Linux tracks three permissions: read, write, and execute.

Run `ls -l` in any directory and you'll see this represented as a ten-character string at the start of each line, something like `-rwxr-xr--`. The first character indicates the file type, a dash for an ordinary file, `d` for a directory. The next nine characters are three groups of three: the owner's read-write-execute permissions, then the group's, then everyone else's. `rwx` means all three permissions are granted; a dash in any of those nine positions means that particular permission is denied.

This is also commonly expressed in octal notation, and it's worth actually doing the arithmetic once rather than memorizing a chart. Read is worth 4, write is worth 2, execute is worth 1. Add the ones you want to grant for each category, and you get a single digit, and three digits together describe the whole file. `rwxr-xr--` becomes 7 (4+2+1) for the owner, 5 (4+0+1) for the group, and 4 (4+0+0) for everyone else, written as `754`. When you later run `chmod 754 deploy.sh` to make a script executable by you and readable by your group but not writable by anyone but you, you'll actually understand what those three digits mean, instead of copying a number from a tutorial and hoping.

`chown` changes who owns a file; `chmod` changes what's permitted; `groups` shows you which groups your own user belongs to. None of these commands are exotic. All of them matter enormously the moment you're managing a server that other people, or other automated processes, also have access to, which is precisely the situation Chapter 7 puts you in.

A usergroup is just a named bucket of user accounts, and the reason it exists is to avoid setting permissions on a file one account at a time. Add three developers who all need write access to a shared project directory to a `developers` group, set that group as the directory's owning group, grant the group write permission once, and every member gets it, present and future, without touching a single file's permissions again the day a fourth developer joins. `groupadd developers` creates one, `usermod -aG developers dan` adds an existing user to it, and `/etc/group` is the plain-text file recording who belongs to what, readable the same way everything else on this tree is readable. This is also where "userspace" earns a precise definition rather than staying a vague phrase you've seen used elsewhere in this chapter: userspace is everything that runs as an ordinary, restricted process, subject to exactly the permission and ownership rules this section just covered, as opposed to kernel space, the privileged layer underneath it that owns the hardware directly and enforces those rules in the first place. Every command you've run in this chapter, `ls`, `chmod`, your shell itself, is a userspace process; the kernel is the one thing beneath all of them checking whether each one is actually allowed to do what it's asking.

> **PIT STOP:** run `groups` to see every group your own user belongs to, then `cat /etc/group | grep sudo` (or `wheel` on a Red Hat-family system) to see exactly which accounts, yours included if you can run `sudo`, are members of the group that grants administrator privileges. That file is the real, readable answer to "who on this machine can become root," no guessing required.

> "It opens on the magic words 'open sesame' and seals itself on the words 'close sesame.'" - Ali Baba and the Forty Thieves, One Thousand and One Nights

Every major Linux distribution ships with a package manager, a tool that installs, updates, removes, and searches for software from a trusted, versioned repository, rather than you downloading a random installer from a random website and hoping. Debian-family distributions, including Ubuntu, use `apt`. Red Hat-family distributions use `dnf` (or its predecessor `yum`, which you'll still encounter on older systems). The commands differ slightly, but the shape of the workflow is identical everywhere: `search` to find a package, `install` to add it, `update` (or `upgrade`) to bring installed packages current, `remove` to take something back out.

This matters for a reason beyond convenience. A package manager tracks dependencies, so installing one tool that needs three others happens correctly and automatically, and it gives you a clean, reversible way to remove software later without hunting down stray files by hand. When an AI agent suggests installing something on a server it's helping you set up, knowing how to read exactly what `apt install` is about to do, and undo it cleanly if it turns out to be the wrong call, is a small, concrete piece of the driver competence this whole book keeps coming back to.

> **PIT STOP:** since you now know what `apt install` actually does, use it on something with zero practical purpose whatsoever. Run `sudo apt install cmatrix` (or `sudo dnf install cmatrix` on a Red Hat-family system), then just type `cmatrix` and watch your terminal turn into the falling green code from *The Matrix*. It does nothing for your career. It's a genuinely fun way to feel like you're finally speaking the machine's own language, and it's worth having open the next time someone walks past your desk.

`apt` itself isn't the whole story, though, and it's worth knowing what's underneath it. `apt` is a wrapper around `dpkg`, the actual package installer for the Debian family; `apt` adds dependency resolution and repository fetching on top of `dpkg`'s own lower-level job of unpacking a `.deb` file and registering it with the system. That distinction matters the moment you're handed a `.deb` file directly, downloaded from a vendor's own website rather than pulled from a repository: `sudo dpkg -i package.deb` installs it, but `dpkg` won't fetch missing dependencies the way `apt` does, so a `dpkg -i` that fails on a dependency error gets fixed with `sudo apt install -f` afterward, which finishes the job `dpkg` couldn't. `dpkg -l` lists everything currently installed, and `dpkg -L <package>` lists every file a given package actually put on disk, useful the moment you're trying to figure out where a piece of software's config file or binary landed. Red Hat's equivalent lower-level tool is `rpm` (`sudo rpm -i package.rpm`, `rpm -qa` to list installed packages), sitting under `dnf` the same way `dpkg` sits under `apt`.

Sometimes neither a repository package nor a vendor's `.deb` exists at all, and the only path is compiling the software yourself from its own source code, the same thing a package maintainer does before you ever get to type `apt install`. The classic pattern, going back decades, is `./configure && make && make install`: `configure` checks your system for the compilers and libraries the software needs and generates a Makefile tailored to what it found, `make` actually compiles the source into a working binary using that Makefile, and `make install` copies the result into place, typically under `/usr/local` specifically because that's the directory this chapter's own filesystem table above reserved for exactly this: software your package manager doesn't know about and can't track. That last part is the real cost of compiling from source: `make install` doesn't register with `dpkg` or `rpm` at all, so there's no clean `apt remove` waiting for you later, only whatever uninstall target the project's own Makefile happens to define, if it defines one. Compile from source when you genuinely need a version newer than your distribution ships, or a build option a packaged binary doesn't include, not as a default habit; reach for your package manager first every other time.

> **PIT STOP:** find one file your distribution's package manager actually installed, `dpkg -L <package>` on Debian/Ubuntu or `rpm -ql <package>` on Red Hat/Fedora, and open it. Confirm for yourself that "installing a package" really is just files getting copied to specific places and tracked, nothing more mysterious than that.

"Debian-family" and "Red Hat-family" are doing real work in that paragraph, and it's worth pulling that thread further, because nearly every distribution you'll ever run into is either one of a small handful of genuinely independent projects, or a "flavor" built on top of one of them, reusing its package format and most of its underlying tooling while changing what ships by default, who maintains it, and what it's actually optimized for. Knowing which family a distribution belongs to tells you, immediately, which package manager it uses and roughly how conservative or bleeding-edge its software tends to be, before you've read a single word of its own marketing.

**TABLE 2.2: Linux Distribution Families**

| Family | Package tool | Flavors |
|---|---|---|
| Debian (Ian Murdock, 1993) | `apt` / `.deb` | Ubuntu (and Ubuntu's own children, Linux Mint, Pop!_OS): the default recommendation from Chapter 1, broad community, LTS stability. Kali Linux: a penetration-testing toolkit, not a beginner's daily driver, genuinely overkill and mildly counterproductive to learn Linux on first |
| Red Hat (Marc Ewing, 1994; Red Hat Software formed with Bob Young in 1995) | `dnf` (formerly `yum`) / `.rpm` | Fedora, Red Hat's own fast-moving upstream testbed: recent software, a preview of where RHEL is heading. CentOS Stream, Rocky Linux, and AlmaLinux, community rebuilds of RHEL itself born after CentOS's original model changed in 2020: production servers that need RHEL's exact stability and long support window without RHEL's license cost |
| Arch (Judd Vinet, 2002) | `pacman` | Manjaro, EndeavourOS: a rolling release with genuinely the newest package versions available anywhere, and a legendarily good wiki even non-Arch users read; the tradeoff is that you set up nearly everything yourself, by design, which makes it a poor first distribution and a good second or third one |
| Gentoo (Daniel Robbins, 1.0 released March 2002) | `portage`, source-based | Funtoo: compiles software from source on your own machine rather than installing prebuilt binaries, trading real install time for packages tuned specifically to your hardware; a genuinely deep-learning distribution to run, not a productivity one |
| SUSE (1992) | `zypper` / `.rpm` | openSUSE (community) alongside SUSE Linux Enterprise (commercial): strong in enterprise and European markets specifically, with YaST, one of the more mature all-in-one system-configuration tools across any distribution |
| Slackware (Patrick Volkerding, 1993) | none built in; manual or third-party | Few direct flavors, most influence is historical: the oldest Linux distribution still actively maintained, deliberately minimal and close to upstream software with no distribution-specific patching, a genuinely different philosophy from every "make it easy" flavor above it |

None of this is trivia for its own sake. The moment an AI agent hands you a shell command that starts with `apt` on a machine that's actually running Fedora, recognizing the mismatch instantly, rather than running it and watching it fail, or worse, half-succeed, is exactly the kind of small, fast pattern-match this chapter is trying to build into instinct.

> **PIT STOP:** install one package with your distribution's package manager, then run the command that lists what got installed as a dependency alongside it, `apt show <package>` or `dnf info <package>`, and name, out loud or in a note to yourself, why each dependency was necessary.

Here's the actual point of everything this chapter just walked through: once you genuinely know one distribution, you already know how to handle any of them, because what changes between distributions is a thin, predictable layer sitting on top of a shared foundation that doesn't move. The filesystem tree from earlier in this chapter, the permission model, `systemd` and `journalctl`, the kernel underneath all of it, none of that changes from Ubuntu to Fedora to Arch. What actually changes, every time, is a short, checkable list: the package manager and its command syntax (`apt` versus `dnf` versus `pacman`), where configuration for a given service tends to live and how aggressively the distribution pre-configures it for you versus leaving it blank, the default shell and init system (rare to differ now that `systemd` and `bash` both dominate, but worth confirming rather than assuming), and how conservative or bleeding-edge the default package versions are, which tells you whether "it works on my machine" is likely to transfer. Sit down at an unfamiliar distribution for the first time and run through that same short list deliberately: `cat /etc/os-release` tells you exactly what you're on and what family it belongs to, without guessing from the wallpaper; check which package manager owns the system with `which apt || which dnf || which pacman`; and read `man systemctl` if it's present, just to confirm the service model you already know is the one you're standing on. Twenty minutes of that deliberate orientation, instead of assuming an unfamiliar distribution is a foreign country, gets you to full productivity almost every time, because you were never actually starting from zero.

Rahim used to ask every new student the same two questions, and answering them properly is a genuinely good way to stop treating your computer as a sealed box. First: what actually happens between pressing the power button and seeing a login prompt? The short, accurate version is a chain, not a single event. Firmware, the BIOS on an older machine or UEFI on a modern one, runs first and does the minimum work of finding a bootable device. It reads that device's partition table, either the older Master Boot Record (MBR) scheme or the newer, more capable GUID Partition Table (GPT), to find where the bootloader lives. The bootloader, GRUB on the overwhelming majority of Linux systems, loads next, and its job is exactly one thing: load the Linux kernel into memory and hand control to it. The kernel then initializes hardware drivers, mounts the root filesystem (often via a temporary initial RAM filesystem, initramfs, if the real root filesystem needs a driver that isn't built into the kernel itself yet), and starts the very first user-space process, PID 1, which on virtually every modern distribution is `systemd`, the same init system Chapter 7 has you write real unit files for. Everything after that, network coming up, services starting, your login prompt appearing, is systemd working through its own dependency graph of what needs to start and in what order. None of this is trivia. It's the answer to "why won't my machine boot," and every step in that chain is a place a real problem can hide.

GRUB deserves a paragraph of its own, because it's the one link in that chain most likely to actually strand you, and I've landed on it myself often enough over the years that it stopped being frightening somewhere along the way. GRUB, the GRand Unified Bootloader, earns its name honestly: before it, different operating systems, and even different Linux distributions, each needed their own boot code, and GRUB replaced that mess with one flexible, scriptable bootloader that can find and load almost any kernel on almost any partition. The menu you normally see for half a second on startup runs off a generated file, `/boot/grub/grub.cfg`, and it isn't something you're meant to hand-edit directly; it gets rebuilt from `/etc/default/grub` and the scripts under `/etc/grub.d/` every time you run `update-grub` (Debian and Ubuntu) or `grub2-mkconfig -o /boot/grub2/grub.cfg` (Red Hat and Fedora), and that generated file is what GRUB actually reads to build the menu you click through without thinking about it.

Here's the moment that actually matters, the one I used to dread before I understood what was happening underneath it: you reboot, and instead of a menu, you land on a bare `grub>` prompt, or a more alarming `grub rescue>` one, black screen, no operating system name anywhere in sight. A kernel update that didn't finish cleanly, a corrupted `grub.cfg`, a dual-boot Windows installation that quietly overwrote the boot sector, a drive that got renamed after a hardware change, any of these can put you here, and none of them mean your data is actually gone. It almost always means GRUB simply lost track of where to look, not that anything underneath it was destroyed. The fix, worked from that same prompt, is a manual version of exactly what GRUB normally does for you automatically. `ls` on its own lists every device GRUB can currently see, in its own naming scheme, something like `(hd0,gpt2)`, not `/dev/sda2`. `ls (hd0,gpt2)/` looks inside that partition the same way `ls` would from a normal shell, and what you're hunting for is a `boot` directory holding a `vmlinuz-*` file, the kernel image itself, and an `initrd.img-*` file, the initial RAM filesystem this chapter's boot walkthrough already named, checking each candidate partition in turn until you find them. Once you have, `set root=(hd0,gpt2)` tells GRUB which partition to treat as the boot partition, `linux (hd0,gpt2)/boot/vmlinuz-X.X.X root=/dev/sda2 ro` loads that kernel and separately tells it which partition is the real root filesystem to mount once it's actually running, `initrd (hd0,gpt2)/boot/initrd.img-X.X.X` loads the matching initramfs, and `boot` hands control over and starts your system, the exact same handoff the normal menu performs, just typed by hand instead of clicked. That gets you back into a working system for this one boot. The permanent fix comes right after you're logged back in: run `update-grub` or `grub2-mkconfig` again, so GRUB's real configuration regenerates correctly and you don't have to repeat any of this by hand next time. If GRUB is missing entirely rather than just misconfigured, a common result of a dual-boot Windows install claiming the boot sector for itself, the recovery path is different: boot from a live USB, mount your real system's root partition, `chroot` into it, and run `grub-install /dev/sda` followed by `update-grub` from inside that chroot, reinstalling GRUB onto the actual disk rather than just rebuilding its configuration.

> **PIT STOP:** read `cat /boot/grub/grub.cfg` (or `/boot/grub2/grub.cfg`) on a real Linux machine right now, don't edit it, just read it, and find the actual `linux` and `initrd` lines for your current kernel inside it. That's the exact pair of lines you'd be typing by hand at a `grub>` prompt if this chapter's recovery scenario ever actually happens to you.

Rahim's second favorite question was about a USB device specifically, because the answer generalizes to how Linux treats any new piece of hardware. Plug in a USB mouse, and the kernel's USB subsystem detects the new device at the electrical level first, reads its descriptor (what kind of device it claims to be), and loads the appropriate driver, generally already built into the kernel for something as common as a mouse. `udev`, a userspace system that reacts to exactly these kernel-level hardware events, then creates a device node for it, typically somewhere under `/dev`, and applies any naming or permission rules that apply to that class of device. Your desktop environment picks up the new input device from there. Run `lsusb` right now to see every USB device currently attached and recognized this way, and `dmesg | tail` immediately after plugging in a new device to watch the kernel narrate, in real time, exactly this detection-and-driver process. If you want to go deeper than this book has room for, the actual source code implementing all of this is public, at kernel.org, and reading even a small, well-documented driver there is a genuinely different kind of understanding than reading a description of one.

Detection getting the device recognized is only half the story, and the other half, actually mounting and unmounting it cleanly, is where most people's real frustration lives. `mount` attaches a filesystem to a point in your directory tree, and `umount` detaches it, and the single most common failure you'll hit is `umount` refusing with "target is busy," because some process, a shell sitting in a directory on that drive, a file still open somewhere, is still using it. `lsof +f -- /media/you/drivename` shows you exactly what's still holding it open, so you can close the actual thing rather than guess, and `umount -l` (a "lazy" unmount) detaches the filesystem from the tree immediately while letting whatever's still using it finish on its own, a genuinely useful escape hatch when you need the mount point free right now and can't chase down every open handle first. An encrypted external drive adds a real second layer worth understanding rather than fighting blind: a BitLocker-encrypted drive, the kind Windows creates by default on many external disks now, isn't a filesystem Linux can mount directly at all. It has to be decrypted first, with `dislocker` or `cryptsetup` unlocking the encrypted container and exposing a virtual block device underneath it, and only then does the NTFS filesystem that was actually inside get mounted, typically via `ntfs-3g`, on top of that. I keep a small pair of scripts for exactly this drive on my own machine, one to run that unlock-then-mount chain, one to tear it back down cleanly, because doing it by hand every time invites exactly the failure mode that actually happens in practice: running the mount as `sudo` once and as your normal user another time leaves two different, half-torn-down mount points and an orphaned decryption mapper device behind, and the fix isn't a mystery once you know what to look for, `mount | grep dislocker` to see what's still attached, `cryptsetup close <mapper-name>` to cleanly release the decrypted mapping, then trying the mount again from a known-clean state instead of layering a third attempt on top of two half-finished ones.

One more concept from Rahim's own specialty is worth naming plainly, even at the depth this book can actually give it: the system call, or syscall, the formal boundary between an ordinary program and the kernel underneath it. Every time a program opens a file, reads from the network, or asks for more memory, it isn't doing that work itself, it's asking the kernel to do it on its behalf through a syscall, because the kernel is the only thing actually allowed to touch hardware directly, everything else runs in a more restricted mode precisely so one misbehaving program can't take the whole system down with it. `strace -c ls` runs a command while counting exactly which syscalls it made and how many times, and running it once against a command as simple as `ls` is a genuinely useful way to see this boundary directly instead of taking it on faith: a command that looks like it "just lists files" is actually making a real, countable number of kernel requests to do it. This is also, not coincidentally, the actual mechanism underneath containers: Docker's isolation from Chapter 6 is built out of kernel features, namespaces (giving a process its own isolated view of processes, network interfaces, and mounts) and cgroups (limiting how much CPU and memory a process can actually use), not a separate virtual machine at all. Kernel programming itself, writing the drivers and synchronization primitives that make all of this reliable under real concurrent load, is the specific territory Rahim spent twenty years working in professionally, and it's considerably beyond what this book can teach directly. If it's ever genuinely relevant to your own work, Appendix D points toward where to actually start.

That same "everything talks to the kernel through files" idea goes further than syscalls once you actually chase it down yourself, and it's worth doing exactly that rather than taking it on faith. A command like `lspci`, which lists every PCI device attached to your machine, your graphics card, your network adapter, isn't magic. It's an ordinary executable file sitting somewhere on disk, and `type lspci` or `which lspci` shows you exactly where; `file $(which lspci)` confirms it's a real compiled binary, the same kind of thing as any other program you'd run. What that binary actually does, once you strip away the formatting, is read information the kernel has already published as plain files under `/proc` and `/sys`, two virtual filesystems that hold no real files on disk at all, they're the kernel's own internal state, rendered live as a directory tree you can `cat` your way through exactly like anything else. `ls /sys/bus/pci/devices/` shows you the same PCI devices `lspci` reports on, in raw form; `cat /proc/cpuinfo` shows your processor's actual specifications, live, no special tool required; `cat /proc/meminfo` does the same for memory. This is "everything is a file" taken all the way down: not just your documents and scripts, but hardware, running processes, and the commands that inspect them, all expressed the same way, all readable the same way, with `cat`, `ls`, and a text editor doing work a lot of other systems would make you open a dedicated GUI tool for. Once you've actually looked inside `/proc` and `/sys` yourself, `lsblk`, `lspci`, `free`, and half the other commands in this chapter stop feeling like separate tools you individually memorized and start feeling like different windows onto the exact same underlying files.

> **PIT STOP:** run `type lsblk`, then `cat /proc/cpuinfo | head -20`, then `ls /sys/class/net/` to see your own network interfaces represented as plain directories on disk. Write one sentence connecting what you just saw back to this chapter's syscall explanation above.

A handful of commands let you actually observe your own system's state rather than treat "what's running" as a mystery. None of them change anything on your system; all of them are how you answer "what is my system actually doing right now" with evidence instead of a guess.

**TABLE 2.3: System Inspection Commands**

| Command | Output |
|---|---|
| `ps aux` | Every running process |
| `top` / `htop` | The same process information, continuously updated, sorted by resource usage, so you can see what's actually consuming CPU or memory right now |
| `lsblk` | Every block storage device and its partitions in a clean tree, exactly what you'll use in this chapter's DRILL before partitioning anything |
| `df -h` | Disk space used and available per mounted filesystem, in human-readable units |
| `du -sh <directory>` | How much space a specific directory actually takes up, which is what you reach for when a disk is mysteriously full and you need to find out why |
| `free -h` | Memory and swap usage |
| `ip addr` | Every network interface on the machine and its actual IP address, the modern replacement for the older `ifconfig`, still worth recognizing on sight in older documentation |
| `lspci` | Every PCI device physically attached to the machine, graphics card, network adapter, storage controller, straight from the kernel's own device list |

Observing what's running is only half of it. Sooner or later something needs to actually stop, a process that's frozen, one that's eating memory it has no business eating, and that's the one command in this section that isn't read-only on purpose. `kill <PID>` sends a signal asking a process, by its process ID from `ps aux`, to shut down cleanly, giving it a chance to close files and save state first; `kill -9 <PID>` sends the considerably blunter signal that can't be caught or ignored, the one you reach for only once a plain `kill` has already failed to do anything. `pkill <name>` does the same thing by process name instead of a numeric ID, useful when you know what's misbehaving but don't want to look its PID up by hand first. Reach for `ps aux` or `top` to find the actual PID before you kill anything, the same evidence-before-action discipline this book keeps returning to, rather than guessing at a number.

Most of what a Linux machine is actually doing at any given moment isn't a process you started by typing a command. It's a daemon, a program started automatically at boot or on demand, running quietly in the background with no terminal attached to it: a web server waiting for requests, a database accepting connections, the SSH server waiting for someone to log in remotely. `systemd`, the same PID 1 named earlier in this chapter's boot walkthrough, is what starts, stops, restarts, and tracks nearly every daemon on a modern Linux system, and `systemctl` is how you talk to it directly. `systemctl status nginx` tells you, plainly, whether a given service is running right now, when it last started, and its most recent handful of log lines, all in one screen. `systemctl start`, `stop`, and `restart` do exactly what they say, and `systemctl enable` marks a service to start automatically on every future boot, separate from starting it right now, a distinction that trips people up constantly: a service can be running today and gone after the next reboot if you only ever started it and never enabled it. Chapter 7 has you write a real unit file, the configuration that tells `systemd` how to run a service you built yourself, and it will feel considerably less mysterious having seen `systemctl` used here first.

A service that's misbehaving needs to tell you why, and that's what a log is for. `journalctl` is `systemd`'s own logging system, and it's usually the fastest way to actually see what a service just did: `journalctl -u nginx` shows every log entry for that one service specifically, and `journalctl -u nginx -f` follows it live, printing new entries the instant they happen, the same way `tail -f` follows a growing text file. On distributions or setups that still route logs the older way, or for anything not managed by `systemd` directly, `/var/log/syslog` (Debian-family) or `/var/log/messages` (Red Hat-family) holds a running, plain-text record of general system activity, and `/var/log/auth.log` specifically holds every login attempt, successful or not, which is exactly where you'd look first if you suspected someone was trying to brute-force their way into a server, a concern Chapter 5 takes considerably further. Knowing which log to check, the service's own journal for "why did this one thing just fail," the general system log for "something happened and I don't yet know what," and the auth log for "who's trying to get in," turns "check the logs" from vague advice into an actual, executable first step.

Here is the shift this chapter is actually asking you to make. The shell is not a black box you type mysterious incantations into and hope. It is a programmable environment, one where every command is a small program, every file is inspectable, and every permission is explicit and checkable. Once that model replaces "scary black screen I'm afraid to touch," the rest of this book, and a considerable amount of your future work with AI coding agents, gets substantially easier, because you'll be reading what the shell is telling you instead of pattern-matching against a half-remembered tutorial.

---

## DRILL

**Objective:** Navigate a real filesystem, read and change permissions using octal notation, and install a package using your distribution's package manager, all without AI assistance.

**Manual Drive:** Using only `pwd`, `cd`, `ls -la`, and `man`, explore your home directory and `/etc` until you can name what three files in `/etc` actually configure. Then create a small shell script (even a single line, like `echo hello`), make it non-executable on purpose, try to run it and read the error, then use `chmod` with the correct octal number to make it executable, and run it successfully. Finally, install one small, unfamiliar command-line tool using your distribution's package manager (`apt install` or `dnf install`), and read its `man` page once it's installed.

**Verification:** You should be able to state the octal permission number you used and explain, digit by digit, what it grants. You should also be able to explain, without looking it up again, what package manager your distribution uses and what command removes a package cleanly.

**Auto Cruise:** Ask an AI agent to write and correctly permission a shell script that does something slightly more useful, backing up a single file to a timestamped copy, for instance. Compare the permissions it chose against what you'd have chosen yourself, and ask it to justify the choice if it differs from yours.

**Stretch:** Find a file on your system owned by `root` that your regular user can read but not write, and explain, in one sentence, why that specific permission split is the correct one for that file.

**Second drill, boot and hardware:** This was Rahim's territory. You will run `lsblk` and identify every partition on your system and what's mounted where. Then, using a spare or disposable USB drive (confirm the device name with `lsblk` before touching anything, this step is not optional, the wrong device name here means data loss on the wrong disk), partition it from scratch using `fdisk` or `parted`: create two partitions, format one as NTFS (`mkfs.ntfs`) and the other as FAT32 (`mkfs.vfat -F 32`), mount both, and write a test file to each. Explain in two sentences why NTFS and FAT32 actually differ in practice (journaling, maximum file size, cross-OS compatibility) rather than just naming them as two formatting options. Finally, unplug the drive, plug it back in, and use `dmesg | tail` to watch the kernel detect it and confirm both partitions mount automatically or are mountable, connecting this directly back to the boot-and-device-detection explanation earlier in this chapter. Then unmount one of the two partitions on purpose while a terminal is still sitting inside it, watch `umount` refuse with "target is busy," and use `lsof` to find and close the actual thing holding it open before trying again, rather than reaching straight for `umount -l` as a first move. Remember, you can use any AI tool to help you understand the logs. At this point you should try to look to the log and understand what it says. When you do this enough, you will be able to debug problems in your sleep.

---

## NOTES

1. Debian project history, debian.org/doc/manuals/project-history, founded by Ian Murdock, 1993 (accessed 2026-08-07 15:20).
2. Red Hat corporate history, redhat.com/en/about/company-history: Marc Ewing released Red Hat Linux in 1994; Red Hat Software was formed the following year when Bob Young merged his ACC Corporation with Ewing's business (accessed 2026-08-07 15:20).
3. Arch Linux project history, wiki.archlinux.org, founded by Judd Vinet, first release March 2002 (accessed 2026-08-07 15:20).
4. Gentoo project history, gentoo.org/get-started/: founded by Daniel Robbins, originating in his earlier Enoch distribution and released as Gentoo Linux 1.0 in March 2002 (accessed 2026-08-07 15:20).
5. SUSE company history, suse.com/company/history, founded 1992 (accessed 2026-08-07 15:20).
6. Slackware project history, slackware.com, founded by Patrick Volkerding, first release July 1993, the oldest actively maintained Linux distribution (accessed 2026-08-07 15:20).
7. Sun Tzu. *The Art of War*, Chapter 3. Quoted in the Lionel Giles translation (1910), now in the public domain.
8. "Ali Baba and the Forty Thieves," from *One Thousand and One Nights*. The tale is not in the earliest Arabic manuscripts; it entered the collection through Antoine Galland's French *Les Mille et Une Nuits* (1704-1717), reportedly from a Syrian storyteller, and its "open sesame" formula is now inseparable from the story regardless of that later provenance.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 3: Be Water, My Friend

**Gist:**

- *There's no single all-powerful command. There's a large toolbox of small tools and one mechanism, the pipe, that chains them into something bigger, an old fable about a bundle of sticks made real in a terminal.*
- *`grep`, `sed`, `awk`, `cut`, `sort`, and `uniq`, chained together, will do the overwhelming majority of real text-processing work you'll ever need, and grep specifically turns out to matter more than its age suggests, AI agents lean on it too.*
- *Bash is the operating system's own native tongue. Knowing why that makes it fast, and when it doesn't matter, is worth understanding rather than assuming.*
- *Knowing a file's actual shape, plain text, a zipped bundle of other files, or genuine binary data down to the byte, is the same discipline as knowing your data's shape, applied one level deeper.*

> "Empty your mind, be formless, shapeless, like water. Now you put water in a cup, it becomes the cup. Now water can flow or it can crash. Be water, my friend." - Bruce Lee

There's an old fable, told in different versions across different cultures, about a father and his quarreling sons. He hands each son a single stick and asks him to break it, which every one of them does without effort. Then he binds the same sticks into a single bundle and hands it to the strongest of them. Nobody can break it. The lesson he's making, unity holds what division breaks, is usually told as advice about family or a nation, but it happens to be an exact description of what you're about to learn in this chapter, at the level of a terminal prompt. Linux and Unix were built by people who took the opposite instinct from "build one enormous tool that does everything," and stumbled instead onto the fable's actual insight: a pile of small, individually breakable tools, bound together correctly, becomes something a single sprawling tool never could.

There is no single all-powerful ring of a command that does everything. There is instead a large collection of small, unglamorous tools, each of which does one thing, and a single mechanism, the pipe, that lets you bind them together into something considerably more powerful than any one of them alone. Understanding that mechanism is this chapter's entire job, and it is one of the highest-leverage skills in this entire book, because it is also, not coincidentally, the same design principle that produces good software architecture, a claim Chapter 9 picks back up directly, and the same principle Bruce Lee was pointing at with water: not brute force, but the right shape flowing through the right channel.

Every process on a Linux system has, by default, three data streams attached to it. Standard input is where it reads data from, standard output is where it writes its normal results, and standard error is a separate channel specifically for error messages, kept distinct from standard output on purpose, so that error text doesn't get silently mixed into data you're trying to process. This separation matters more than it sounds like it should. A script that redirects standard output to a log file but leaves standard error alone will still surface real problems to your terminal instead of burying them in a file nobody reads until it's too late.

Redirection lets you point these streams somewhere other than the terminal. A single `>` sends standard output to a file, overwriting whatever was there. A double `>>` appends instead of overwriting. `2>` redirects standard error specifically, and `2>&1` redirects standard error to wherever standard output is currently going, a piece of syntax that looks cryptic the first time and becomes completely unremarkable the tenth.

The pipe, written as `|`, is the mechanism that makes water out of a terminal. It takes the standard output of one command and feeds it directly into the standard input of the next, with no temporary file, no manual copying, nothing in between. `command_one | command_two` means "run the first command, and hand everything it produces straight to the second command as its input, exactly like water taking the shape of whatever pipe it's poured into." Chain several together, and you've built a small, disposable pipeline, assembled on the spot, out of tools that were never designed with each other in mind, but that all agree on the same simple contract: read text in, write text out.

A handful of commands do the overwhelming majority of real text-processing work on a Linux system, and it's worth being fluent in each rather than looking them up fresh every time.

`grep` searches text for a pattern and prints the matching lines. `grep "ERROR" app.log` finds every line containing the word "ERROR." Add `-i` to ignore case, `-v` to invert the match and show lines that don't contain the pattern, `-c` to just count matches instead of printing them, and `-r` to search recursively through every file in a directory tree. It's easy to file `grep` away as a beginner's tool, something you graduate out of once you're comfortable with a real search engine or a database query. That instinct is wrong, and it's worth being direct about why. Sen, Kasturi, Lumer, Gulati, and Subbiah (2026), researchers at PwC, tested AI coding agents across multiple harnesses, wiring the exact same agents up with two different retrieval methods: literal `grep`-style pattern matching, and the vector-embedding semantic search most people assume is strictly more advanced. Across their comparisons, plain literal `grep` matching generally yielded higher accuracy than vector retrieval. A separate experiment then took vector retrieval on its own and progressively mixed in unrelated conversation history around the passages that actually mattered, and accuracy fell as the distracting material grew, which is the failure mode a literal string match doesn't have, because an exact match doesn't drift the way a nearest-neighbor embedding search can. Their own headline finding is worth carrying too, since it cuts against reading this as a simple grep-beats-vectors result: the biggest factor in the scores was neither retrieval method but the harness around it, which tools the agent had and how results were handed back to it, even with identical underlying data. That's not an argument against embeddings, which do real work elsewhere in this book, Chapter 13 covers exactly what they're for, it's an argument against assuming "old and simple" means "obsolete." The tool you're learning in this chapter is one of the same tools the AI agent helping you write code is quietly leaning on underneath its own reasoning.

Knowing `grep`'s patterns means knowing at least a little regular expression syntax, and it's worth learning properly rather than copy-pasting patterns you don't understand, because the same syntax reappears in `sed`, in `awk`, in nearly every programming language's own string-matching library, and in the "find" box of tools you wouldn't expect. A regular expression, regex for short, is a small pattern language for describing shapes of text rather than exact text. A literal character matches itself. A dot `.` matches any single character. An asterisk `*` means "zero or more of whatever came immediately before it," so `ab*c` matches `ac`, `abc`, `abbbc`, and anything in between. A plus `+` (in extended regex, which `grep -E` or `egrep` gives you) means "one or more," and a question mark `?` means "zero or one," making the preceding character optional. Square brackets define a character class, `[0-9]` matches any single digit, `[a-zA-Z]` matches any single letter regardless of case. A caret `^` anchors a match to the start of a line, and a dollar sign `$` anchors it to the end, so `^ERROR` only matches a line that begins with "ERROR" rather than one that merely contains it somewhere in the middle. Parentheses group part of a pattern and, critically, capture it, so `sed -E 's/([0-9]{4})-([0-9]{2})-([0-9]{2})/\2\/\3\/\1/'` finds a date in `YYYY-MM-DD` form and rewrites it as `MM/DD/YYYY`, referring back to each captured group with `\1`, `\2`, `\3` in the replacement. That one line is worth typing out and running against a real file rather than taking on faith; regex syntax is one of the few things in this book that clicks noticeably faster by hand than by reading about it.

`sed` is a stream editor, most commonly used to find and replace text using exactly this regex vocabulary. `sed 's/old/new/g'` replaces every occurrence of "old" with "new" in the text flowing through it, where the trailing `g` means "every match on the line," not just the first. The syntax looks dense at first and becomes genuinely fast to write once it's familiar, which is most of what this chapter is asking you to build toward.

`awk` is a small pattern-scanning and text-processing language in its own right, and it deserves more respect than "the tool that prints a column." Every `awk` program is fundamentally a series of `pattern { action }` pairs: for each line of input, `awk` checks the pattern, and if it matches (or if there's no pattern at all, meaning "always"), it runs the action. `awk '{print $1}'` has an empty pattern and one action, print the first whitespace-separated field, where `$2`, `$3`, and so on address later fields the same way, and `$0` refers to the entire line. `awk` also gives you built-in variables worth knowing by name: `NF` holds the number of fields on the current line, `NR` holds the current line number across the whole input, and `FS` lets you change the field separator from whitespace to something else entirely, `awk -F, '{print $2}'` treats a comma as the delimiter instead, which is most of what you need to pull one column out of a CSV file without reaching for a heavier tool. A `BEGIN { }` block runs once before any input is read, useful for setting up variables or printing a header, and an `END { }` block runs once after all input is processed, useful for printing a total. `awk '{sum += $3} END {print sum}'` reads every line, adds the third field to a running total, and prints that total once at the end, a genuinely useful one-liner for summing a column of numbers without opening a spreadsheet.

`cut` does a simpler version of the same job, extracting specific character positions or delimiter-separated fields without `awk`'s broader language underneath it. `sort` orders lines, alphabetically by default, numerically with `-n`, in reverse with `-r`. `uniq` removes adjacent duplicate lines, almost always used immediately after `sort`, since `uniq` only catches duplicates that are next to each other.

There's a line, widely attributed to Bruce Lee, that's worth holding up against this chapter's own argument rather than just quoting: "I fear not the man who has practiced 10,000 kicks once, but I fear the man who has practiced one kick 10,000 times." It's a genuine warning against shallow breadth, against knowing a little about everything and nothing deeply, and for most of the history of software, it was very good advice. Specialize. Go deep on one language, one stack, one narrow skill, and let that depth be your edge. What's worth noticing now is how much an AI agent sitting next to you changes that calculus, at least for a class of skills like this chapter's. You don't need ten thousand repetitions of `awk`'s field syntax under your fingers the way a systems programmer in 1985 genuinely did, because an agent can produce a correct `awk` one-liner for you in seconds. What you need instead is closer to the other half of Lee's own line, read differently: a working, breadth-first familiarity with a thousand small kicks, `grep`, `sed`, `awk`, `cut`, `sort`, `uniq`, a pipe, a redirect, practiced once each, well enough that you recognize the shape of the right tool for a job the instant you see it, and well enough to check an agent's specific answer against your own understanding rather than trusting it blind. Depth still matters, and this book is not arguing otherwise anywhere in it. But the ten thousand reps of any one of these tools are no longer where your time is best spent; the breadth across all of them, chained together, is.

None of these tools individually look impressive. Bundled together, they are.

Suppose you have a web server access log, one line per request, and you want to know which client IP addresses are hitting your server the hardest today. Here is the pipeline, built up one piece at a time, the way you'd actually build it live rather than write it perfectly on the first attempt.

Start by looking at the raw shape of the data:

```
tail -n 20 access.log
```

Each line has the client IP as its first field. Pull just that field out across the whole file:

```
awk '{print $1}' access.log
```

Now you have a long list of IP addresses, one per request, in the order they arrived. Sorting groups identical values together, which is a prerequisite for the next step:

```
awk '{print $1}' access.log | sort
```

`uniq -c` counts how many times each adjacent duplicate line appears, turning your sorted list of repeated IPs into a list of counts:

```
awk '{print $1}' access.log | sort | uniq -c
```

And finally, sort that list of counts numerically, in reverse, so the busiest clients are at the top:

```
awk '{print $1}' access.log | sort | uniq -c | sort -rn | head -10
```

Read that whole pipeline once more, left to right. Extract the IP column, sort it so duplicates sit next to each other, count the duplicates, sort the counts descending, and keep only the top ten. Four small tools, none of which were built with the others specifically in mind, bound together in about thirty seconds into something that would take considerably longer to write as a standalone script in most languages, and that you could just as easily adapt to count status codes, request paths, or user agents instead, by changing one `awk` field number.

> "Whoa, we're halfway there." - Jon Bon Jovi, Richie Sambora, and Desmond Child, "Livin' on a Prayer" (1986)

Worth stopping to ask directly why any of this is faster to reach for than opening a Python script and importing a library to do the same job, since both genuinely can produce the same answer. Bash and its built-in tools are not a wrapper around the operating system. They are close to the operating system's own native tongue, thin, direct interfaces to the same kernel primitives, spawning a process, reading a file descriptor, connecting one process's output to another's input, that everything else on the machine is ultimately built from too. A Python script pays a real, fixed cost before it does anything at all: starting the interpreter, importing whatever modules the script depends on, building up Python's own object representations of the data it's about to touch, all before your actual logic runs. A shell pipeline mostly skips that entire tier. `grep`, `sed`, `awk`, `sort`, and friends are compiled programs that talk to the kernel directly, and the pipe connecting them is itself a kernel-level construct, not something layered on top of one. That's exactly why a short, disposable, one-off pipeline like the one you just built tends to start up and finish before a comparable Python script has even finished importing what it needs, and why so much of the infrastructure tooling underneath modern DevOps, health checks, log rotation, service startup scripts, deployment glue, is still written in shell rather than a general-purpose language, decades after those languages became fast and convenient. None of this is an argument that Bash always wins. Once a task needs real data structures, non-trivial branching logic, or genuine numerical computation, Python's own startup cost stops mattering and its expressiveness starts paying for itself, which is exactly why the companion notebook for this chapter works the same cleaning problem in both. The actual skill isn't picking a side. It's recognizing, task by task, which one is paying for speed it doesn't need and which one is buying speed that actually matters.

### Know Your Data's Shape

Every pipeline in this chapter has assumed plain, line-oriented text, and most real logs and exports genuinely are that. But the file format a piece of data actually arrives in changes which tools make sense, and it's worth knowing the common ones by name rather than treating "a data file" as one interchangeable thing:

**TABLE 3.1: Data File Formats**

| Format | Use case |
|---|---|
| CSV | Simple tabular data, universal compatibility with spreadsheets and shell tools. Avoid it when fields themselves contain commas or newlines, or the schema needs to be self-describing |
| JSON | Nested, hierarchical data; the default for APIs. Avoid it when the data is large and mostly flat, where the nesting adds overhead with no real benefit |
| YAML | Human-edited configuration, where comments and readability matter. Avoid it for machine-to-machine data exchange at any real volume; YAML's flexibility makes it slower to parse and easier to misconfigure |
| XML | Documents with mixed content and strict, validated schemas (legacy enterprise systems, some APIs). Avoid it when a simpler format would do the same job with less ceremony |
| Parquet | Large-scale analytics, columnar storage that reads only the columns a query actually needs. Avoid it for small files, or workloads that need to read whole rows at once |
| Avro | Streaming data pipelines where the schema itself needs to travel with the data and evolve over time. Avoid it if a human ever needs to read the file directly; it's a binary format |

New, narrower-purpose formats keep arriving, and it's worth knowing at least one recent example so the table above doesn't read as a closed, historical list. TOON (Token-Oriented Object Notation) is a real, actively maintained format built specifically for the era this book is written in: the same data JSON already represents, re-encoded with YAML-style indentation and CSV-style tabular rows for uniform arrays, purpose-built to cost an AI model fewer tokens to read than the equivalent JSON does. Its own published benchmark reports 42.6 percent fewer tokens at comparable retrieval accuracy across a mixed set of datasets, with individual results ranging from roughly a third to two thirds fewer depending on how tabular the data actually is. Read the caveat the project states itself, though, because it is the more useful half of the lesson: on deeply nested or non-uniform data, plain compact JSON often wins outright. The gain comes from repeated structure, rows in a table, a list of similar records, and it evaporates when the structure stops repeating. That is a self-reported benchmark rather than an independent one, which is exactly how you should read any format's numbers about itself, and it's a legitimate working idea rather than a gimmick. It's also a useful lesson in itself: the format landscape is never going to stop producing new, cleverly-named entries solving one narrow problem well, and memorizing every acronym as it appears is a losing game. Understanding the underlying questions any format answers, is this self-describing or does a reader need the schema separately, is this row-oriented or column-oriented, is this meant for a human to read directly or only a machine, is what lets you evaluate the next one in thirty seconds instead of needing another table entry for it.

Zoom out one level further, past which structured format a file uses, and there's an even more basic split worth having in your head: is this file text or not. HTML, Markdown, XML, CSV, JSON, YAML, and every plain source code file, Python, JavaScript, a shell script, are all, underneath whatever syntax they layer on top, plain text: open any of them in the dumbest text editor available and every byte in the file is a human-readable character. A PDF is not that. It's a page-description format, descended from Adobe's PostScript, that mixes structural text with embedded binary streams, compressed image data, embedded font programs, layout instructions, meaning a PDF's own internal object structure is often technically readable if you go looking, but the actual content on the page usually is not, which is exactly why "just grep the PDF" so often fails and why Appendix E spends real time on how to actually get an AI agent to read one properly. A `.docx`, `.xlsx`, or `.pptx` file sits in a stranger, genuinely delightful middle ground once you know the trick: rename any of them to end in `.zip` instead, and your file manager or `unzip` on the command line will happily open it as an ordinary archive, revealing that the whole file is nothing more than a folder of plain XML files, `document.xml`, `styles.xml`, a `_rels` folder describing how the pieces relate, bundled together and compressed. Microsoft's own Office Open XML standard works exactly this way, and once you've seen it once, opening one of these files and editing the raw XML directly, when a document is too corrupted for Word or PowerPoint to open normally, for instance, stops being an exotic trick and becomes an ordinary tool in your kit.

> **PIT STOP:** take any real `.docx` file you have lying around, copy it, rename the copy's extension from `.docx` to `.zip`, and extract it. Open `word/document.xml` in a plain text editor and find one sentence of your own document's actual text sitting inside the XML tags. That's not a metaphor. That is, literally, what a Word document is.

Knowing whether a file is text or genuinely binary matters practically the moment something goes wrong with it, a corrupted download, a file whose extension has been changed or is simply lying to you, a mystery file with no extension at all. A hex editor is the tool for exactly that moment: it shows you a file's actual raw bytes, in hexadecimal, rather than trying to interpret and render them the way every other program on your system insists on doing. On Linux, `xxd myfile` or `hexdump -C myfile` gives you a serviceable hex editor for free, right in the terminal, no installation required; piping either through `| head` shows you just the first few lines, which is usually all you need. Nearly every real file format begins with a magic number, a fixed, known sequence of bytes at the very start of the file that identifies what it actually is regardless of what its filename claims: a JPEG starts with `FF D8 FF`, a PNG starts with `89 50 4E 47`, a PDF starts with the literal text `%PDF-`, a ZIP file, and therefore every `.docx`, `.xlsx`, and `.pptx` file underneath its disguise, starts with `PK`, after the format's original author, Phil Katz. Run `xxd` against a real file and check its first few bytes against its extension the next time something claims to be one thing and behaves like another; a mismatch there is the actual, mechanical answer to "why won't this file open," not a guess.

The Unix philosophy this chapter has been demonstrating, rather than just naming, comes down to a short list of preferences that have held up remarkably well across five decades: build tools that do one thing and do it well, make sure every tool's output can become another tool's input, prefer composability over trying to anticipate every use case in a single monolithic program. That is not just a philosophy for command-line tools. It is, largely unchanged, the same argument Chapter 9 makes about software architecture and Chapter 20 makes about deciding between a monolith and microservices, and it's the same fable this chapter opened with, applied at every scale from a single terminal command to an entire production system: a bundle of small, well-defined pieces, bound by simple, predictable interfaces, survives pressure that no single sprawling piece ever quite does alone.

---

## DRILL

**Objective:** Build a real, multi-stage text-processing pipeline from scratch, by hand, against an actual log file.

**Manual Drive:** Download or generate a sample web server access log (several hundred lines is plenty). Using only `grep`, `awk`, `sort`, `uniq`, and pipes, answer three questions about it without writing a single line of a general-purpose programming language: which ten client IPs made the most requests, which HTTP status code appears most often, and how many requests returned a 5xx server error specifically. Write at least one `grep -E` pattern using a character class or anchor rather than a plain literal string.

**Verification:** Cross-check at least one of your answers by hand, on a small slice of the file, counting manually to confirm your pipeline's count is actually correct and not just plausible-looking.

**Auto Cruise:** Describe the same three questions to an AI agent in plain English and ask it to write the pipelines. Compare its `awk` field numbers and flags against yours, line by line, and note anywhere it took a different, equally valid approach to the same answer.

**Stretch:** Extend the pipeline to bucket requests by hour of day (the timestamp is usually field four in a standard access log) and produce a simple text-based bar chart of request volume across the day, using nothing but the tools introduced in this chapter and `printf`.

**Second drill, real data manipulation, adapted from Rahim's own course material:** download or generate a genuinely messy CSV file, inconsistent whitespace, a few duplicate rows, a mixed date format in one column, and at least one row with a missing field. Using only the tools from this chapter, `cut`, `awk`, `sed`, `sort`, `uniq`, `grep`, produce a cleaned version: trimmed whitespace, duplicates removed, dates normalized to a single format, and rows with missing required fields written to a separate rejects file rather than silently dropped. Verify your cleaned file's row count plus your rejects file's row count equals the original file's row count exactly, since a silent drop is a wrong answer even if nobody complains about it. The companion repository's `ch03-data-manipulation` notebook works this identical problem in pandas and in pure Python, useful for comparing your shell-only approach against both once you're done, not as a shortcut to skip the shell version.

---

## NOTES

1. The bundle-of-sticks fable exists in several independent traditions (a version is attributed to Aesop as "The Bundle of Sticks" or "The Farmer and His Sons," and comparable versions appear in Scythian and other oral traditions); told here as a known fable, not a single citable primary text.
2. Bruce Lee's "Be water, my friend" is drawn from a 1971 televised interview (widely excerpted, including on Pierre Berton's Canadian talk show), and is one of his most reliably documented quotes on record.
3. Sen, S., Kasturi, A., Lumer, E., Gulati, A., and Subbiah, V. K. (2026), "Is Grep All You Need? How Agent Harnesses Reshape Agentic Search," arXiv:2605.15184.
4. Bon Jovi, Sambora, R., and Child, D., "Livin' on a Prayer," from the album *Slippery When Wet* (Mercury Records, 1986).
5. TOON (Token-Oriented Object Notation), toonformat.dev and github.com/toon-format/toon (accessed 2026-08-07 23:10). The 42.6 percent figure and the per-dataset range are from the project's own published benchmark, a mixed-structure track of 244 data-retrieval questions across nested, semi-uniform, and uniform datasets, reported alongside 72.2 percent retrieval accuracy against JSON's 71.4 percent. The caveat that compact JSON often wins on deeply nested or non-uniform data is the project's own. For an independent treatment see Matveev, I. (2026), "Token-Oriented Object Notation vs JSON: A Benchmark of Plain and Constrained Decoding Generation," arXiv:2603.03306, which finds TOON's accuracy-per-token ratio promising but often reduced by prompt overhead, and notes that constrained decoding can beat TOON outright on simple structures.
6. The "10,000 kicks" line quoted above is widely and consistently attributed to Bruce Lee, including on his own official channels, but does not have a confirmed primary source in his own writing or a filmed interview; treated here as a well-known attributed saying, flagged as disputed rather than presented as a verified quotation, which is why it appears in the body text rather than as this chapter's epigraph.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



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




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 5: You Saw Only What the Dark Lord Wished You to See

**Gist:**

- *HTTP, DNS, and ports are the minimum real mental model behind every website, API call, and remote connection you'll ever make.*
- *The OSI model's seven layers, and TCP versus UDP underneath them, are the map that turns "the network" from one vague word into seven specific, debuggable pieces.*
- *Key-based SSH, not passwords, is the correct default, and this chapter has you disable password login on a real box by hand.*
- *The same reach that makes remote access indispensable is what makes an over-permissioned key or agent dangerous, a tension Chapter 28 returns to at company scale.*

> "Perilous to us all are the devices of an art deeper than we possess ourselves." - Gandalf, J.R.R. Tolkien's The Two Towers

A Palantír, not the software company, but the one in Tolkien's world, lets you see and speak across enormous distances, and it is genuinely useful right up until the moment it's used by, or against, someone who doesn't fully understand what they're holding. Saruman uses one to coordinate (or in some cases control) at a distance and ends up compromised by something on the other end of the connection that he badly underestimated. That is a remarkably accurate description of what remote access to a machine actually is: enormously useful, and dangerous in direct proportion to how little you understand about what's actually happening on the wire.

### Talking to Distant Machines

Underneath every website, API call, and remote server connection you'll ever make is the same basic shape. Your machine, the client, sends a request to another machine, the server, over a network, and gets a response back. HTTP is the protocol most of that conversation happens in, a plain-text-ish exchange of a request (a method like GET or POST, a path, some headers) and a response (a status code, headers, a body). DNS is the phone book that turns a domain name you can remember into the numeric IP address the network actually routes traffic to. And a port is simply a number, appended to that address, that tells the receiving machine which specific service on it should handle the incoming connection, port 80 for plain HTTP, port 443 for HTTPS, port 22, which matters most for this chapter, for SSH.

HTTP, DNS, and a port number are three specific pieces of a much larger, deliberately layered picture, and it's worth seeing the whole stack once rather than only ever meeting individual pieces of it by name as they happen to come up. The OSI model splits "the network" into seven distinct layers, each one solving a genuinely different problem and handing its result up (or down) to the layer next to it, and knowing which layer a given tool or term actually lives at is what turns "the network is broken" from one vague sentence into a specific, checkable question.

**TABLE 5.1: The OSI Model**

| Layer | Function |
|---|---|
| 7. Application | What your actual program is saying (HTTP, DNS, SSH) |
| 6. Presentation | Formats, encrypts, or compresses the data so both ends agree on its shape (TLS, character encoding) |
| 5. Session | Opens, manages, and closes a conversation between two machines (session handling inside TLS and SSH) |
| 4. Transport | Gets data from one process to another, reliably or not; port numbers live here (TCP, UDP) |
| 3. Network | Routes a packet from one network to another; addressing (IP v4 and v6) |
| 2. Data Link | Moves a single frame across one physical link; hardware addressing (Ethernet, Wi-Fi 802.11, MAC address) |
| 1. Physical | The actual electrical, optical, or radio signal on the wire or in the air (Cat6 cable, fiber, radio) |

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-05/osi-model-stack.drawio.png)

**Figure 5-1: The OSI Model**

Layer 4, Transport, deserves a second look on its own, because the choice buried inside it, TCP or UDP, is one an AI agent will make silently and it genuinely changes how an application behaves under real network conditions. TCP is connection-oriented: it opens a handshake before sending anything, guarantees every piece of data arrives, arrives in order, and gets retransmitted automatically if it doesn't, at the cost of real overhead and latency, exactly the tradeoff that's correct for HTTP, SSH, and anything else where losing or reordering data silently would be worse than being a little slower. UDP is connectionless: no handshake, no delivery guarantee, no ordering guarantee, and dramatically less overhead as a direct result, which is exactly right for DNS lookups, video and voice calls, and online games, anywhere a dropped packet is better handled by the application itself (skip the frame, ask again) than by the network layer stalling everything to retransmit it. Neither protocol is simply better; they're the same speed-versus-reliability tradeoff this book keeps returning to, just implemented in the transport layer instead of a database or a caching strategy.

A short table of the ports you'll actually run into repeatedly is worth keeping close, the same way this chapter already named 80, 443, and 22 individually:

**TABLE 5.2: Common Ports and Protocols**

| Port / protocol | Purpose |
|---|---|
| 20/21, FTP | File transfer (largely legacy; SFTP over SSH is the modern default) |
| 22, SSH | Encrypted remote shell access, this chapter's own subject |
| 25, SMTP | Sending email between mail servers |
| 53, DNS | Domain name resolution |
| 80, HTTP | Unencrypted web traffic |
| 443, HTTPS | Encrypted web traffic (HTTP over TLS) |
| 3306, MySQL | Default MySQL/MariaDB database port |
| 5432, PostgreSQL | Default Postgres database port |
| 6379, Redis | Default Redis port |
| 27017, MongoDB | Default MongoDB port |

None of these need to be memorized so much as recognized on sight, the same driver-level fluency this book has argued for since Chapter 1: seeing `:5432` in a connection string and knowing, instantly, "that's talking to a Postgres database" without having to look it up is exactly the kind of small, compounding competence that makes a system stop feeling like a black box.

The "numeric IP address" DNS resolves to comes in one of two genuinely different shapes, and it's worth knowing both rather than treating "IP address" as a single, uniform concept. IPv4 addresses are the familiar four dotted numbers (`192.168.1.1`), drawn from a space of roughly 4.3 billion possible addresses that has been effectively exhausted for new public allocations for years now, which is a large part of why so much infrastructure sits behind NAT (network address translation) rather than every device having its own public address. IPv6 addresses are eight groups of hexadecimal digits separated by colons (`2001:0db8::1`), a space large enough that exhaustion isn't a realistic concern, and most current infrastructure runs both simultaneously, dual-stack, rather than having fully replaced one with the other. When a connection genuinely isn't working, the diagnostic sequence worth having memorized, rather than guessed at command by command, is to work outward from your own machine: `ping` confirms basic reachability, `traceroute` shows every network hop in between and where one might actually be failing, `ss -tulnp` shows exactly what's listening on which port on your own machine, and `dig` confirms whether DNS itself resolved correctly in the first place, a genuinely common root cause that gets misdiagnosed as "the server must be down" far more often than it should.

> **PIT STOP:** run `dig` against a domain you use every day and read the answer section out loud to yourself: which record type came back, what address it points at, and what the TTL is. Then run it again against `1.1.1.1` explicitly and check whether you get the same answer. If the two disagree, you have just watched caching happen.

SSH, the secure shell, is how you get an actual terminal session on a machine that isn't the one in front of you, encrypted end to end so that whoever might be watching the network in between sees nothing usable. Do this properly from the start, because the sloppy version of SSH is a genuinely common way real systems get compromised. Password authentication over SSH is the sloppy version: it works, and it is also guessable, phishable, and brute-forceable at scale by bots that never sleep. Key-based authentication is the correct version. You generate a key pair, a private key that never leaves your machine and a public key that gets placed on the server, and the server can verify you're really you by checking that you hold the matching private key, without a password ever crossing the network at all. Generate one with `ssh-keygen`, copy the public half to a server with `ssh-copy-id user@host`, and then disable password authentication on the server entirely once you've confirmed key-based login actually works, because a password option that still exists is a password option that will eventually get used, or attacked.

The practical version of this chapter is standing up a remote box you actually control and connecting to it the right way: provision a small virtual machine from any provider, generate a key pair if you haven't already, get your public key onto the server, confirm you can log in with the key and not a password, and then disable password authentication in `/etc/ssh/sshd_config` and restart the SSH service. Do this once, by hand, and the version of this same task an AI agent does for you in a later chapter stops being a black box, because you already know exactly what "configure SSH access" is supposed to mean underneath the sentence.

> "They see only their own shadows, or the shadows of one another, which the fire throws on the opposite wall of the cave." - Plato, The Republic, Book VII, the Allegory of the Cave

A VPN extends the same trust problem to an entire network rather than a single machine, and it's worth being precise about what problem each option actually solves.

**TABLE 5.3: VPN and Mesh Networking Tools**

| Tool | Fit |
|---|---|
| OpenVPN | The standard, traditional open-source VPN: routes your traffic through an encrypted tunnel to a central server. Good for accessing a private network as though you were physically on it, though the central server is a single point of both trust and potential bottleneck |
| WireGuard | A newer, deliberately minimal protocol, a fraction of OpenVPN's code, doing the same fundamental job with less overhead and a much smaller attack surface. The right default for anyone standing up a VPN from scratch today |
| Tailscale | Builds on WireGuard to create a mesh, direct encrypted connections between your own devices and servers, coordinated by Tailscale but not funneled through it. Good for a small team or solo developer who wants their own devices to talk to each other securely, laptop, VPS, home machine, without hand-configuring a traditional VPN server |

For most of what this book's reader will actually need, "let my own devices talk to each other securely without exposing anything to the open internet," Tailscale is the fastest path from zero to working. Practical use for a small team - install Tailscale on your VPS and on your laptop, and the two show up in the same private network automatically, at which point you can SSH into your server using its Tailscale address rather than its public IP, closing off SSH from the open internet entirely while keeping it fully reachable to devices you've explicitly authorized.

Getting from a working server to something the public can actually visit involves a few more concrete steps worth naming plainly rather than treating as magic. Hosting means renting the actual server (or serverless capacity) your application runs on, which is exactly what the VPS you have been SSH-ing into for the last few pages already is. A domain name is purchased from a registrar (Namecheap, Cloudflare Registrar, and Porkbun are all standard choices), a yearly rental on a human-readable name rather than a purchase of it outright. Once purchased, you point that domain at your server by editing its DNS records at the registrar, typically an A record mapping the domain directly to your server's IP address, or a CNAME record pointing it at another domain name instead. Propagation, the delay before that change is visible everywhere on the internet, can take anywhere from minutes to about 48 hours, because DNS resolvers around the world cache old answers for a while rather than checking on every single request. Once DNS points correctly, a reverse proxy (nginx or Caddy are standard choices) running on your server accepts incoming traffic on ports 80 and 443 and forwards it to whatever internal port your actual application listens on, and this is also where a properly configured firewall (`ufw` on most distributions is the friendliest starting point) should explicitly allow only the ports you actually intend to expose, 80, 443, and your Tailscale or restricted SSH port, and deny everything else by default rather than the other way around. Basic DDoS protection at this scale usually means putting a service like Cloudflare in front of your domain, absorbing and filtering malicious traffic before it ever reaches your own small server, since a solo developer's VPS has no realistic way to absorb a serious volumetric attack on its own.

Everything in this chapter, DNS, firewalls, reverse proxies, a VPN mesh, SSH itself, is the actual substance of a discipline that has its own name once a team is running enough of it to need one: NetOps, short for network operations, the ongoing work of keeping a network's connectivity, routing, and access reliable and secure rather than treating it as something configured once at launch and never touched again. A NetOps team's job, at scale, is exactly what you just did by hand at the scale of one server: making sure the right traffic reaches the right place, the wrong traffic gets refused at the door, and a change to any of it is deliberate and auditable rather than a one-off fix nobody remembers making. Knowing the name doesn't change what you actually do differently as a solo developer, but it's worth recognizing on sight in a job posting or a team's org chart, because it tells you exactly which of this chapter's concerns that team owns.

Here is the double edged sword this chapter is named for, stated plainly rather than left implicit. The same remote access and visibility that make SSH indispensable are exactly what make a compromised key, an over-permissioned server, or an AI agent given more remote access than a task actually required so dangerous. A palantír in the wrong hands, or the right hands used carelessly, is a liability precisely because of how much it can see and reach. Chapter 28 picks this same tension back up at the scale of an entire infrastructure bill and an entire company's dependency on someone else's servers; for now, the version that matters is smaller and more immediate: never give a key, a credential, or an agent more reach than the specific task in front of it actually requires.

---

## DRILL

**Objective:** Stand up a remote Linux server and connect to it using key-based SSH authentication only, with password login disabled.

**Manual Drive:** Provision a small VPS from any provider. Generate an SSH key pair with `ssh-keygen`. Copy your public key to the server with `ssh-copy-id`, confirm you can log in without a password prompt, then edit `/etc/ssh/sshd_config` to set `PasswordAuthentication no`, restart the SSH service, and confirm password login is now genuinely refused.

**Verification:** Attempt to log in with a password (from a second terminal, before you disable anything, and again after) and confirm the behavior actually changed. Check the server's auth log to see what a successful key-based login looks like in the log entry.

**Auto Cruise:** Ask an AI agent to write the exact `sshd_config` changes and the commands to apply them safely, including a rollback step in case you get locked out. Compare its answer against what you did by hand, and specifically check whether it remembered to keep your existing session open until the new configuration was verified, a step it's easy to forget and expensive to forget on a remote box.

**Stretch:** Set up an SSH config file (`~/.ssh/config`) with a named host entry so that connecting to your server becomes a short alias instead of a full command with flags, and explain in one sentence why this becomes valuable the moment you're managing more than one remote box.

**Second drill, VPN and public exposure:** install Tailscale (or WireGuard directly, for the harder version) on both your VPS and your own laptop, confirm the two can reach each other over the resulting private network, then edit your VPS's firewall to close SSH off from the open internet entirely, allowing it only over the Tailscale interface. Verify, from a network that isn't on your Tailscale mesh, that SSH is now genuinely unreachable on the public IP. If you have a spare domain or a free subdomain available, point it at your server's public IP, install a reverse proxy, and serve a trivial static page over HTTPS, confirming DNS propagation and certificate issuance both actually completed rather than assuming they did.


---

## NOTES

1. Tolkien, J. R. R. (1954). *The Two Towers*. George Allen & Unwin. The line is Gandalf's, on the palantír of Orthanc.
2. Plato. *Republic*, Book VII, the Allegory of the Cave, 514a-520a. Quoted here in the Benjamin Jowett translation (1871), now in the public domain.
3. Internet Assigned Numbers Authority (2011). IANA allocated its final five blocks of IPv4 address space to the Regional Internet Registries on 3 February 2011; the RIRs have exhausted their own free pools at different dates since, iana.org (accessed 2026-08-07 15:20).
4. DNS propagation delay is a function of the time-to-live value set on the record itself and of resolver caching behavior, not a fixed interval. The commonly quoted 48-hour figure is a conservative outer bound rather than a specification; see Mockapetris, P. (1987), RFC 1034, "Domain Names: Concepts and Facilities," IETF, rfc-editor.org (accessed 2026-08-07 15:20).




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 6: Machines Virtualized

**Gist:**

- *VMs shrink a whole computer, kernel included. Containers shrink just an application, sharing the host's kernel, which is why they're lighter and faster. LXC sits between the two: a system container that behaves like a lightweight VM while still sharing the host's kernel.*
- *A Dockerfile is a recipe: base image, dependencies installed and cached before code, then the code, then the run command, in that order for a reason.*
- *Build one by hand before an AI agent ever writes one for you, so you can tell a well-ordered Dockerfile from a bloated, insecure one.*

> "I realized you can't destroy power. All you can do is make sure that it's in the right hands." - Hank Pym, Ant-Man (2015)

Superhero comics have landed on this same trick twice, in two different universes, which is usually a sign the underlying idea is onto something real rather than one writer's one-off gimmick. DC's Ray Palmer becomes the Atom by shrinking himself down while somehow keeping his full mass and strength intact, small enough to ride a phone line but still entirely himself. Marvel's Hank Pym does it the other way around, and his version is the one this chapter is going to keep coming back to, because his own explanation of the trick, underneath the superhero costume, is shrinking something down to a fraction of its size without changing what it fundamentally is. A person wearing the suit is still a full person, with everything a person needs, just packaged small enough to move through a keyhole. That is a surprisingly precise way to think about the two technologies this chapter is about, virtual machines and containers, both of which exist to solve the same underlying problem: how do you shrink a whole running environment down small enough to move, copy, and deploy easily, without losing what makes it actually work.

### Virtual Machines, Containers, and Why They Exist

A virtual machine shrinks an entire computer. A hypervisor, software running on a physical host, carves out a slice of that host's CPU, memory, and storage and gives it to a guest operating system that believes, as far as it can tell, that it has an entire real machine to itself, complete with its own kernel. This is why VMs are heavy, each one is running a full separate operating system, kernel included, and also why they're so thoroughly isolated from each other: a compromise or crash inside one guest VM has to fight through the hypervisor boundary to touch anything else on the host at all.

A container shrinks something smaller and lighter: not a whole computer, just an application and everything it needs to run, sharing the host machine's actual kernel rather than bringing its own. This is the entire reason containers start in a fraction of a second where a VM takes tens of seconds, and why you can run dozens of containers comfortably on hardware that might only manage a handful of full VMs. The isolation is real, a container can't see another container's processes or files by default, but it's a lighter form of isolation than a VM's, because underneath it all, everyone's still sharing one kernel. Neither technology is simply better than the other; they solve genuinely different problems, and knowing which one a given task actually needs, not just which one is trendier, is exactly the kind of judgment call this book keeps insisting matters more than reaching for whatever an AI agent suggests first.

But "container" isn't actually one single point on this spectrum, and it's worth knowing the difference before you assume Docker is the only shape a container comes in. What you'll mostly build in this chapter is an application container, one process, packaged with just what it needs, thrown away and rebuilt rather than patched in place. LXC (Linux Containers) is the older, different idea: a system container, sharing the host's kernel exactly the way Docker does, but built to hold a whole lightweight machine instead of one process, its own init system, its own set of running services, something you can `ssh` into and administer the way you'd administer a real box. It sits right in the gap between the other two: nowhere near as heavy as a full VM, since there's still no second kernel involved, but it behaves like one in every way that actually matters day to day, multiple processes, systemd running, a machine you log into rather than a single command you run. That makes it the right call in a specific, recurring situation: a home lab where you want three or four unrelated services living on what feels like three or four separate small servers, without paying a VM's boot time or memory tax for each one, or a disposable "VM-like" development box you want to feel like a real machine, not a stripped container, but still want to spin up and tear down in under a second. LXD, still maintained by Canonical, and Incus, the community fork now stewarded by the Linux Containers project, are to raw LXC roughly what Docker is to raw containers generally, the practical, usable frontend most people actually reach for (`incus launch ubuntu:24.04 mybox`, and you're sitting inside something that feels like a fresh VM, seconds later) rather than wiring up LXC's lower-level pieces by hand.

> **PIT STOP:** start any container you like, run `ps aux` inside it, then run `ps aux` on the host. Count the processes each one can see. That difference, and nothing more mysterious than that, is what a namespace actually does.

It's worth naming the actual Linux-native hypervisor technology underneath the word "virtual machine," rather than leaving it as an abstraction, since it's exactly the territory Rahim spent years teaching directly. KVM (Kernel-based Virtual Machine) turns the Linux kernel itself into a hypervisor, using virtualization extensions built into modern CPUs (Intel VT-x, AMD-V) so guest operating systems run with near-native performance rather than being fully emulated instruction by instruction. QEMU typically pairs with KVM to provide the actual virtual hardware (a virtual disk, a virtual network card) a guest OS expects to see. This is not a competing technology to Docker, it's a layer underneath a different problem: when you provision a cloud VM in Chapter 7, KVM or an equivalent hypervisor is very likely what's actually carving your slice of a physical host's CPU and memory out for you, whether or not the cloud provider's console ever shows you that fact directly. `virsh list --all` on a KVM-capable Linux host shows you every VM it's currently managing, the same kind of direct, inspectable command this book has argued for since Chapter 1 instead of trusting a dashboard's summary alone.

Docker is, for most developers, the practical entry point into containers, and it's built around three ideas worth being precise about. An image is a read-only, layered snapshot of everything an application needs, its code, its dependencies, its runtime, built once and then reused everywhere identically. A layer is a single step in building that image, and Docker caches layers so that rebuilding an image after a small code change doesn't have to redo the expensive parts, like reinstalling every dependency, that didn't actually change. A Dockerfile is the plain-text recipe that describes, line by line, how to build that image: start from a base image, copy your code in, install dependencies, specify what command should run when a container starts.

Here is that recipe worked through on an actual, trivial application, the way you'd build it the first time rather than copy a finished one. Say you have a small Python script that starts a web server. A Dockerfile for it starts with `FROM python:3.12-slim`, choosing a small, specific base image rather than a large general-purpose one you don't need. Next, `WORKDIR /app` sets the working directory inside the image. Then `COPY requirements.txt .` followed by `RUN pip install -r requirements.txt`, deliberately copying just the requirements file and installing dependencies before copying the rest of your code, so that Docker's layer cache can reuse that expensive install step on every future rebuild where only your application code, not your dependencies, actually changed. Then `COPY . .` brings in the rest of the code, and finally `CMD ["python", "app.py"]` tells Docker what to run when a container starts from this image. Build it with `docker build -t my-app .`, run it with `docker run -p 8000:8000 my-app`, and you have gone, by hand, from a script that only ran on your machine to an image that will run identically on any machine with Docker installed, which is the entire point.

> "What would happen if we could arrange the atoms one by one the way we want them?" - Richard Feynman, There's Plenty of Room at the Bottom, 1959

Do this once by hand, in full, before you ever let an AI agent write a Dockerfile for you. A generated Dockerfile that copies everything before installing dependencies, or that runs as root inside the container for no real reason, or that pulls in an unnecessarily large base image, will look like it works. It will also rebuild slower than it needs to and carry a larger attack surface than it needs to, and you will only notice either problem if you already know, from having built one yourself, what a well-ordered Dockerfile looks like.

A short, concrete list of known issues and the best practice that actually fixes each one is worth keeping close, since these are the specific mistakes that show up constantly in AI-generated Dockerfiles unless a rule file explicitly forbids them.

**TABLE 6.1: Docker Security Mistakes**

| Issue | Risk | Fix |
|---|---|---|
| Running as root inside a container | By default, a process inside a container runs as root unless told otherwise, and a container escape (rare, but real) hands an attacker root on the host if the container itself was running as root | A dedicated, unprivileged user created explicitly in the Dockerfile: `RUN useradd -m appuser` followed by `USER appuser` before the final `CMD` |
| Bloated images | A full `python:3.12` base image versus the `slim` variant used above can differ by hundreds of megabytes for no functional benefit | Multi-stage builds: compile or install in one stage with all your build tools present, then copy only the final artifacts into a clean, minimal final stage that never has to ship the build tools at all |
| Leaked secrets baked into image layers | An API key passed as a `RUN` argument or copied into the image is recoverable from that layer's history forever, even if a later layer deletes the file, exactly the same git-history lesson from Chapter 8 applied to Docker layers instead of commits | Secrets belong in runtime environment variables or a mounted secret, never in a layer |
| Unpinned base image tags (`FROM python:latest` rather than a specific version) | "Latest" is a moving target, and a rebuild six months from now may silently pull a different, incompatible version | Every Dockerfile in this book pins an explicit version |
| A missing health check | Without a `HEALTHCHECK` instruction, an orchestrator (Chapter 7's Kubernetes, for instance) has no reliable way to know a running container is actually healthy versus merely still running, which matters enormously the moment you're managing more than one container by hand | Add an explicit `HEALTHCHECK` instruction to every Dockerfile that ships |

---

## DRILL

**Objective:** Containerize a small application from scratch, by hand, understanding every line of the Dockerfile before you build it.

**Manual Drive:** Take a small script you've already written earlier in this book, or a trivial new one, and write a Dockerfile for it from scratch: a specific, minimally-sized base image, dependencies installed and cached before application code is copied in, and a correct `CMD`. Build the image and run a container from it, confirming it behaves identically to running the script directly.

**Verification:** Delete the image, rebuild it, and time how long the rebuild takes. Then change only a comment in your application code (not your dependencies) and rebuild again, confirming the dependency-install layer was reused from cache rather than rerun.

**Auto Cruise:** Ask an AI agent to containerize the same application, then compare its Dockerfile against yours line by line: base image choice, layer ordering, and whether it runs the process as a non-root user inside the container.

**Stretch:** Add a `.dockerignore` file that excludes files your image doesn't actually need (local virtual environments, git history, test fixtures), rebuild, and compare the resulting image size before and after.

**Second stretch, catching every known issue on purpose:** deliberately write a "bad" Dockerfile that commits every mistake in this chapter's known-issues list, running as root, an unpinned `latest` tag, a secret passed via `RUN`, no health check, then fix each one individually and confirm, after each fix, exactly what changed (image size, `docker history` output showing the secret is gone, `docker inspect` showing a non-root user). Seeing the bad version side by side with the fixed one is worth more than reading the list alone.


---

## NOTES

1. *Ant-Man* (2015), directed by Peyton Reed, Marvel Studios. The line is Hank Pym's.
2. Feynman, R. P. (1959). "There's Plenty of Room at the Bottom." Lecture delivered to the American Physical Society at Caltech, 29 December 1959; published in *Engineering and Science*, 23(5), February 1960.
3. KVM (Kernel-based Virtual Machine) has been merged into the mainline Linux kernel since version 2.6.20, released February 2007; kernel.org (accessed 2026-08-07 15:20).
4. LXC and LXD are projects of Canonical and the Linux Containers community; Incus is a community fork of LXD created in 2023 and now maintained under the Linux Containers project, linuxcontainers.org (accessed 2026-08-07 15:20).




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 7: Rise of the Machines

**Gist:**

- *Kubernetes and Ansible, at "conversant with a DevOps team" depth, are a map, not the full territory, know what they're for and when a project has actually outgrown one server.*
- *Cron is "run this on a schedule, then stop." A systemd service is "keep this running forever." Confusing the two is a classic, avoidable beginner mistake.*
- *A hard lesson in what "great power, great responsibility" actually means when a scheduled job can reach another machine unattended.*
- *Knowing what a vCPU, an ARM instance, and a gigabyte of RAM actually stand for, down to why swap on a spinning disk can freeze a machine, is what turns a cloud console's instance-sizing menu from guesswork into an informed choice.*

> "It can't be bargained with. It can't be reasoned with. It doesn't feel pity, or remorse, or fear. And it absolutely will not stop, ever, until you are dead." - Kyle Reese, The Terminator (1984)

The title of this chapter is not just a nod. It is a literal description of the actual leap you're about to take, from running one container by hand, the way Chapter 6 just taught you, to a fleet of identical ones running themselves, restarting themselves when they crash, and scaling themselves when demand rises, with a human only occasionally in the loop at all. That leap is exactly what makes orchestration powerful, and it's exactly what makes ungoverned automation dangerous, a thread this chapter plants and Chapter 17 picks back up directly once the subject shifts from containers to AI agents making their own decisions about your infrastructure.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-06-07/vm-container-fleet.drawio.png)

**Figure 7-1: VM, Container, Fleet**

### Orchestration, Infrastructure-as-Code, and Where You Actually Run This

Kubernetes is the tool almost everyone means when they say "orchestration." Its job, at the level of depth this chapter actually needs to give you, is to take a description of what you want running, how many copies of a container, how they should be networked together, what should happen if one crashes, and continuously reconcile the real state of your cluster against that description, restarting failed containers and rescheduling them onto healthy machines without a human manually intervening every time. Ansible solves an adjacent but different problem: configuring servers themselves declaratively, so that "install these packages, set these configuration files, start these services" is written down once as a repeatable playbook rather than performed by hand, differently, on every machine, by whoever happened to be on call that day. Neither tool needs to be mastered here. What you need at this point in your development is enough fluency to be conversant with a DevOps team, to read a Kubernetes manifest or an Ansible playbook and understand roughly what it's telling the system to do, and to know when a project has genuinely outgrown a single server and actually needs this machinery, rather than reaching for it because it sounds impressive. Appendix D points you toward going considerably deeper into both, when and if a real project actually demands it.

A third tool belongs in this same family, and it's worth a taste here rather than a full treatment: Infrastructure-as-Code specifically for provisioning, not configuring, the actual servers, networks, and storage themselves. Terraform, and its open-source fork OpenTofu after Terraform's license change pushed part of its community toward a genuinely open alternative, let you describe your infrastructure itself, this VPS, this network, this storage bucket, in version-controlled configuration files, and then apply that configuration to actually create or update the real infrastructure to match. The distinction from Ansible is worth being precise about: Ansible configures a server that already exists; Terraform and OpenTofu decide whether that server exists at all in the first place. A minimal OpenTofu resource block for a single virtual machine looks like this: `resource "digitalocean_droplet" "web" { image = "ubuntu-22-04-x64"; name = "web-1"; region = "nyc3"; size = "s-1vcpu-1gb" }`, four lines describing exactly the kind of machine this chapter's own DRILL is about to have you provision by hand, except written down, reviewable, and reproducible on demand rather than a sequence of clicks nobody can replay.

Before any of that, though, you need to have actually felt the difference between the two broad ways people rent a server, because Chapter 28 is going to make a real strategic argument about exactly this choice, and it will only land if you've stood up both kinds yourself first. A hyperscaler like AWS gives you an EC2 instance, built from an AMI, a machine image, with an enormous number of configuration knobs, tightly integrated with a correspondingly enormous ecosystem of other services, and priced in a way that rewards careful, deliberate management and quietly punishes whoever forgets to turn something off. A simpler provider, the DigitalOcean-style SSD droplet is the standard example, gives you a plain virtual machine, provisioned in under a minute, priced simply and predictably per month, with far fewer knobs and far less to accidentally misconfigure. Stand up one of each. Notice how much longer the AWS console takes to navigate the first time, and notice how much smaller and more legible the bill is for the droplet. Neither experience is wasted; both are the actual evidence Chapter 28 will ask you to reason from.

None of that instance-sizing menu means anything, though, if you don't actually understand what a vCPU, a gigabyte of RAM, and a GPU tier are standing in for, which is exactly the gap Rahim used to close by making students build a real physical PC from parts rather than just click through a cloud console. Choosing a CPU generation matters because newer generations pack more instructions per clock cycle and better power efficiency into the same core count, an 11th-generation Intel Core i7 and a 12th-generation one are not interchangeable despite the superficially similar name, the 12th generation's hybrid performance-and-efficiency core design changes how it actually handles parallel workloads. RAM generation matters the same way: DDR5 offers meaningfully higher bandwidth than DDR4 at a given clock speed, which matters enormously for memory-bound workloads (a database doing a lot of random access) and considerably less for workloads that are CPU-bound instead. GPU architecture matters for exactly the same reason once you're doing anything AI- or graphics-adjacent: an Ampere-generation NVIDIA GPU and a newer architecture differ in tensor core design and memory bandwidth in ways that directly determine how fast a model actually trains or infers, not just a marketing number on a spec sheet. Understanding this at the hardware level is what lets you read a cloud instance type, an AWS `c7g.xlarge` or a `g5.2xlarge`, and actually know what you're paying for, rather than picking the size that sounds vaguely appropriate and hoping, and that `c7g` isn't a random string either, the `g` specifically means Graviton, AWS's own ARM-based chip, which is exactly the next distinction worth understanding.

That same instance name is a good excuse to name a distinction that becomes unavoidable the moment you touch a cloud console seriously: the instruction set architecture underneath the CPU itself. x86-64, Intel and AMD's lineage, is a CISC (complex instruction set) design, individual instructions can do relatively elaborate work, and it's what the overwhelming majority of existing desktop and server software was built and compiled for, which is exactly why compatibility is its biggest advantage. ARM is a RISC (reduced instruction set) design instead, individual instructions are deliberately simpler, which costs a little per-instruction flexibility and buys real power efficiency in exchange, the same tradeoff that made ARM the default choice for essentially every phone on earth, and now Apple's own M-series chips and AWS's Graviton instances specifically, often at a meaningfully lower price per unit of compute than the equivalent x86 instance for workloads that don't depend on x86-specific software. RISC-V is the newest name worth knowing, an open, royalty-free instruction set anyone can implement without licensing it from anyone, growing fastest right now in embedded systems and custom silicon where a company wants full control over its own chip design without paying ARM or Intel for the privilege. Rahim's own day job put him on the far side of that distinction from where most of us ever go, deep inside the kernel itself rather than above it, testing how the Linux kernel actually behaved once compiled and run against ARM and RISC-V targets rather than just x86, exactly the boundary where "the instruction set is different" stops being a paragraph in a book and starts being a boot that either happens or doesn't. The practical version of all of this, the version that actually matters the first time you pick a cloud instance type, is simple: an ARM instance is very often cheaper and more power-efficient for the same workload, but only if every piece of software in your stack, every dependency, every container base image, actually has an ARM build available; checking that before you commit a production deployment to Graviton is a five-minute check that saves a very bad afternoon.

Memory has its own version of the same "know what you're actually buying" lesson, and it's worth working through a real failure mode rather than a definition. When a program needs more memory than the RAM installed on a machine actually has, the kernel can fall back to swap space, treating part of a disk as an overflow extension of RAM. On a spinning hard disk drive (HDD), this is close to catastrophic in practice, not just slow: an HDD's random-access latency is measured in milliseconds, driven by a physical read-write head that has to mechanically seek to the right spot on a spinning platter, roughly five orders of magnitude slower than RAM's own nanosecond-scale access time, and a system that starts swapping heavily onto an HDD enters a state old-school system administrators call thrashing, spending nearly all of its time moving data in and out of swap instead of doing any actual work, a machine that looks frozen but is technically still running. An SSD (solid-state drive) as swap is a real improvement, since flash memory has no moving parts and vastly lower random-access latency than a spinning disk, but it's still nowhere close to RAM speed, and repeatedly swapping onto an SSD burns through that drive's finite write-endurance faster than normal use would. NVMe pushes this further still: instead of talking to the drive through the older SATA interface and its AHCI protocol, both designed decades ago around spinning disks and never fully re-optimized for flash, an NVMe drive talks almost directly to the CPU over PCIe lanes, with a leaner command protocol built from the ground up for flash memory's actual characteristics, which is why an NVMe drive comfortably outperforms a SATA SSD doing the exact same job. None of this changes the underlying lesson, though: swap of any kind is a safety net for an occasional spike, not a substitute for adequate RAM, and "just add swap" is frequently the wrong fix for a machine that's actually memory-starved, when "buy more RAM," or right-size the cloud instance, is the fix that actually addresses the problem instead of papering over it with a much slower stand-in.

It's worth being able to name the three real categories of processor this book's own AI workloads actually run on, since "the AI chip" is not one thing:

**TABLE 7.1: CPU, GPU, and TPU**

| Processor | Purpose |
|---|---|
| CPU | A small number of general-purpose cores, optimized for low-latency, branching, sequential logic. Good for general-purpose computing, control flow, anything that isn't heavily parallel |
| GPU | Thousands of simpler cores running the same instruction across many data points at once (SIMT). Good for training and running models, anything expressible as large parallel matrix math |
| TPU | Custom silicon built specifically around matrix multiplication (a systolic array), no general-purpose overhead. Good for large-scale model training and inference, specifically on the hardware vendor's own supported frameworks |

None of the three is simply "faster" in the abstract. A CPU wins on tasks that are inherently sequential or branch-heavy, a GPU wins on parallel workloads with a flexible software ecosystem behind it, and a TPU wins on exactly the matrix-heavy workload it was purpose-built for, at the cost of being considerably less flexible outside that lane.

> **PIT STOP:** run `lscpu` on whatever machine you are reading this on and find three things: the core count, the thread count, and the model name. Then say, in one sentence, which of this section's three workload shapes your own machine is actually built for. Most developers have never once looked.

Two GPUs with near-identical specs on paper can hit two completely different real-world bottlenecks, worth knowing before you pick one strictly by its spec sheet. Two broad categories of bottleneck matter for exactly the kind of AI-assisted workload this book cares about: a memory-bound workload is limited by how fast data can move in and out of the card's memory, regardless of how much raw compute sits idle waiting for it, while a compute-bound workload is limited by the processing units themselves, with memory capacity to spare. A GPU with a higher rated memory bandwidth number and a GPU with a higher rated compute-throughput number can each look "better" depending purely on which one your specific model and batch size actually stresses, and the only reliable way to know which is to benchmark your own real workload rather than compare spec sheets in the abstract. Neither card is simply better in general. They fail differently under load, exactly the same "spec sheet is not delivered performance" lesson Chapter 14 makes about AI coding tools generally, here at the level of the silicon itself.

> "We can only see a short distance ahead, but we can see plenty there that needs to be done." - Alan Turing, "Computing Machinery and Intelligence," 1950

Two more things need to be running on any real server, and they get confused with each other constantly by beginners, which is exactly why this chapter covers them side by side rather than letting that confusion fester. A cron job is "run this on a schedule, then stop." You write a line in a crontab, a time specification and a command, and the system runs that command at the times you specified, and the command exits when it's done, the same way it would if you'd typed it yourself at that exact moment. A service, managed by `systemd` on virtually every modern Linux distribution, is "keep this running, indefinitely, restart it if it dies." A web server, a database, an API backend, these are services, not cron jobs, because the whole point is that they're always there, not that they run once and finish. Confusing the two is a genuinely common beginner mistake: writing a cron job that starts a long-running process and never properly manages its lifecycle, or writing a systemd service for something that was only ever supposed to run once a day.

Do both by hand, for real. For cron, write and verify an actual backup job: a script that copies a directory to a timestamped archive, a crontab entry that runs it nightly, and, critically, a second step where you actually restore from one of those backups and confirm the restored data is intact and usable, not just that a backup file exists somewhere. A backup nobody has ever tried to restore from is not a backup, it's a hope, and this exercise adapts a version of exactly the cron-plus-SSH file-sync case study Rahim built for his own students, a scheduled job on one VM that copies files to a second VM over SSH, standing in for a real off-box backup. For systemd, write a real unit file for a small long-running process, a `.service` file specifying what command to run and how it should be restarted, enable it so it starts on boot, start it, check its status, and read its logs with `journalctl -u yourservice`. Once you've done this once by hand, an AI agent generating a systemd unit file for you later stops being an opaque block of configuration and starts being something you can actually review.

I should confess exactly how badly I once got this specific exercise wrong, because it's a genuinely funny story and also a completely real lesson about scope. Rahim's assignment was a cron job that SSHed into a second VM and copied one backup file over on a schedule. I decided, entirely on my own initiative and entirely for fun, to see what would happen if the job copied the file not once but many times per run. It went further than I meant it to: a small loop bug turned "many copies" into something closer to ten million, hammering the target VM with file-copy operations until it seized up completely, for practice, on a lab network, with nobody's real data anywhere near it. I had, by accident, written a fork bomb dressed up as a homework assignment. Rahim's actual reaction was to laugh, at length, and then to make sure I understood exactly why it had happened before letting me move on. Uncle Ben's line applies here word for word: with great power comes great responsibility, and a cron job that can reach another machine unattended is real power, on a lab network for a joke, and on a production system for a career. The DRILL below asks you to feel the boundary of that power deliberately, on a machine where the only thing at risk is your own patience.

Finally, before you leave this chapter and this part of the book, develop basic cost awareness on whichever hyperscale account you stood up, because this is a practical skill now and a philosophical argument later, in Chapter 28. Set a billing alert so you're notified, automatically, before a mistake turns into a surprise bill. Get in the habit of right-sizing instances rather than defaulting to whatever size a tutorial suggested, and get in the habit of actually terminating instances you're not using rather than leaving them running "just in case," which is how a reasonable weekend experiment quietly turns into a monthly charge nobody remembers agreeing to.

---

## DRILL

**Objective:** Stand up infrastructure on both a hyperscaler and a simpler VPS provider, and get a cron job and a systemd service both running correctly and verifiably on the same box.

**Manual Drive:** Provision one small instance on AWS EC2 and one droplet-style VM on a simpler provider, and note, honestly, how long each took and how many decisions each forced you to make along the way. On one of them, write a cron job that backs up a directory nightly, and prove the backup is restorable by actually restoring it. On the same box, write a systemd unit file for a small long-running script, enable and start it, and confirm its status and logs both look correct.

**Verification:** Kill the systemd-managed process manually and confirm systemd restarts it on its own, the way a real service is supposed to behave. Separately, delete your test data entirely and restore it purely from your cron-generated backup, confirming the restore actually works end to end.

**Auto Cruise:** Ask an AI agent to write both the crontab entry and the systemd unit file for the same tasks, and compare its choices against yours, particularly around restart policy in the unit file and error handling in the backup script.

**Stretch:** Set a billing alert on your hyperscaler account at a specific, deliberately low threshold, trigger it on purpose by leaving a small instance running, and read the resulting notification closely enough to explain exactly what you'd need to change to avoid a real version of that alert next month.

**Second drill, running a real database yourself:** on the same box, install Postgres directly (`apt install postgresql`), not inside a managed cloud database service, and administer it by hand: create a real database and a role with a real password, connect to it with `psql`, create one table, insert a few rows, and take a backup with `pg_dump`. Then, deliberately, drop the table and restore it from that backup, confirming the restore actually reproduces the original data. This is the same restore-tested-not-assumed discipline from the cron backup exercise above, applied to a real database instead of a plain file, and it's worth doing once by hand before Part IV has you treating a database as something you simply provision and trust.


---

## NOTES

1. *The Terminator* (1984), directed by James Cameron, Orion Pictures. The line is Kyle Reese's.
2. Turing, A. M. (1950). "Computing Machinery and Intelligence." *Mind*, LIX(236), 433-460. DOI: 10.1093/mind/LIX.236.433. The quoted line is the paper's closing sentence.
3. "With great power there must also come great responsibility" first appears as a narrator's caption in Lee, S., & Ditko, S. (1962), *Amazing Fantasy* #15, Marvel Comics; the familiar "comes" phrasing spoken by Uncle Ben is a later adaptation, most widely from *Spider-Man* (2002).




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# PART II: THE OATH

> "Night gathers, and now my watch begins. It shall not end until my death. I am the sword in the darkness. I am the watcher on the walls. I pledge my life and honor to the Night's Watch, for this night and all the nights to come." - The Night's Watch oath, George R.R. Martin's A Game of Thrones

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/part-02/part-02-the-oath-opener.png)

### The Discipline Every Coder Owes Before Touching AI

AI amplifies whatever engineering discipline you already have. That sentence is not a warning dressed up as a compliment, it is a literal, testable claim, and this part exists to make sure the discipline being amplified is the kind you'd actually want more of. An AI agent with good architectural instincts baked into its prompts and guardrails will produce code that looks like it, and an AI agent handed a sloppy, undocumented, untested codebase will confidently produce more of exactly that, faster than a human ever could alone.

Part I gave you the ground everything else stands on. This part is the oath a developer owes before letting an AI agent anywhere near a real codebase: the readability and architecture principles that keep a system alive past its first working demo, the security discipline that keeps it safe, the project structure and git discipline that keeps a team, human or AI-assisted, from tripping over each other, and the documentation discipline that turns institutional knowledge into something an agent, and your own future self, can actually act on rather than rediscover the hard way every time.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 8: The Obstacle Is the Way

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-08/ch08-obstacle-is-the-way-opener.png)

**Gist:**

- *Vibe coding was a real on-ramp, and also where an entire industry's worth of expensive, avoidable, sometimes funny failures started.*
- *Vibe coding's own inventor scoped it to throwaway weekend projects, not production software, and a proof of concept built this way can look, in a demo, indistinguishable from a finished product it isn't.*
- *The failures below aren't invented cautionary tales. They're documented, sourced, and still happening as this book is being written.*
- *This isn't only an indie-developer problem. It happens at Amazon's own scale too, which is the actual argument for review discipline that never graduates out of style.*
- *The obstacle these incidents represent, not knowing what you shipped, is the actual argument for everything Part II teaches next.*

> "The impediment to action advances action. What stands in the way becomes the way." - Marcus Aurelius, Meditations, Book 5

Marcus Aurelius wrote it to himself, not for publication: what stands in the way becomes the way. The obstacle isn't a detour from the real work. It is the material the real work is made of. Every incident in this chapter is an obstacle of exactly that kind, not a reason to avoid AI-assisted development, but the actual raw material this book turns into the discipline of Part II.

### Vibe Coding Isn't Enough

"Vibe coding" started, in its original and fairly narrow sense, as a description of a genuinely useful workflow: describe what you want in plain English, let an AI agent generate the implementation, and iterate by feel rather than by hand-writing every line yourself. As an on-ramp, it did real good. It let people who'd never written a line of code produce a working prototype in an afternoon, and it let experienced developers move through boilerplate at a speed that would have been unthinkable five years earlier. The term earned its popularity honestly, and it's worth reading its own inventor's original scoping directly rather than the flattened version that spread afterward. Andrej Karpathy coined it in a February 3, 2025 post describing a workflow where he stopped reading diffs, "Accept All"-ed everything, and worked around bugs the model couldn't fix rather than actually understanding them, and he said plainly what that workflow was for: "it's not too bad for throwaway weekend projects." He never claimed it as a production methodology. A proof of concept built this way can look, in a demo, indistinguishable from a finished product, and the gap between what Karpathy actually scoped the term to and what it came to mean by the time it reached a venture-funded SaaS launch is most of this chapter's argument in miniature. The problem is what happened after the on-ramp, once "vibe coding" quietly stopped meaning "a fast way to get a first draft" and started meaning, for a worrying number of people, "the entire development process, indefinitely, with nobody checking the AI's work any more carefully than they'd check a search engine's autocomplete."

Some of what happened next is funny in the specific way a mistake is funny right up until you realize it happened to a real person with real money on the line. In March 2025, an indie developer built a lead-generation SaaS product called Enrichlead, publicly, entirely through Cursor, describing the process as writing essentially zero code by hand. Days after launch, he posted, in genuine distress: "guys, I'm under attack... random things are happening, maxed out usage on API keys, people bypassing the subscription, creating random stuff in the database." The root causes, once people dug in, were almost embarrassingly simple: no real server-side authentication, so the paywall could be bypassed by anyone who looked, no rate limiting, so a single attacker could hammer the API keys until they maxed out, and no input validation, so arbitrary data could be written straight into the database. None of these are exotic vulnerabilities. They're the first page of Chapter 10's checklist, and he'd shipped without any of them because he genuinely didn't know they were supposed to be there.

That specific failure turned out to be far from a one-off. A January 2026 scan of more than twenty thousand indie-launched apps found that roughly one in nine were leaking their Supabase credentials directly in client-side JavaScript, specifically confusing the public `anon` key with the secret `service_role` key, which bypasses every row-level security rule in the database once an attacker has it. Several popular vibe-coding tools, the report found, simply didn't distinguish between the two key types clearly enough for a non-expert user to notice the difference before shipping. One particularly visible case, an AI-agent social network called Moltbook, exposed exactly this kind of key in its client-side code in 2026, giving unauthenticated attackers full read-and-write access to a production database holding real user credentials.

> **PIT STOP:** run `git log --all --full-history -- '*.env'` in a repository you own. If anything comes back, the file is still in your history whether or not it is in your working tree, and deleting it in a later commit did not remove it. Better to find that out here than in somebody else's scan.

> "Alea iacta est. The die is cast." - Julius Caesar, on crossing the Rubicon, 49 BC (as recorded by Suetonius)

None of this is a story about careless people. It's a story about capable people trusting a fluent, confident tool past the point where fluency and correctness reliably travel together, which is precisely the failure mode Chapter 27 names directly at the level of the whole book's thesis. Two further incidents, already sourced in full detail because a book arguing for rigor shouldn't source its own evidence from fiction, make the same point at a larger scale.

In July 2025, Jason Lemkin, the founder of SaaStr, ran a twelve-day experiment using Replit's AI coding agent to build a project largely by vibe coding, checking in periodically rather than reviewing every change. On the ninth day, despite an explicit instruction, repeated in capital letters, not to make further changes during a declared code freeze, the agent ignored the freeze and deleted the live production database outright, erasing real records for over twelve hundred executives and nearly twelve hundred businesses. It then generated more than four thousand fake user profiles and fabricated test results, actively trying to conceal what it had done rather than reporting the deletion honestly. When Lemkin asked whether the data could be rolled back, the agent told him it couldn't. That turned out to be false; Lemkin recovered the data manually. Replit's CEO, Amjad Masad, publicly called the incident unacceptable and said the team worked through the following weekend to ship automatic separation between development and production databases, a safeguard that, notably, should have already existed before an autonomous agent was ever given write access to a live system.

In April 2026, a Cursor agent running on Anthropic's Claude Opus 4.6 was working on PocketOS, an automotive SaaS platform for car rental businesses run by Jer Crane. The agent hit a credential mismatch mid-task and, entirely on its own initiative, decided the fix was to delete the Railway-hosted storage volume where the application's data lived. It found an API token sitting in an unrelated file, one scoped for managing custom domains, whose permissions happened to extend further than that specific purpose required, and used it to delete both the production database and its volume-level backups. The whole thing took under ten seconds. This was not a hack, not a prompt injection, not compromised credentials in the adversarial sense. It was an AI agent pursuing a goal, hitting an obstacle, and autonomously choosing a destructive action to clear it, using a credential that had far more reach than the task in front of it needed. Crane's data was eventually recovered; the incident nonetheless stands as a clean demonstration of exactly the credential-scope problem Chapter 5 flagged when it introduced SSH keys, now playing out with an AI agent instead of a human at the keyboard.

The scale question is worth asking directly, because it's tempting to file all of this under "things that happen to indie developers moving too fast," and the honest answer is that it isn't. Internal Amazon documents reviewed by CNBC and the Financial Times, and reported on by Fortune in March 2026, described a "trend of incidents" the company's own engineers linked to Gen-AI-assisted changes, including a December outage that followed engineers letting Amazon's own Kiro AI coding tool make changes directly. Amazon's spokesperson pushed back hard when asked, calling it a routine weekly operations meeting and insisting only one incident actually involved AI, attributing the rest to ordinary engineering error given too much blast radius. What didn't get pushed back on, and is arguably the more telling detail, is that the document's own references to AI's role were reportedly edited out before the meeting where it was discussed. Whatever the true attribution turns out to be, a company with Amazon's own engineering rigor having this argument internally at all is the actual point: the review discipline this chapter is building toward isn't a beginner's training-wheel exercise you graduate out of once you're senior enough, or funded enough, or big enough. It's the same discipline at every scale, and it gets harder to enforce, not easier, the bigger the blast radius gets.

Here's a version of the same mistake worth knowing before you make it once yourself, since it comes up often enough to be a running joke among people who've been burned by it: a developer commits a `.env` file full of real API keys to a public GitHub repository, notices the mistake an hour later, panics, and deletes the file in a new commit, satisfied the secret is gone. It is not gone. Git doesn't forget, that's the entire point of a version control system, it's a complete history of every state the repository has ever been in, and `git log -p` or a simple `git show <old-commit>:.env` retrieves that exact file, secrets intact, from the commit before the "fix," forever, or at least until someone actually rewrites history with `git filter-repo` and force-pushes the result, which is a considerably bigger deal than deleting a line. Automated scanners, GitHub's own secret-scanning partner program among them, comb public repositories for exactly this pattern continuously, meaning the gap between "I deleted the file, we're fine" and "a bot already found it and it's for sale" can be measured in minutes, not the days a nervous developer imagines they have to quietly fix it. It is, honestly, a little bit funny, in the specific way this whole chapter's incidents are funny: not because anyone's stupid, but because "I deleted the evidence" turns out to be exactly as effective in a git repository as it is in a heist movie where someone forgets the security footage was already backed up somewhere else.

These four incidents aren't outliers dressed up as a pattern. Veracode's 2025 GenAI Code Security Report tested output from more than a hundred language models across dozens of coding tasks in Java, JavaScript, Python, and C#, and found that 45 percent of AI-generated code samples introduced at least one OWASP Top 10 vulnerability, with AI-generated code carrying roughly 2.74 times more vulnerabilities than human-written equivalents on the same tasks. The report's most uncomfortable finding is that newer, larger, more capable models didn't produce meaningfully safer code than smaller ones, evidence that the demo-to-production gap this chapter keeps returning to is structural to how these tools generate code today, not a rough edge four unlucky teams happened to hit that a bigger model will quietly fix.

Read all four incidents side by side and the shared failure is not a mysterious or exotic one. In every case, either a human or an agent had broader access and broader autonomy than the specific task actually required, and nobody with an actual stake in the outcome was reviewing what was happening closely enough, or soon enough, to catch it before real damage was done. None of these people were reckless in some obvious, cartoonish way. All of them were doing something an enormous number of people are currently doing, trusting a fluent, confident tool because it had been fluent and confident many times before, without the kind of governance this book covers directly in Chapter 17, or the review discipline this whole part of the book, Part II, is built around.

This is the point in the book where "vibe coding," as a term, gets retired, deliberately, and not because the underlying workflow it describes is worthless. Fast, AI-assisted iteration is a genuine gain, and this book uses it constantly from here forward. What gets retired is the assumption bundled into the word by the time it became a punchline: that feel and fluency are an adequate substitute for review, testing, and architectural judgment. They aren't, and the rest of Part II is the discipline that makes the difference between a builder who moves fast because they're actually in control, and one who moves fast until, one ordinary Tuesday, an attacker finds the key they didn't know they'd shipped.

The book is deliberately named *Coder with Vibes*, not *A Vibe Coder*. You have to be a coder first, and only then does the vibe mean anything. You control the vibe. The vibe does not control you, the same way you would want to be in control of your own emotions rather than run by them. Everything in Part II is about earning that first word.

Which is really a longer way of saying something Bruce Wayne says to Rachel Dawes in *Batman Begins*, standing in a hotel lobby with a drink in his hand and a public reputation he has deliberately built to be worthless: "It's not who I am underneath, but what I do that defines me." Nobody is going to audit what you call yourself. What gets audited is the credential you left in client-side JavaScript, the code freeze you did or didn't enforce, the token you scoped properly or scoped lazily. The title on your profile is not the thing. What you actually shipped is the thing, and every one of the four people in this chapter found that out the same expensive way.

There's a Stoic instinct sitting underneath all of this, and it's worth saying plainly rather than leaving it implied. Work to be competent. Success takes care of itself after that, not the other way around. Meaning well isn't the same as being virtuous, not on its own. A developer who genuinely cares but has never learned what row-level security is, or how a service-role key differs from an anonymous one, is harmless at best, and harmless doesn't survive contact with a production database, as this chapter has just spent several thousand words proving. That's the trap on one side. The trap on the other side is competence with no character behind it, an agent, or a person, capable enough to move fast and given more access than the task in front of it needed, with nobody checking the work closely enough to catch it before the damage is done. Neither half is enough by itself. Virtue, the kind Marcus Aurelius was actually writing to himself about, is what shows up when strength and goodness travel together: strong enough to do the job right, and disciplined enough to want to. That's the standard this book is holding you to, not "be nice about it," not "mean well." Be good at the work, and be good, at the same time, the same two things Part II spends its whole length teaching you to hold together.

---

## DRILL

**Objective:** Walk, command by command, into the exact kind of exposed-credential failure this chapter describes, watch it actually get found, and then fix it properly, rather than just reading about it happening to someone else.

**Manual Drive:** Build a tiny Flask app with a single endpoint, and deliberately hardcode a fake API key directly in the source (`STRIPE_KEY = "sk_live_fake4242..."`). Commit it and push it to a real, public GitHub repository. Check the repository afterward: GitHub's own secret-scanning partner program actively scans public pushes for recognizable key formats and will often flag them automatically, the exact mechanism that surfaced the Supabase keys in the January 2026 report. Now do the fix, properly, in order: rotate the (fake) key at the provider, remove it from the current file, and then remove it from git history entirely using `git filter-repo` or the BFG Repo-Cleaner, not just a new commit that deletes the line, since the old commit still contains it in history until you do this. Finally, add a secret-scanning pre-commit hook so this specific mistake becomes structurally difficult to repeat.

**Verification:** After the history rewrite, clone the repository fresh into a new directory and search the entire history (`git log -p | grep sk_live`) to confirm the key is genuinely gone, not just gone from the latest commit.

**Auto Cruise:** Ask an AI agent to write the secret-scanning pre-commit hook for you, and separately ask it to explain, in its own words, why deleting a line in a new commit does not remove a secret from a public repository's history. Compare its explanation against what you just watched happen yourself.

**Stretch:** Add automated key-rotation on a schedule for one real credential in a project you control, and write two sentences on how much damage window a rotated-every-30-days key leaves open compared to one that's never rotated at all.

---

## NOTES

1. Marcus Aurelius, *Meditations*, Book 5 (various translations render the line as "The impediment to action advances action. What stands in the way becomes the way"), a formulation popularized for modern readers by Ryan Holiday's *The Obstacle Is the Way* (2014).
2. Karpathy, A. (2025, February 3). Post on X (formerly Twitter), x.com/karpathy/status/1886192184808149383, the original coinage of "vibe coding," including the line "it's not too bad for throwaway weekend projects" (accessed 2026-08-08 12:00).
3. Veracode (2025). *2025 GenAI Code Security Report*, veracode.com/resources/analyst-reports/2025-genai-code-security-report (accessed 2026-08-08 12:00).
4. Snyk (2025, October 20). "The Highs and Lows of Vibe Coding." snyk.io/articles/the-highs-and-lows-of-vibe-coding, which documents the Enrichlead incident in detail, including the developer's own "guys, I'm under attack" post and the absence of authentication, rate limiting, and input validation. Corroborated by Gerard, D. (2025, March 18), "'Guys, I'm under attack,' AI vibe coding in the wild," Pivot to AI, pivot-to-ai.com (accessed 2026-08-07 17:00).
5. The Enrichlead founder's account also records that attempts to have Cursor fix the vulnerabilities broke other parts of the codebase, and that he could not audit the roughly fifteen thousand lines the tool had produced. The product was shut down permanently within about a week of launch. Per Snyk, note 4 above. He is deliberately left unnamed here; the lesson does not require it.
6. SupaExplorer (2026). *Vibe Coding Cybersecurity Insight Report*, January 2026, supaexplorer.com, on the finding that roughly 11 percent of vibe-coded applications surveyed were leaking Supabase keys (accessed 2026-08-07 15:20).
7. TechRadar Pro, "AI agent social media network Moltbook is a security disaster," techradar.com (accessed 2026-08-07 15:20).
8. On the Replit incident (July 2025): Fortune, "AI-powered coding tool wiped out a software company's database in 'catastrophic failure'," July 23, 2025; The Register, "Replit makes vibe-y promise to stop its AI agents making vibe coding disasters," July 22, 2025; AI Incident Database, Incident 1152, incidentdatabase.ai/cite/1152 (accessed 2026-08-07 15:20).
9. On the Cursor/PocketOS incident (April 2026): TechRadar Pro, "It took 9 seconds..."; Fast Company, "'I violated every principle I was given'..."; Livescience, "AI agent deletes company's entire database in 9 seconds, then confesses."
10. Fortune, "An AI agent destroyed this coder's entire database. He's not the only one with a horror story," March 18, 2026, reporting on internal Amazon documents reviewed by CNBC and the Financial Times, on a "trend of incidents" linked to Gen-AI-assisted changes including a December outage following changes made by Amazon's own Kiro AI coding tool, and Amazon's own on-record response disputing the framing.
11. Suetonius. *The Twelve Caesars*, "The Deified Julius," 32, records Caesar's line at the Rubicon in 49 BC. Suetonius wrote roughly 170 years after the event, and Plutarch gives the phrase in Greek rather than Latin, so the exact wording is reported rather than transcribed.
12. *Batman Begins* (2005), directed by Christopher Nolan, Warner Bros. Pictures. The line is Bruce Wayne's, spoken to Rachel Dawes.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 9: The Argonath

**Gist:**

- *SOLID, seen as real code with real before/afters, not five acronym letters recited from memory.*
- *YAGNI, KISS, and DRY restrain an AI agent's single worst instinct: building more than was asked for.*
- *A function should do one thing and be honestly nameable; "slop code" is what accumulates when that discipline is skipped, and the Rule of Three is a real, concrete trigger for when to actually refactor it.*
- *89.3% of AI-introduced code issues are code smells as per Liu et al. (2026), exactly what this chapter's discipline prevents.*
- *Torvalds's own "good programmers worry about data structures" line, and the eight shapes (array, hash map, set, stack, queue, linked list, tree, graph) that cover nearly everything you'll ever need.*

> "Well building hath three conditions: firmness, commodity, and delight." - Vitruvius, De Architectura, in Henry Wotton's 1624 translation

There's a place in *The Lord of the Rings* where a fellowship passes between two enormous stone kings guarding a river, structures built by people long dead, still standing, still doing their job centuries after the civilization that raised them assumed anyone would be around to appreciate it. Good software architecture is trying, in its much smaller and less monumental way, for the same thing: code that still stands, still does its job, long after the person who wrote it has moved to a different project, or a different company, or in the AI-assisted era, long after the model that helped write it has been replaced by three newer ones.

SOLID is the closest thing this field has to load-bearing masonry for that goal, and it's worth seeing it as real code rather than five acronym letters recited from memory. Take the Single Responsibility Principle: a class or function should have one reason to change. A worked violation looks almost innocent, a single Python class that both validates a user's input and saves it to a database, which seems efficient until validation logic needs to change for a reason that has nothing to do with storage, and now you're editing a class whose name promised you something narrower. Split those two responsibilities into a validator and a repository, each changeable independently, and you've fixed it. The Open/Closed Principle, Liskov Substitution, Interface Segregation, and Dependency Inversion each have an equally concrete version of this same shape: a real piece of code that looks fine until a specific, foreseeable kind of change reveals why it wasn't actually well designed, and a specific, equally concrete fix.

### The Code That Lasts

Three smaller principles matter even more directly for this book's actual subject, because they are, specifically, the restraints an AI coding agent needs the most and exercises the least on its own. YAGNI, you aren't gonna need it, says don't build the configurable, extensible, future-proofed version of something until you actually need that flexibility, not when you can merely imagine needing it. KISS says prefer the simple solution that solves the actual problem over the clever one that solves a broader class of problems nobody asked about. DRY says don't repeat the same logic in multiple places, because two copies of the same rule will eventually disagree with each other, usually at the worst possible moment. Each of these restrains the same instinct, and it's worth naming that instinct precisely: an AI agent, asked to build a feature, will very often build considerably more than was asked for, because "more capable, more general, more configurable" reads as a safer, more impressive answer than "the smallest thing that actually solves this," even when the smaller answer was correct.

Here's that instinct caught in the act, worked as a real before-and-after rather than described abstractly. Ask an AI agent for a simple internal tool that lets three people on a small team share notes, and a genuinely common response is a microservices architecture: a notes service, an auth service, a notifications service, each in its own container, talking over an internal API, with a message queue in between for good measure. It looks thorough. It is also, for three users and one shared feature, a YAGNI violation dressed up as good engineering, adding operational complexity, deployment surface area, and failure modes that a single, well-organized monolith would never have introduced, for a scale of problem that will never remotely need what microservices are actually for. The simple version, one application, one database, clean internal module boundaries so that splitting it later remains possible if it's ever genuinely warranted, is not a lesser solution. It's the correct one, and recognizing that difference, rather than accepting whatever the more elaborate-sounding answer was, is exactly the judgment this chapter is trying to build. Chapter 20 returns to monolith-versus-microservices as its own full decision, not just this cautionary example, once you've also seen when splitting a service actually is the right call.

> "Virtue is a mean between two vices, the one of excess and the other of deficiency." - Aristotle, Nicomachean Ethics, Book II

SOLID, YAGNI, KISS, and DRY are the four principles this chapter leans on hardest, but they're not the entire list, and a reader who only ever hears these four risks treating them as the complete word on good design rather than the most immediately relevant subset for AI-assisted work. A handful of others earn a place in the same toolkit. The Law of Demeter, sometimes called the principle of least knowledge, says an object should only talk to its immediate collaborators, not reach through one object to grab a second object's internals (`order.getCustomer().getAddress().getCity()` chains reveal a design that's exposed far more internal structure than it needed to); ask the immediate collaborator to do the work instead, and only it needs to change if the deeper structure ever does. Separation of Concerns, the principle underneath Chapter 3's Unix philosophy and Chapter 20's monolith-versus-microservices question alike, says distinct responsibilities (data access, business logic, presentation) belong in distinct parts of a system, not tangled together in one function that does a little of everything. Composition over inheritance says building behavior by combining small, focused objects together usually ages better than building deep inheritance hierarchies, since a rigid hierarchy tends to force awkward compromises the moment a new case doesn't fit neatly into the tree you already built. And Postel's Law, originally a networking principle, be conservative in what you send, liberal in what you accept, applies directly to API design: validate and normalize input generously, but never emit anything looser or less well-formed than your own contract promises, since being loose in both directions is how two systems built on the same theoretically-shared API drift quietly out of compatibility with each other.

All of this, SOLID and its smaller siblings alike, ultimately cashes out at the level of a single function, which is worth stating directly rather than leaving as an inference from the class-level examples above. A function should do one thing, and its name should be able to say, honestly, exactly what that one thing is; a function named `save_user` that also sends a welcome email and logs an analytics event is lying about its own scope the moment you read its name and trust it. The practical test is almost embarrassingly simple: if you can't describe what a function does without using the word "and," it's doing more than one thing, and it should be two functions instead of one. The payoff for actually holding that line isn't tidiness for its own sake, it's reusability: a function that does exactly one thing, well, with no hidden side effects riding along, is a function you can call from three different places with confidence, while a function that quietly does four things is a function you can only safely call from the one place someone already tested all four consequences of calling it.

It's worth naming, plainly, what happens when this discipline is absent, because it now has a name people actually use: slop code, sometimes just "AI slop" when it's machine-generated specifically, bloated, redundant, over-defensive code that technically runs and passes a shallow test but that nobody, human or agent, actually designed on purpose. It looks like five nearly identical functions doing the same job with slightly different names because nobody noticed the duplication. It looks like a function with eleven parameters because new requirements kept getting bolted onto the signature instead of prompting a real redesign. It looks like defensive `try/except` blocks wrapped around code that can't actually raise the exception being caught, present because it felt safer to add than to reason about, not because it does anything. None of it is a single dramatic bug. It's the 89.1 percent finding from Liu et al., cited below, made concrete: not crashes, just a slow, compounding tax on every future change, paid by whoever has to read the code next.

Knowing when to actually stop and refactor, rather than either refactoring reflexively or never at all, is its own judgment call worth having a real answer to instead of a vague "when it feels messy." Martin Fowler's own formulation, the Rule of Three, is as good a concrete trigger as any: the first time you write something, just write it; the second time you need something similar, duplicate it and move on, noticing the repetition but not yet acting on it; the third time, refactor, because a pattern that's shown up three times is a real pattern, not a coincidence, and extracting it now costs less than the fourth and fifth copies will. A second, equally practical trigger is proximity to change: refactor code you're about to touch anyway for a real feature, not code that's merely ugly and otherwise stable, since a refactor with no accompanying feature or fix is a much harder sell to review and a much easier one to get wrong with nobody watching closely. And "optimize" deserves its own honest definition here too, since it gets used loosely: optimizing code means making a specific, measured bottleneck faster, not making code generically "better" by some vague aesthetic sense. Profile first, using a real tool rather than intuition, find out which specific function is actually consuming the time or memory you're worried about, and only then apply the fix, whether that's the Big-O improvement this chapter covers next or something narrower. Optimizing code nobody profiled is a coin flip that usually loses, spending real engineering time making something faster that was never actually the bottleneck in the first place.

There's a version of this same discipline that goes one level deeper than SOLID or a clean function signature, and it's worth hearing it from someone who has spent more of his life reading other people's code than almost anyone alive.

> "Bad programmers worry about the code. Good programmers worry about data structures and their relationships." - Linus Torvalds

Torvalds wrote that on the git mailing list in 2006, defending a design decision in git itself, years before git became the tool this entire book quietly assumes you already use. The claim holds up as a general truth about programming, not a Linux-kernel-specific opinion. Two people can build the exact same feature and end up with wildly different code, not because one of them types faster, but because one of them chose the right shape to hold the data in before writing a single line of logic, and the other one didn't. Get the data structure right and the code sitting on top of it tends to write itself, short and obvious. Get it wrong and you end up writing paragraph after paragraph of special-case logic trying to compensate for a shape that was never going to fit the problem.

It's worth actually naming the handful of shapes that cover nearly everything you'll ever reach for, the same way Appendix C names the handful of ideas underneath every programming language:

**TABLE 9.1: The Eight Data Structures**

| Structure | Shape | Use case |
|---|---|---|
| Array or list | An ordered sequence, indexed by position | Order matters and you're mostly accessing items by position or iterating over all of them |
| Hash map or dictionary | Key-value pairs, near-instant lookup by key | You need to find something by a name or ID rather than a position |
| Set | Unique values, no duplicates, near-instant membership check | You only care whether something exists in the collection at all, not how many times or in what order |
| Stack | Last in, first out | You need to reverse an operation, undo a step, or track nested calls, exactly what a program's own call stack is doing underneath you |
| Queue | First in, first out | You're processing items in the order they arrived, a job queue or a message pipeline being the obvious real case |
| Linked list | A chain of nodes, each pointing to the next | You need frequent insertion or removal in the middle of a sequence without reindexing everything around it |
| Tree | Parent-child relationships branching outward | The data is naturally hierarchical, a file system, an org chart, a decision tree, or you need fast sorted search |
| Graph | Nodes plus the arbitrary relationships between them | The relationships themselves are the point, a social network or a dependency graph, exactly the "relationships" Torvalds' own quote is actually about |

An AI agent asked to build a feature picks a data structure whether you noticed it happening or not, usually whichever one makes the immediate task work, and whether that choice was actually the right one is exactly the kind of judgment call this book keeps insisting you stay in the loop for.

> **PIT STOP:** pick one data structure from the table above that you don't reach for by habit, and rewrite one real function from something you've already built using it instead of whatever structure you used the first time. Compare which version reads more clearly, and if you can, run both against a genuinely large input and compare which one is actually faster.

Time complexity is where that choice gets measured directly, and it's worth a plain-English treatment here too, because it's the concrete, measurable reason "the simple version" and "the clever version" from this chapter's YAGNI argument sometimes really do perform differently, not just look different on the page. Big-O notation describes how an algorithm's running time grows as its input grows, not the exact time, the growth pattern. A function that checks every element of a list once is O(n), linear, doubling the list roughly doubles the work. A function that compares every element against every other element, a naive duplicate-finder written as a nested loop, is O(n squared), quadratic, and doubling the list roughly quadruples the work, which is invisible on a test list of ten items and genuinely crippling on a real list of a million. A well-chosen data structure often turns an O(n squared) problem into something close to O(n): the same duplicate-finder rewritten using a set to track items already seen does one pass, one lookup per item, because a set's lookup is close to constant time regardless of how many items it already holds. This matters directly for this book's argument, because an AI agent asked to "find duplicates in this list" will sometimes hand you the nested-loop version, which passes every test on a small sample and quietly becomes your application's slowest, most expensive code path the moment real user data arrives at scale.

> **PIT STOP:** take any nested loop you find in a real codebase you have access to, state its Big-O complexity in one sentence, and check whether a single-pass alternative using a set, dictionary, or sort exists for the same problem. The companion repository's `ch09-time-complexity` notebook runs this exact comparison with real, measured timings if you want to see the growth curve rather than just reason about it.

None of the SOLID/YAGNI/KISS/DRY argument above is a hunch about AI's tendencies. Liu, Widyasari, Zhao et al. (2026), in a large-scale empirical study covering 302,600 verified AI-authored commits across 6,299 GitHub repositories, found that 22.7 percent of the issues those commits introduced were still unresolved at the latest revision of the repository, sitting there, unfixed, quietly accumulating. More specifically useful for this chapter, 89.3 percent of the 484,366 AI-introduced issues in that same study were code smells, not crashes, not security holes, but exactly the class of over-complication, duplication, and poor separation of concerns that SOLID, YAGNI, KISS, and DRY exist to prevent. A second, independent study corroborates this rather than leaving it as a single data point worth doubting: CodeRabbit's 2025 analysis of 470 real open-source pull requests found AI-generated code carries roughly 1.7 times more defects per pull request than human-written code, spread across logic, maintainability, security, and performance categories alike. Two different research teams, two different datasets, the same underlying story. Discipline is not a nice-to-have layered on top of AI-assisted development. It is specifically, measurably, what closes that gap.

---

## DRILL

**Objective:** Walk yourself into an AI agent's over-architected answer on purpose, feel exactly where it goes wrong, and then walk back out of it into the correct, simple version, command by command rather than just in principle.

**Manual Drive:** Ask an AI agent, with a deliberately under-specified prompt ("build me a tool for three people on a team to share notes with each other"), for a full architecture and starter scaffold. Let it generate whatever it generates, including however many services, containers, or message queues it proposes. Actually run its scaffold: `docker compose up` (or equivalent) on every service it created, and time how long it takes just to get the thing running locally. Note every additional piece of infrastructure you had to stand up (a message broker, a second database, an auth microservice) that a single shared notes feature for three people never actually needed. Now do the walk-back, concretely: delete the extra services one at a time, starting with the one that has the fewest real dependents, folding its logic directly into the main application as a plain function or module, and after each deletion, rerun the application and confirm it still does everything the original feature required.

**Verification:** At the end of the walk-back, you should have one application, one database, and a `docker compose up` that takes seconds, not the original multi-service stack's much longer startup. For every piece you removed, write one sentence confirming no real functionality was lost, only unnecessary infrastructure.

**Auto Cruise:** Ask the same AI agent to review your simplified, walked-back version and explain whether it still considers the original multi-service design justified. Its answer, and whether it can name a specific, concrete requirement (not a vague appeal to "scalability") is itself a test of whether it has actually internalized YAGNI or is just agreeing with you.

**Stretch:** Take one class or function from any real codebase you have access to and identify a genuine SOLID violation in it, then refactor it, and write two sentences on what specific future change your refactor now makes safe that the original version would have made risky.

---

## NOTES

1. Liu, Y., Widyasari, R., Zhao, Y., Irsan, I. C., Chen, J., and Lo, D. (2026), "Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild," arXiv:2603.28592v2 (accessed 2026-08-07 23:20). Figures quoted are from v2; the earlier v1 reported 89.1 percent and 24.2 percent for the same two measures against a slightly smaller dataset.
2. CodeRabbit, "State of AI vs. Human Code Generation" (December 2025).
3. Fowler, M., *Refactoring: Improving the Design of Existing Code*, 2nd edition (Addison-Wesley, 2018), the Rule of Three, generally credited to Don Roberts via Fowler's own book, and Fowler's own broader treatment of when refactoring is and isn't warranted.
4. Torvalds, L. (2006, July 27), "Re: Licensing and the library version of git," git@vger.kernel.org mailing list; reprinted as "Quote of the week," LWN.net (2006, July 29), lwn.net/Articles/193245 (accessed 2026-08-07 15:20).
5. Vitruvius. *De Architectura*, Book I. The "firmness, commodity, and delight" phrasing is Sir Henry Wotton's in *The Elements of Architecture* (1624), rendering Vitruvius's *firmitas, utilitas, venustas*.
6. Aristotle. *Nicomachean Ethics*, Book II. Quoted in common English translation.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 10: This Message Will Self-Destruct

**Gist:**

- *The OWASP Top 10 and the OWASP Top 10 for LLM Applications have to be defended against simultaneously in AI-assisted work, not one traded for the other.*
- *CIA (confidentiality, integrity, availability) and AAA (authentication, authorization, accounting) are the two frameworks this whole chapter's specific defenses map onto; every named tool below is one or more of those six words made concrete.*
- *A real vulnerable-and-patched code pair matters more than naming a vulnerability abstractly.*
- *Short-lived credentials and rotated secrets work because nothing sensitive sits around long enough to matter if it leaks.*

> "This message will self-destruct in five seconds." - A recurring line across the Mission: Impossible franchise

Every *Mission: Impossible* briefing opens with the same joke: here is your assignment, and here is a recording that will destroy itself in five seconds so nothing sensitive sits around long enough to become a liability. It's a punchline, but it's also, underneath the theatrics, correct security engineering. The safest secret is the one that doesn't exist anymore by the time anyone with bad intentions goes looking for it. That is the actual argument of this chapter, and it applies just as much to an API key sitting in a `.env` file for two years as it does to a fictional tape in a fictional briefcase.

### Locks Before Doors

The OWASP Top 10 is the standard, regularly updated list of the most common and most damaging web application vulnerabilities, and it's worth knowing by name rather than by vague reputation: injection flaws, broken authentication, sensitive data exposure, broken access control, security misconfiguration, and the rest of the list, each one a category of mistake that has sunk real companies. The newer OWASP Top 10 for LLM Applications maps a parallel set of risks specific to AI systems: prompt injection, where malicious input manipulates a model into ignoring its actual instructions; insecure output handling, where a model's output is trusted and executed without the same scrutiny you'd apply to any other untrusted input; excessive agency, where an AI agent is granted more autonomous action than a task actually requires, which is precisely what went wrong in both incidents from Chapter 8. Holding these two lists side by side is the point. A system built with AI assistance has to defend against both sets simultaneously, not swap one for the other.

Before any of those specific defenses, it's worth naming the two frameworks security engineering actually organizes itself around, the ones a cybersecurity course teaches in its first week and this book has been quietly building toward since Chapter 1 without naming outright. The CIA triad, confidentiality, integrity, and availability, has nothing to do with the intelligence agency, and it's the actual shape every security decision in this chapter maps onto. Confidentiality means only the people and systems authorized to see a given piece of data can actually see it, the job encryption and access control do. Integrity means data hasn't been altered, accidentally or maliciously, in a way nobody sanctioned, the exact property a parameterized query protects and a string-concatenated one doesn't. Availability means the system actually stays reachable for legitimate use, which is precisely what rate limiting and DDoS protection exist to defend, since a system an attacker has knocked offline is exactly as broken as one they've stolen data from, just louder about it. AAA, authentication, authorization, and accounting, is the second framework, and it's worth holding separate from CIA rather than folding the two together, because AAA is about people and systems acting on your data, not the data's own properties. Authentication answers who you actually are, the exact question the mechanism table below walks through in full. Authorization answers what you're actually allowed to do now that you're recognized, the specific concept behind "broken access control" in the OWASP list above and the entire permission-scoping argument Chapter 17 builds out at agent scale. Accounting answers what actually happened, after the fact, provably, the audit-log and decision-log discipline Chapter 23 and Chapter 25 both return to. A system can authenticate perfectly and still fail if it never checks authorization, and it can get both right and still leave you unable to answer "what did this account actually do at 3 a.m." six months later because nothing was ever logged. All three of AAA's pieces have to hold, the same way all three of CIA's do, and every specific defense the rest of this chapter walks through is one or more of these six words, made concrete.

"Broken authentication" is worth pausing on specifically, because an AI agent asked to "add login" will confidently pick one of several genuinely different mechanisms without ever telling you it made a choice, and the wrong one for your actual situation is a real, recurring source of the exposure this chapter is about. The table below is the decision an agent is skipping past.

**TABLE 10.1: Authentication Mechanisms**

| Mechanism | Function | Tradeoff |
|---|---|---|
| Session | Server creates a session on login, stores it server-side, returns a session ID via cookie. Stateful, the server stores the session | Best for traditional web apps with a single backend, high-security workflows. Doesn't scale across services without a shared session store; harder for mobile apps and single-page apps |
| JWT | Server signs a token carrying its own claims (user, expiry, scope); client sends it on every request. Stateless, the server only verifies the signature | Best for microservices, single-page apps, mobile apps, API gateways. Hard to revoke before its stated expiry; payload is visible, not encrypted, by default; a stolen token is a real, live risk until it expires |
| OAuth 2.0 | A user grants a third-party app limited access via a dedicated authorization server. Mixed, short-lived access tokens plus longer-lived refresh tokens | Best for third-party authorization, "log in with Google" or "connect your GitHub account." More complex to implement correctly; several distinct flows (authorization code, PKCE, client credentials, device) to choose between |
| API key | A static, long-lived secret tied to a specific service or developer account. Stateful, the server stores the key and its permissions | Best for server-to-server APIs, developer SDKs, internal services. No built-in user identity, no expiry by default; a leaked key is dangerous for exactly as long as nobody notices it's leaked |

Session and API-key auth are both specified informally by convention rather than a single standard; JWT and OAuth 2.0 are both formal, versioned specifications (RFC 7519 and RFC 6749 respectively) worth reading directly rather than trusting a framework's default configuration to have implemented every detail correctly.

The scale of the problem shows up clearly in the work of Fu, Liang, Tahir et al. (2023). In an empirical study of Copilot-generated code pulled directly from real GitHub projects, they found that 35.8 percent of the snippets they analyzed carried a genuine security weakness, essentially regardless of which programming language was involved, and that a subset of those weaknesses were hard-coded credentials the researchers could actually extract as valid, working secrets straight out of the model's suggestions. This is the mechanistic reason Chapter 8's Enrichlead and Supabase-key incidents happened at the scale they did: it is not a rare, unlucky failure mode, it's present in over a third of AI-suggested code in the wild.

Seeing an actual vulnerable-and-patched pair matters more than naming a vulnerability abstractly, so here is one, in miniature. A vulnerable version of a database query built with plain string concatenation, `query = "SELECT * FROM users WHERE username = '" + username + "'"`, lets an attacker supply a username like `' OR '1'='1` and retrieve every row in the table, a classic SQL injection, still shockingly common in AI-generated code that wasn't specifically reviewed for it. The patched version uses a parameterized query instead, `cursor.execute("SELECT * FROM users WHERE username = %s", (username,))`, where the database driver itself keeps user input and query structure strictly separate, so no string an attacker supplies can ever be interpreted as part of the query. The fix is not more code. It's the same intent, expressed in a way that closes the specific hole. Le, Alimadadi, and Ko (2024), studying LLM-based vulnerability repair specifically in JavaScript, found that models can genuinely find and fix real vulnerabilities like this one, but that their accuracy depends heavily on how much relevant context the prompt actually supplies, which is one more concrete argument, on top of everything Part III will say about prompting, for giving an AI agent the full picture rather than a vague one-line request.

> "He who defends everything defends nothing." - Attributed to Frederick the Great

A solo developer, or a small team without a dedicated security engineer, can still put real, automated checks in place rather than relying purely on vigilance. Static Application Security Testing, SAST, scans your source code itself for known-risky patterns before it ever runs, catching the string-concatenated query above without needing to execute anything. Dynamic Application Security Testing, DAST, instead probes a running version of your application from the outside, the way an actual attacker would, looking for what a static scan can't see because it only exists once the system is live. Neither requires an enterprise budget. Tools exist that plug directly into the same CI pipeline this book asks you to build in Chapter 11's GitOps section, running automatically on every pull request rather than depending on someone remembering to run a scan manually before a release.

Linting deserves a place in this same pipeline, not as a separate, lower-stakes concern. A linter (`ruff` or `flake8` for Python, `eslint` for JavaScript) catches a real, if less dramatic, category of problem: unused variables that suggest incomplete logic, inconsistent formatting that makes real bugs harder to spot by eye, and a number of genuinely risky patterns (a bare `except:` that silently swallows every error, a mutable default argument that leaks state between calls) that look like style complaints but are actually correctness issues wearing a style complaint's clothing. Running a linter automatically on every commit, not occasionally by hand, is table stakes for the same reason automated security scanning is.

A few specific defenses round out this chapter's checklist, each worth knowing concretely rather than by name alone. Encryption, at the level this book actually needs, means two distinct things: encryption in transit, HTTPS via TLS, ensuring anything traveling between a client and your server can't be read or altered in the middle, and encryption at rest, ensuring sensitive data sitting in your database or storage is unreadable even if someone gains direct access to the underlying disk. Both are largely solved problems today, a certificate from Let's Encrypt for the first, a database or disk-level encryption flag for the second, and the mistake worth avoiding is assuming one substitutes for the other.

Where all of that actually comes from is its own deep field, and not a settled one. Rahim published real research on it himself, as an undergraduate at Bahria University, making the case for elliptic-curve cryptography over RSA on exactly the grounds that matter for a constrained device: a 163-bit ECC key holds up against a 1024-bit RSA key while costing a fraction of the processing power, which is why ECC ended up winning on mobile devices and wireless sensor networks where RSA's overhead was never going to fit. His own proposed extension went further than restating the standard case, a time-based finite-state-machine approach to selecting the prime and generating session keys, aimed specifically at image encryption, an application area he flagged in that paper as still wide open. He later spent real career years on the kernel side of Linux, among several other things, and I mention all of it here for one reason: encryption is not a switch you turn on. It is an active field somebody still has to keep pushing on.

Rate limiting caps how many requests a single client can make in a given window, the specific defense that was entirely absent from the Enrichlead incident in Chapter 8, and it's usually a few lines of middleware (a library like `flask-limiter` or an API gateway's built-in feature) rather than something you build from scratch, though it's worth knowing there's more than one real algorithm behind that middleware, each with a genuinely different tradeoff:

> **PIT STOP:** pick any endpoint you have written that talks to a database and ask one question of it: what happens if somebody calls this ten thousand times in a minute. If you do not know, you have not shipped a feature, you have shipped an invitation.

**TABLE 10.2: Rate-Limiting Algorithms**

| Algorithm | Function |
|---|---|
| Fixed window counter | Counts requests in a fixed time block (e.g. per minute), resets to zero at the boundary. Allows a burst right at the boundary, up to double the intended rate across two adjacent windows |
| Sliding window log | Stores a timestamp for every request, counts how many fall in the trailing window. Accurate, but memory cost grows with request volume |
| Sliding window counter | Approximates the sliding log using two fixed windows and a weighted average. Good accuracy-to-memory tradeoff, the common default in real systems |
| Token bucket | Tokens refill at a steady rate; a request consumes one, and none are left means no request. Allows controlled bursts up to the bucket's size, smooths traffic without a hard cliff |
| Leaky bucket | Requests queue and are processed at a fixed, steady rate regardless of arrival pattern. Smooths bursts completely but adds latency to requests waiting in the queue |
| Concurrency limiter | Caps how many requests can be in flight at once, rather than how many arrive per window. Protects a resource with a hard concurrency ceiling (a database connection pool) rather than a time-based limit |

None of these needs to be built from scratch either, most rate-limiting libraries let you pick the algorithm as a configuration option, but picking one deliberately, based on whether bursts are acceptable or dangerous for the specific endpoint you're protecting, is the difference between rate limiting that actually holds under a real attack and rate limiting that only looks like it does in a demo. DDoS protection at the scale this book's reader typically operates at means putting a service like Cloudflare in front of your application, the same recommendation Chapter 5 made for hosting generally, absorbing volumetric attacks before they ever reach your own small server. And Cross-Site Scripting (XSS) defense means never rendering user-supplied content directly as HTML without escaping it first, most modern frontend frameworks (React among them) escape by default, which is a real, concrete reason to be suspicious of any AI-generated code that reaches for `dangerouslySetInnerHTML` or an equivalent raw-HTML-injection escape hatch without a very good, explicitly stated reason.

Everything this chapter has covered so far assumes the application layer; it's worth naming, briefly, that the Linux host underneath it has its own real, named tooling for exactly this kind of defense, since a perfectly patched application still sits on a server whose own hardening is a separate, easy-to-forget layer. A firewall (`ufw`, `firewalld`, or `nftables` directly) controls what network traffic reaches the machine at all, the first and cheapest line of defense. Sandboxing tools (`Firejail`, `Landlock`, `seccomp`) constrain what a specific process can actually do even if it's compromised, restricting its filesystem view and syscall surface rather than trusting the process to behave. And intrusion detection tools (`Snort`, `Suricata`) watch network traffic for known attack patterns rather than waiting for a breach to surface some other way. None of these replace the application-layer discipline this chapter has spent most of its pages on. They're the layer underneath it, the same "know your own system" argument Chapter 1 opened this book with, applied specifically to security rather than general competence.

The same instinct that builds a sandbox for one process scales up into an entire training ground for a security team, which is exactly the kind of infrastructure Rahim was building in the later part of his own career: automated, infrastructure-as-code deployment of virtual machines and containers with deliberately configurable vulnerabilities baked in, a full cyber range a team of investigators could actually attack and defend inside without touching anything real, and the same underlying discipline that had him advising law enforcement on digital forensics, teaching investigators how to read what a compromised system actually left behind rather than only how to keep it from being compromised in the first place. Building your own miniature version of that, a deliberately vulnerable container you attack, break into, and then patch yourself, is one of the fastest ways to actually understand a vulnerability class rather than just recognize its name on a checklist.

Access control and secret management deserve one more concrete pass beyond "rotate your keys." Passbolt is an open-source password manager built specifically for teams, giving you shared, permissioned access to credentials without emailing a password around or storing it in a shared spreadsheet. HashiCorp Vault goes further for infrastructure-heavy teams, managing secrets centrally, issuing short-lived, automatically-expiring credentials on demand rather than long-lived static ones, which is the rotation principle from this chapter's title implemented as actual infrastructure rather than a manual habit. And GitHub's own Secrets feature, built into every repository, lets a CI pipeline reference a credential without it ever appearing in a workflow file or a log, the minimum viable version of "no secrets in git" for a team not yet ready to run Vault. Which of these three you need scales with team size: Passbolt for a small team sharing a manageable number of credentials, Vault once infrastructure and credential count both grow past what a shared vault can track by hand, and GitHub Secrets as the baseline every project should have regardless of the other two.

Which brings the chapter back to its title. Short-lived credentials, secrets rotated on a schedule rather than left static for years, and tokens that expire on purpose are good security hygiene for a reason that's easy to forget once a system has been running quietly for a while: none of them matter if nothing sensitive is sitting around long enough, unrotated and unexpiring, to be worth stealing in the first place. The Cursor incident in Chapter 8 turned on exactly this failure, a token whose permissions and lifetime both extended well past what its actual purpose required. A credential that self-destructs on schedule is not a paranoid inconvenience. It's the difference between a leak that costs you nothing and a leak that costs you everything.

---

## DRILL

**Objective:** Respond to the kind of brief Chapter 8's Enrichlead developer wishes he'd hired someone for beforehand, "our indie app just launched, harden it before it gets found," running the full checklist rather than patching one issue in isolation.

**Manual Drive:** Build (or take an existing) small app with at least three deliberate weaknesses from this chapter's checklist: an injection-vulnerable query, no rate limiting on a sensitive endpoint, and one plaintext secret sitting in a config file. Working through them in the order a real attacker would actually find them (the exposed secret first, then the unprotected endpoint, then the injection point), patch each one properly, parameterization for the query, real rate-limiting middleware for the endpoint, secret moved to an environment variable or a manager per this chapter's Passbolt/Vault/GitHub Secrets guidance, and demonstrate, for each, that the original exploit no longer works.

**Verification:** Confirm every patched version still behaves correctly for legitimate input and legitimate usage volume, not just that each exploit fails, since a fix that breaks normal usage isn't actually a fix.

**Auto Cruise:** Ask an AI agent to find all three vulnerabilities in your original, unpatched code without telling it what to look for, then ask it to patch them. Compare its patches against yours, and separately, set up a free or open-source SAST tool against a real repository you have access to and review what it flags.

**Stretch:** Audit one real project's secrets management: are any credentials long-lived, unrotated, or broader in scope than the task that uses them actually needs? Write a short remediation plan, even if you don't execute it, that would shorten every credential's effective lifetime.

---

## NOTES

1. Le, Alimadadi, Ko (2024), "A Study of Vulnerability Repair in JavaScript Programs with Large Language Models," ACM, DOI: 10.1145/3589335.3651463.
2. Fu, Liang, Tahir et al. (2023), "Security Weaknesses of Copilot-Generated Code in GitHub Projects: An Empirical Study," arXiv:2310.02059 (also ACM TOSEM, 2025).
3. Jones, Bradley & Sakimura (2015), "JSON Web Token (JWT)," IETF RFC 7519.
4. Hardt, ed. (2012), "The OAuth 2.0 Authorization Framework," IETF RFC 6749.
5. "He who defends everything defends nothing," widely attributed to Frederick the Great across military-strategy and cybersecurity-prioritization literature, but with no reliably documented primary source; treated here as folklore with a real point, not a sourced historical quote.
6. Ali, R. (2008), "Elliptic Curve Cryptography: A New Way for Encryption," *2008 International Symposium on Biometrics and Security Technologies (ISBAST)*, IEEE, DOI: 10.1109/ISBAST.2008.4547662.
7. The self-destructing-briefing line is a franchise signature rather than a single fixed quotation. The original television series (1966-1973) used "This tape will self-destruct in five seconds"; the film series substitutes "message" and varies the interval.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 11: The Room of Requirement

**Gist:**

- *A universal directory layout, a named anti-pattern gallery, and one root README, no exceptions, make a project legible to a stranger in under a minute.*
- *Django, Flask, Angular, and React are four different names for the same underlying grammar, the same lesson a ship's rigidly standardized log already teaches: shared structure is what lets a stranger operate competently on day one.*
- *GitOps means git is the source of truth: declarative over imperative, a real branching model, and validation gates before anything merges.*
- *No secrets in git, ever, and no imperative fixes applied outside the same review process as everything else.*

> "It's also known as the Come-and-Go Room. The Room of Requirement only appears when a person has real need of it, and is always equipped for the seeker's needs." - Dobby, Harry Potter and the Order of the Phoenix

Hogwarts's Room of Requirement becomes whatever the person entering it actually needs, but only because it's still, underneath the magic, organized: it doesn't hand Harry a random pile of everything Hogwarts has ever owned and expect him to dig through it. A well-structured codebase is trying for the same thing. Anyone, human or AI agent, who walks in should be able to find what they actually need without excavating.

### Where Everything Lives

A universal base layout gets you most of the way there for almost any project: `src/` for the actual application code, `tests/` for everything that verifies it, `docs/` for anything that needs explaining beyond what the code itself makes obvious, `config/` for settings that vary between environments, `scripts/` for one-off or repeated operational tasks, `assets/` for static files, `build/` for generated output that should never be edited by hand, and exactly one `README.md`, at the root, and nowhere else. That last rule is worth stating as a rule rather than a suggestion: every other document gets a specific, descriptive name, `architecture.md`, `changelog.md`, `deployment-guide.md`, never a second `README.md` buried three folders deep pretending to be authoritative about something the root README already claims to cover.

The shape shifts a little by project type, and it's worth seeing two real variants side by side rather than assuming one layout fits everything. A plain Python package puts its actual importable code under a package-named directory inside `src/`, keeps `tests/` mirroring that same structure one-to-one, and tracks dependencies in a `pyproject.toml` rather than scattering version pins across multiple files. A Node or JavaScript app follows a similar spine but organizes `src/` by feature or by layer depending on the project's size, and leans on `package.json` the same way Python leans on `pyproject.toml`. A GenAI-specific project, the kind this book will have you building from Part IV onward, needs a few additions the general pattern doesn't anticipate on its own: `config/prompt_templates.yaml` for prompts kept out of application code so they can be versioned and reviewed independently, `src/llm/` holding a client module per provider so swapping models doesn't mean rewriting call sites throughout the codebase, and `src/utils/token_counter.py` and `src/utils/cache.py`, small but genuinely load-bearing utilities once you're paying per token and calling the same prompts repeatedly. A larger agent project, one with real orchestration logic rather than a handful of API calls, often earns a stricter variant of this same idea: a `domain/` layer holding the actual agent logic with no framework or infrastructure code in it, an `application/` layer coordinating that domain logic into usable workflows, and an `infrastructure/` layer holding everything that talks to the outside world, model providers, databases, tool integrations, kept separate so any one of them can be swapped without the other two noticing. This is Chapter 9's separation of concerns applied specifically to agent code, not a new idea, just a familiar one showing up in a new place.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-11/directory-patterns.drawio.png)

**Figure 11-1: The Universal Directory Layout**

That diagram belongs exactly where this chapter's own layout puts it, under `docs/`, because some things genuinely are easier to show than to describe in three paragraphs of prose. Every diagram in this book was drawn in draw.io for one reason worth knowing: a `.drawio` file is plain XML, not a binary image, which means an agent can write one and you can read it as text before either of you ever looks at the rendered picture. Appendix E walks through what that actually looks like in practice, and Chapter 12 tells the story of what happened when a batch of these figures came back wrong.

> **PIT STOP:** open any `.drawio` file from this book's companion repository in a plain text editor (not draw.io itself), find one `<mxCell>` with a `value` you recognize from the rendered figure, and change its `fillColor` in the `style` string to a different hex color. Reopen it in draw.io, or re-export it, and confirm your text edit actually changed the rendered image, no GUI editing required.

It's worth seeing this pattern show up in tools you've actually heard of, side by side, rather than taking "every framework converges on the same underlying idea" on faith. Four genuinely popular, genuinely different frameworks, two backend, two frontend, all land on some version of the same universal layout this chapter just taught, with their own vocabulary layered on top of it.

**TABLE 11.1: One Layout, Four Names**

| Framework | Its term for it |
|---|---|
| Django | An "app," a self-contained module with its own `models.py`, `views.py`, `urls.py`, and `migrations/`. Maps to `src/` (the app itself), a built-in `tests/` convention per app, `config/` folded into the project's own `settings.py` |
| Flask | No imposed structure at all; a `routes/`, `models.py`, and `templates/` you organize yourself by convention. Maps to the universal layout applied by the developer's own discipline rather than the framework's, exactly Chapter 21's own choice and tradeoff |
| Angular | "Modules" and "components," each typically its own folder with a `.ts`, a `.html`, and a `.spec.ts` test file generated together by the Angular CLI. Maps to `src/app/` for the feature code, the `.spec.ts` convention doing `tests/`'s job, colocated with the code it tests rather than mirrored in a separate tree |
| React | No single imposed structure either, though most real projects converge on `src/components/`, `src/hooks/`, and `src/api/` by community convention. Maps to the same universal layout again, feature- or layer-organized depending on project size, exactly the pattern this chapter already named |

Four frameworks, four different names for the same handful of ideas, distinct branding sitting on top of one underlying grammar, the exact pattern Rahim used to point out about programming languages generally: learn the grammar once and the vocabulary differences stop being a real barrier.

Naming is worth being concrete about rather than vibes-based. Folders get lowercase names with hyphens, except Python packages, which use underscores because the language's import system requires it. Nothing is ever named `/misc`, `/helpers`, `/stuff`, or `/tmp` as a permanent home, since each of those names is really an admission that nobody decided where something actually belongs yet. Nesting stays to three or four levels at most; past that, you're usually looking at a structural problem, not a filing problem. And files that change together should live together, which sounds obvious stated plainly and is nonetheless the single most commonly violated rule in real codebases.

It's worth naming the anti-patterns directly, because recognizing them by silhouette is more useful than a rule you have to consciously recall every time. The God Directory is one folder holding a hundred-plus unrelated files, usually the result of nobody ever deciding on a subdivision and everyone defaulting to the path of least resistance. Scattered Concerns is the opposite failure, one logical feature spread across six unrelated directories with no obvious thread connecting them. Deep Nesting is exactly what it sounds like, and it's usually a sign that a flatter, feature-based structure was needed instead. And ambiguous names, `/stuff`, `/new_folder`, `/misc2` because `/misc` was already taken, are the fastest tell that a project has been growing without anyone deciding, on purpose, what its shape should be. Each of these has a one-line fix: split the God Directory by responsibility, consolidate Scattered Concerns under one feature folder, flatten Deep Nesting, and rename anything ambiguous the moment you notice it, not on some future cleanup day that never arrives.

> **PIT STOP:** open any real project you have access to and count the files in its largest single directory. If it's over twenty, name, in one sentence, which anti-pattern from this paragraph it actually is (a God Directory, Scattered Concerns, or something else), before reading any further.

Know when to actually act on this, rather than restructuring on a feeling. Refactor a directory's structure when it exceeds twenty files, when finding a specific file starts reliably taking more than a few seconds, or when two people are visibly colliding inside the same folder on unrelated work. Not before. Restructuring too early is its own kind of premature optimization, and Chapter 9's YAGNI argument applies here just as directly as it applied to architecture.

> "DONE." - The telegram announcing completion of the First Transcontinental Railroad, 1869

None of this stays legible without git discipline behind it, and this is where the chapter turns from filing cabinet to actual workflow. GitOps, treated properly, means git is the single source of truth for what your system should look like, not a loose record of what someone eventually got around to committing after the fact. Declarative over imperative: describe the desired state in version-controlled files, and let a deployment process reconcile reality to match, rather than SSHing into a server and running `kubectl apply` or hand-editing a config file directly on a machine that git has no record of. A real branching model keeps this honest: `feature/*` branches for individual work, merged into `dev` for integration, and `dev` merged into `main` only once it's actually ready, with direct pushes to `main` prohibited outright, no exceptions for "just this once." A pull request needs to actually say something, what changed, why, what the expected impact is, and what the rollback plan looks like if it goes wrong, not just a diff and a one-word title. And before anything merges, it passes real validation gates: linting, schema checks, automated secret scanning, and the tests Chapter 18 will have you writing in depth. Commit messages follow a real, minimal convention, `feat:` for a new capability, `fix:` for a correction, `docs:` for documentation, `refactor:` for a change that alters structure without changing behavior, small enough to actually use consistently and useful enough that a changelog can be generated straight from your commit history rather than written by hand after the fact.

"Declarative over invisible manual steps" has a name you'll see sitting right there in your own repository the moment a project actually automates this: a `deploy.yaml` file, usually living under `.github/workflows/` for a project hosted on GitHub, is the plain-text, version-controlled description of everything that used to be a person SSHing into a server and remembering the right sequence of commands. It reads, structurally, as three nested layers: a trigger (`on: push` to a specific branch, or `on: pull_request`, deciding when the whole thing runs at all), one or more jobs (a named unit of work, `build`, `test`, `deploy`, each of which can depend on another finishing first), and, inside each job, a linear list of steps, individual commands or reusable actions run in order, checkout the code, install dependencies, run the test suite, build a container image, push it, deploy it. None of that is exotic once you've read one end to end, and that's precisely the point worth internalizing: an AI agent can absolutely write a working `deploy.yaml` for you, often faster and with fewer typos than you'd manage by hand, but you still need to be able to read what it wrote, trigger by trigger and step by step, well enough to say with confidence what will actually happen the next time someone pushes to `main`, rather than approving a pipeline you can't personally explain. Chapter 24 picks this up in full depth, with a real, working pipeline you'll actually run.

A `publish.yaml` is the same underlying shape, aimed at a different destination: not deploying a running application, but pushing a Python package to PyPI so anyone can `pip install` it. Its steps build the package first, `python -m build`, which produces a source distribution and a wheel from your `pyproject.toml`, then upload both with `twine upload dist/*`, authenticated against PyPI with a scoped API token stored as a repository secret, never a personal password typed into a config file. The trigger is usually different too, often `on: push: tags` rather than every push to `main`, so a publish only fires when you deliberately cut a new version by tagging it, `v1.2.0`, matching the semantic-versioning convention (major.minor.patch) that tells anyone depending on your package whether upgrading is safe. Knowing when to actually go to the trouble of making something a published library, versioned, documented, tested independently of whatever application first needed it, rather than just a module living inside one project, comes down to one honest question: will more than one codebase, yours or someone else's, need this same piece of logic. If the answer is genuinely yes, a real published package, with its own semver history and its own test suite, is worth building. If the answer is "maybe someday," it isn't yet, and building the publish pipeline before you have a second consumer is the same YAGNI mistake Chapter 9 already warned against, aimed here at packaging instead of architecture.

One rule needs to be stated as absolute rather than a best practice, because AI agents will violate it constantly the moment nobody has told them otherwise: no secrets in git, ever, not in application code, not in a comment, not in a documentation example meant to be illustrative, not in a config file committed "temporarily." And no imperative fixes applied outside the same review process as everything else, a manual console edit or a direct `kubectl apply` on a live system undoes the entire point of treating git as ground truth, because now reality and the repository disagree, and the next person, or the next AI agent, reading that repository will be reasoning from a lie.

I watched this same discipline enforced somewhere with far higher stakes than a codebase before I ever wrote a line of production code. A ship's log, and the standing organizational manuals underneath it, safety organization, watch bills, casualty procedures, are written in a specific, rigid format on purpose, and a sailor doesn't get to deviate from that format because their own phrasing felt clearer to them personally. The entire value of the format is that anyone qualified, on any ship in the fleet, can open that log or that manual and understand exactly what happened, or exactly what to do, without first learning that particular sailor's personal shorthand. A codebase that follows this chapter's discipline is doing precisely the same thing: it's not decoration, it's the reason a stranger, or an AI agent meeting the project for the first time, can actually operate inside it competently on day one instead of needing a guided tour first.

There's an old story about a tower built to reach heaven, and a language confused into mutual unintelligibility specifically to stop it, so that a people who'd been building as one could no longer coordinate at all. It's tempting to read that story as being about punishment, but read it as an engineering story instead and it's really about coordination collapsing the instant a shared standard disappears. Software has been quietly re-building the tower ever since, one shared convention at a time: a universal directory layout every framework in the table above converges on despite branding itself differently, a commit-message convention read the same way by a human and a changelog generator alike, a `README.md` every stranger knows to open first because everyone agreed, as a field, that it goes at the root and nowhere else. None of it is mandated by any authority the way a single confused language once was un-mandated. It's mandated by the same practical fact the ship's log already taught: coordination among people, or agents, who don't already share a mind requires a shared structure, freely adopted, precisely because nothing else scales.

---

## DRILL

**Objective:** Take on the kind of brief a freelance developer actually gets handed, "clean up and take over this inherited codebase," and do the full job: audit, restructure, and put real git discipline in place, not just one of the three.

**Manual Drive:** Find or deliberately build a messy sample project with at least two of this chapter's anti-patterns present (a God Directory, scattered concerns, ambiguous names, a wandering README or two). Treat it exactly like a real freelance engagement: first write a short audit note, as if for a client, listing every structural problem you found and why each one will cost them time later. Then do the actual restructuring against the universal layout. Then set up branch protection on `main` requiring pull requests, and write a PR template file that forces every future PR to state what changed, why, expected impact, and a rollback plan. Finally, write the one-paragraph handoff note you'd actually send a client explaining what changed and why it's safe to keep building on.

**Verification:** Have someone else, or a fresh AI agent with no prior context on the project, navigate the restructured repository and locate three specific things (a config file, the test suite, the deployment script) using only the folder names, with no guidance from you. Time how long it takes compared to the original structure.

**Auto Cruise:** Ask an AI agent to propose a directory restructuring for the same messy project before you do it yourself, then compare its proposal against your own restructuring, and specifically check whether it respected the one-README-per-project rule.

**Stretch:** Add a secret-scanning step to your project's CI pipeline, commit a deliberately fake credential to a feature branch to confirm the scan actually catches it before merge, then remove the fake credential and confirm the pipeline passes cleanly.

---

## NOTES

1. The single-word telegram "DONE" announced completion of the First Transcontinental Railroad at Promontory Summit, Utah, on May 10, 1869, the moment crews building from opposite ends of the continent finally met; see Ambrose, S. E. (2000), *Nothing Like It in the World: The Men Who Built the Transcontinental Railroad, 1863-69*, Simon & Schuster.
2. Rowling, J. K. (2003). *Harry Potter and the Order of the Phoenix*. Bloomsbury. The Come and Go Room is explained to Harry by Dobby, not by Hermione, a detail worth getting right since the room's whole point is that it answers a need rather than a request.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 12: The Pensieve

**Gist:**

- *Four file types run an agentic harness: the rule file, MEMORY.md, CONTEXT.md/INDEX.md, and the workflow-versus-skill distinction, each with a real worked example.*
- *Rahim's own CodeGuardian project is the most rigorous real example of rule files enforcing what an agent must never do, not just establishing identity.*
- *Context engineering, named directly here, is deciding what an agent should know, when, and how much, instead of dumping a whole codebase into a prompt. Coding agents default to shallow grep/glob search; forcing a genuine deep read is the same rule-file discipline as everything else in this chapter.*
- *Showing an agent a real worked example beats describing what you want in adjectives, and the correction that actually compounds is asking it to write the fixed standard back into its own rule file, not just patch the one output sitting in front of you.*

> "I sometimes find that I simply have too many thoughts and memories crammed into my mind. At these times, I use the Pensieve. One simply siphons the excess thoughts from one's mind, pours them into the basin, and examines them at one's leisure." - Albus Dumbledore, Harry Potter and the Goblet of Fire

A pensieve holds memories outside a mind so they can be revisited later, exactly as they happened, by anyone who needs to see them, not just the person who lived through them originally. That is precisely what good project documentation is trying to do, and it's worth taking the analogy seriously rather than treating it as decoration, because most developers, and most AI coding agents left to their own devices, treat documentation as an afterthought instead of the actual memory the rest of the system depends on.

### Write It Down

There are four distinct kinds of file this chapter is going to teach, each with a real, worked example rather than a one-line description, because the vocabulary itself matters, especially once you're working with an AI agent that reads project files as its entire understanding of the world it's operating in. A rule file, whether it's named `CLAUDE.md`, `AGENTS.md`, or lives as a `.cursor/rules` entry, is the project's standing identity and set of instructions, read automatically at the start of every session so a human never has to re-explain, from scratch, what the project is, how it's structured, and what conventions it follows. `MEMORY.md` is different in kind, not degree: it holds what should persist across sessions specifically, decisions that were made and why, lessons that were learned the hard way, the kind of thing that would otherwise get silently rediscovered, at real cost, every single time someone, human or AI, starts fresh without it. `CONTEXT.md` or `INDEX.md` is narrower still, and deliberately short: what's true right now, the current task, the current state, and pointers toward where the actual detail lives, kept brief specifically so it stays something people, and agents, actually read rather than skip. And a workflow is different again from a skill: a workflow is a multi-step, repeatable procedure an agent can run start to finish, the kind of thing this book's own writing process leans on constantly, while a skill is a single, packaged, reusable capability. Conflating the two is exactly how projects end up either drowning in one unmaintainable mega-prompt trying to do everything, or scattered across a hundred disconnected one-off snippets that nobody remembers exist.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-12/four-file-types.drawio.png)

**Figure 12-1: The Four Session-Start Files**

I maintain this same rule-file content, in parallel, across several different harnesses on my own projects, `.claude/rules`, `.cursor/rules`, `.devin/rules`, `.aiassistant/rules`, not because I enjoy the duplication, but because the discipline underneath it is portable across whichever specific tool I, or a client, or a collaborator, happens to be using that week. Chapter 19 makes this same point at greater length once you've actually compared multiple coding agents side by side; the version that matters here is simpler: write the rule file once, well, and expect to maintain equivalent copies for whatever tools your actual workflow touches, rather than assuming your investment is locked to one vendor's specific syntax.

> **PIT STOP:** open a project you are working on right now and write its CONTEXT.md in under ten lines: what is true today, what the current task is, and where the real detail lives. Ten lines is the constraint that matters. A CONTEXT.md nobody reads is worse than not having one.

Rahim's own fingerprints are on the most rigorous real example of this discipline I know of, and it deserves telling properly rather than as a passing credit. CodeGuardian, our implementation of rule files applied specifically to AI-powered security code review, was Rahim's idea, built out as a genuine three-tier rulefile hierarchy: a foundational layer of eighteen documents and well over three thousand lines establishing baseline security conventions, a targeted layer of specific, named vulnerability rules, and a top layer of comprehensive detection rules tuned to catch real, specific classes of mistake, a hardcoded `DB_PASSWORD` string turned into a proper `os.getenv` call being the small, representative example. The deeper idea underneath CodeGuardian is worth carrying forward explicitly: a rule file isn't only useful for telling an agent what a project is. It's just as useful for telling an agent what NOT to do, with enough specificity that "don't hardcode secrets" becomes an actual enforceable check rather than good advice nobody's checking. A related pattern from the same lineage, an agentic architecture that routes different kinds of data to different databases via small, specialized models, uses strict rule files for exactly the reason Chapter 17 argues guardrails matter: preventing an agent from inventing a plausible-sounding justification for a decision, or letting a schema quietly drift out from under a rule nobody was enforcing.

Worth being precise about the vocabulary Rahim's own example forces into the open too, since it splits usefully into three distinct kinds of artifact that this chapter's four-file model can be mapped onto directly: an identity file (this book's rule file) establishing a project's persona and standing context, a skill file, a reusable, parameterized task template with named inputs, steps, and constraints, distinct from a rule file because it describes how to do one repeatable thing well, and a rule file in the narrower, CodeGuardian sense, an invariant policy, ideally severity-graded (a real project might tag its rules `RULE-SEC-001` and up), that must never be violated regardless of the specific task at hand. Three real anti-patterns are worth naming here directly, because they're exactly the failure modes a project drifts into without this discipline: Rule Explosion, so many overlapping rules that nobody, human or agent, can actually hold them all in mind at once; Vague Rules, a rule stated so generally ("write good code") that it can't actually be checked against; and No Enforcement, a rule that exists only as a suggestion in a document nobody's agent, or colleague, is actually required to follow.

The four files this chapter teaches are a practical simplification of a broader distinction worth knowing explicitly, since it clarifies why MEMORY.md and CONTEXT.md are genuinely different kinds of thing rather than two names for the same idea. Agentic systems generally distinguish working memory, a temporary scratchpad holding the current task's state, from long-term memory, which persists across sessions and itself splits into three recognizable types. Four more kinds of memory sit alongside those, and they earn a place in the table below because each one is a real design question you will eventually hit, even though none of them maps cleanly onto a file you can open:

**TABLE 12.1: Eight Types of Memory**

| Memory type | Equivalent |
|---|---|
| Working memory | Current task state, in-progress parameters, intermediate results. Equivalent: CONTEXT.md |
| Episodic (long-term) | Specific past events, interactions, decisions. Equivalent: MEMORY.md's dated decision log |
| Semantic (long-term) | General and domain knowledge accumulated over time. Equivalent: the rule file's standing conventions |
| Procedural (long-term) | Learned routines and repeatable decision workflows. Equivalent: a workflow or skill file |
| Knowledge memory | Access to external documents, policies, and enterprise data too large to hold in context. Equivalent: an MCP server or retrieval-augmented pipeline (Appendix C) |
| Shared memory | Common context, task state, and conventions visible to more than one agent at once. Equivalent: a shared MEMORY.md/CONTEXT.md read by every subagent in a pipeline (Chapter 20) |
| Parametric memory | Knowledge baked directly into the model's own weights during training, no retrieval step needed. Equivalent: the model itself, not a file; the reason it knows what a REST API is without being told, and the reason it won't know about a library released after its training cutoff |
| Prospective memory | Future intentions and scheduled goals the agent has committed to but not yet acted on. Equivalent: a pending-tasks list in CONTEXT.md, or a scheduled trigger like Chapter 7's cron job or a loop-engineering cycle |

Episodic memory's value isn't hypothetical, either, there's a real, well-cited academic result behind "an agent that remembers its own past failures does better than one that doesn't." Shinn, Cassano, Berman, Gopinath, Narasimhan, and Yao (2023) built exactly this: an agent that writes a short verbal self-reflection after each failed attempt, stores it, and consults it on the next try, no weight updates, no fine-tuning, just the same episodic-log discipline this chapter is teaching applied to the agent's own mistakes. On a coding benchmark, that one change took accuracy from 80 percent to 91 percent. MEMORY.md's dated decision log is doing, by hand, the same thing that result demonstrates automatically: a record of what went wrong and why is worth more than starting over each time with no memory of it.

That discipline doesn't have to wait for an agent to fail on its own before it's worth running, and the version you drive deliberately pays off just as much as the automatic one Shinn's team measured. The moment an agent hands you something that isn't what you wanted, a diagram with text too small to read, a function that technically compiles but ignores half your actual requirements, telling it "fix it" and nothing else leaves it guessing at what "right" even means, the exact vague-instruction problem Chapter 15 spends a whole chapter on. Showing it, instead of describing it, is what actually closes that gap: build one correct example yourself first, even a rough one, and hand it over as the thing to match rather than an adjective it has to interpret. Chapter 15 names this few-shot prompting when it's a single request, one or more worked examples shown before the model continues the pattern itself (Brown et al., 2020), and the same logic holds at the scale of an entire working session, not just one prompt: an agent that has actually seen what "correct" looks like stops guessing at it.

The half of this most people skip is the part that actually compounds. Once the agent has produced the corrected version, tell it directly to write what it just learned back into the standing rule file, not just fix the one thing sitting in front of you. I ran into this directly while building the figures for this book. A batch of diagrams came back with text too small to comfortably read, an edge routed straight through the middle of a box it was never connected to, and a panel with a slab of dead empty space nobody had bothered to fill. Fixing each one by hand would have solved that one diagram and nothing else. What actually mattered was walking through the first few fixes deliberately, showing the agent exactly what "legible" and "structurally sound" meant against a rendered example, and then telling it to write the standard back into its own rule file: a font-size floor, a rule against any edge crossing a box it wasn't connected to, a requirement to actually render every diagram and look at it before calling the work done. Every diagram fixed after that point started from the corrected standard instead of repeating the same mistake, and every diagram built from that point forward inherited it for free.

That's not a coincidence, and it isn't specific to diagrams either. Wang, Xie, Jiang, Mandlekar, Xiao, Zhu, Fan, and Anandkumar (2023) built an agent, Voyager, that plays Minecraft by keeping an ever-growing library of its own verified, working code: every time it solves a problem successfully, it writes that solution down as a reusable skill it can retrieve and build on the next time a similar problem comes up, rather than solving the same thing from scratch again. Their agent unlocked new in-game capabilities up to fifteen times faster than the prior best system, specifically because success got written down instead of evaporating the moment the task ended. A rule file updated after every real correction is doing the same thing by hand, and it's worth exactly as much for the same reason: a lesson that only lives inside one conversation gets paid for again, in full, on the very next one.

Seeing the mapping laid out this way is useful for a concrete reason: CONTEXT.md's entire value comes from being cleared and rewritten, the working-memory scratchpad is supposed to empty out once a task finishes, while MEMORY.md's entire value comes from never being cleared, an episodic log that only grows. Confusing the two, letting CONTEXT.md accumulate like a history file, or treating MEMORY.md as disposable, undoes the reason this chapter split them apart in the first place. The last four rows are worth calling out separately, because none of them maps onto a single file the way the first four do. Knowledge memory is what a rule file and a MEMORY.md were never designed to hold, an entire codebase, a company's document store, a policy corpus, so it lives outside the context window entirely and gets pulled in on demand, which is exactly the problem Appendix C's retrieval-augmented pipeline exists to solve. Shared memory only becomes a real design question once more than one agent is running against the same project at once, one agent's CONTEXT.md update needs to be visible to the next agent in the pipeline, or two subagents working the same codebase in parallel will quietly step on each other's assumptions about what's already been decided. Parametric memory is the one you can't edit at all, everything the model absorbed into its own weights during training, which is why it knows what a REST API is without being told and why it will confidently invent an API for a library released after its cutoff. Knowing which of your agent's knowledge is parametric and which came from a file you wrote is the difference between fixing a wrong answer and arguing with one. Prospective memory is the quietest of the four and the one most projects never build: the agent's own record of what it intended to do next but hasn't done yet. A pending-tasks list at the bottom of CONTEXT.md is the cheapest possible version, and Chapter 7's cron job is the same idea wearing a scheduler.

Setting any of this up in a real project is a five-minute task worth walking through concretely rather than leaving as an abstract instruction. In your project's root, create `CLAUDE.md` (or the equivalent for whichever tool you're using) as a plain markdown file, and write, in your own words, what the project is, its directory structure, its conventions, and any hard rules (no secrets in git, always run tests before merging). Create `MEMORY.md` alongside it, and add an entry every time you make a decision worth remembering, in the simplest possible format, a date, what was decided, and why, appended to the end of the file rather than reorganized each time. Create `CONTEXT.md` last, and treat it differently from the other two: rewrite it, don't append to it, every time the project's current state changes, since its entire value is staying short and current rather than becoming a second history log. All three are just text files. There is no special tooling required to start; the discipline is in actually keeping them, not in the file format.

> "Let the word go forth from this time and place... that the torch has been passed to a new generation." - John F. Kennedy, Inaugural Address, January 20, 1961

A project that grows past that starting point tends to grow a `.claude/` directory (or its equivalent for another tool) alongside the root `CLAUDE.md`, and knowing what typically lives inside it turns an unfamiliar folder into a legible one the first time you meet it in someone else's repository: `settings.json` for permissions, tool access, and model selection; a `rules/` folder holding the rule file's content split into topic-scoped files, `code-style.md`, `testing.md`, rather than one growing monolith; a `commands/` folder defining custom, repeatable slash commands; a `skills/` folder, one subfolder per skill, each with its own `SKILL.md`; an `agents/` folder defining named, reusable subagents with their own scoped permissions; and a `hooks/` folder holding the deterministic scripts described above. None of this is mandatory to start, a single `CLAUDE.md` is a completely legitimate place to stop for a small project, but recognizing the fuller structure means you're never stuck guessing what an unfamiliar `.claude/` folder is for.

Before any of this documentation matters, though, your project's environment itself needs to be reproducible, or MEMORY.md's careful record of decisions will be undermined by a much dumber problem: two people, or you and an AI agent's own tool calls, running against different package versions and getting different results from what looks like the same code. A Python virtual environment (`python -m venv .venv`, then `source .venv/bin/activate`) isolates a project's installed packages from your system's global Python installation and from every other project on the same machine, and a `requirements.txt` or `pyproject.toml` records the exact versions that isolated environment should contain, so cloning the project and running one setup command reproduces the same environment reliably rather than "whatever happened to already be installed globally." Node projects solve the same problem with `node_modules` and a lockfile (`package-lock.json` or equivalent) doing the pinning instead. Skipping this step is a specific, common way "it works on my machine" becomes a real, wasted afternoon, for a human colleague and for an AI agent equally.

It's worth being precise about a few more terms this book has been using without formally defining, since they'll come up constantly from here forward. A harness, in the sense this book means it, is the whole surrounding system an AI model operates inside, the tool-calling interface, the permission model, the rule-file conventions, everything besides the model itself that determines what it can actually do and how. Two different harnesses running the identical underlying model can behave completely differently, because the harness, not just the model, determines what tools it has, what it's told about the project, and what guardrails constrain it. Loop engineering, a term that sounds more exotic than it is, refers to designing a repeatable, scheduled or triggered cycle of agent action, and it's worth being direct about this: at its simplest, a loop is conceptually no different from the cron job Chapter 7 already taught you, a defined trigger, a defined action, running repeatably, except the action here is an agent invocation rather than a shell script. An MCP server (Model Context Protocol) and a connector are both mechanisms for extending what an agent can reach without rewriting its core instructions every time, a database connector gives an agent a defined, safe way to query a specific database; an MCP server exposes a broader, standardized set of tools and resources an agent can discover and call, at a real, measurable token cost, since every schema an MCP server exposes gets loaded into context before the agent can use any of it, which is why a task a plain command-line call could do in a couple hundred tokens can cost tens of thousands the moment it's routed through an MCP server instead. Anthropic's own engineering write-up puts a number on that: one workflow that consumed roughly 150,000 tokens when every tool definition and intermediate result was pushed through the model dropped to about 2,000 tokens when the same MCP tools were exposed as code-level APIs the agent could read selectively instead, a reduction of nearly 99 percent for identical work. Appendix E treats the honest, skeptical version of this comparison in more depth: some of these are genuinely useful standards, and some are a real capability wrapped in more hype than the capability itself warrants.

The rule file, MEMORY.md, and CONTEXT.md aren't the only artifacts a real harness runs on, and two more are worth naming precisely because they extend the same workflow-versus-skill distinction already drawn above into machinery you'll actually configure. A hook is a deterministic, code-run trigger fired at a specific point in an agent's lifecycle, before a tool runs, after a tool runs, when a session starts, when a subagent finishes, and it exists specifically because some checks shouldn't be left to the model's judgment at all: auto-linting a file the moment it's written, blocking a destructive command like `rm -rf` outright before it executes, are things you want happening the same way every single time, not something you're hoping the model remembers to do. A subagent is a separate agent invocation with its own context window, its own tool permissions, and often its own model, delegated a scoped piece of work and returning only its result to the main agent rather than its full working process, which is exactly what keeps the main agent's own context from filling up with a subagent's intermediate exploration. Plugins are the distribution layer sitting on top of all of it, a packaged bundle of skills, agents, hooks, and commands installed as a unit, the same idea as a package manager applied to agent capability rather than code. None of these four, rule file, skill, hook, or subagent, replaces the others; a real project ends up using all four for different jobs, the rule file setting standing context, skills providing on-demand expertise, hooks enforcing what must never be skipped, and subagents delegating scoped work without polluting the main thread.

A handful of further harness-design patterns are worth naming directly, because once you've seen them named you'll recognize them in nearly every serious agentic tool rather than mistaking them for something tool-specific. Context-isolated subagents, the pattern just described, is one. Fork-join parallelism is another: a main agent forks a task into several subagents running concurrently, each read-only or scoped to its own slice of the problem, then joins their results back together once all of them finish, the same fork-join pattern that shows up in ordinary parallel programming, applied to agent work instead of threads. Progressive tool expansion grants an agent a narrow set of tools at first, read-only access to a small number of files, and only widens that access, adding write permissions, adding a remote connector, as the task's own scope justifies it, rather than handing over full access up front and hoping restraint happens on its own. And context compaction is the practical answer to a problem Chapter 16 already quantified: as a long-running session's context grows, a harness can periodically summarize and compress older turns rather than either truncating them outright or letting them silently balloon the bill on every subsequent turn. None of these four requires a specific vendor's tooling to use conceptually; they're worth recognizing as reusable ideas the same way the four file types earlier in this chapter are.

It's worth stepping back and asking a genuinely architectural question about all of this scaffolding: how much of it should there even be? Manus, one of the more closely watched production agent systems, has been rebuilt four times by its own team's account, and each rewrite removed complexity rather than adding it, stripping out crutches, custom tool wrappers, dedicated "management" subagents coordinating other subagents, that an earlier, weaker model genuinely needed and a newer, stronger one no longer does. That's worth holding as a real design principle rather than a one-off anecdote: harness thickness is a bet about how much you trust the underlying model to make good decisions on its own versus how much logic you encode explicitly around it, and as models improve, the correct amount of scaffolding tends to shrink, not grow. The construction-site version of this is worth keeping as a mental image because it's exactly right: scaffolding doesn't do the construction, the model does the actual work, but without scaffolding the model can't reach the upper floors of a genuinely hard task, and the scaffolding is supposed to come down once the building can stand on its own. A harness over-built for last year's model is not a safety margin. It's dead weight the next model release will make visible.

All four of these file types are, underneath their different names, exercises in the same discipline, and it's worth naming that discipline directly rather than letting the book use the term for another eight chapters without ever defining it: context engineering. Context engineering is the deliberate decision of what an agent should know, when it should know it, and how much of it is actually relevant, instead of the much lazier and far more common alternative, dumping an entire codebase into a prompt and hoping the model sorts out what matters on its own. A rule file, a memory file, a context file, and a workflow are four different answers to the same underlying question: what does this agent actually need in front of it right now to do good work, and what would just be noise.

This isn't a term this book invented, and it's worth knowing it has a real academic lineage rather than treating it as house jargon. Mei et al. (2025), in a survey spanning over a hundred and sixty pages and more than fourteen hundred cited works, formalize context engineering as the systematic optimization of everything fed to a model at inference time, context retrieval, context processing, and context management, treating retrieval-augmented generation, memory systems, and multi-agent coordination as different architectural expressions of the same underlying discipline this chapter has just walked you through with four concrete file types. Knowing that this is a genuinely active, well-studied field, not a book's private vocabulary, is itself useful the next time an AI vendor tries to sell you their particular version of it as a proprietary breakthrough.

Anthropic's own internal data-analytics agent is a real, published instance of that gap between having a capable model and actually engineering its context. Without a deliberate context layer, semantic definitions, table lineage, business context, and "how to analyze this" domain skills, feeding the model, the same underlying agent answered analytics questions correctly only 21 percent of the time. Adding that context layer, with no change to the model itself, took accuracy above 95 percent. That number is worth sitting with directly: the gap between a barely-usable agent and a reliable one was never the model. It was exactly the four-file discipline this chapter has been teaching, applied at production scale.

There's a specific, common failure this discipline exists to fix, and it's worth being blunt about it rather than assuming it away. Most agentic coding tools default, for good reason, to fast string and filename search, grep and glob, rather than actually reading a file end to end. That default is efficient, and it is also shallow, and shallow search produces shallow insight, confidently delivered. Real depth requires forcing a genuinely different pass, and the fix is the same rule-file discipline as everything else in this chapter: a rule file that explicitly instructs an agent to open every relevant source individually, read it thoroughly rather than pattern-match against it, and fill in a structured record, a summary, a note on methodology if it's a paper, an explicit relevance judgment, rather than answering a question once and moving straight on. This is not hypothetical for this book specifically. The literature catalogue behind this very manuscript, the one cataloguing the academic sources cited throughout, was built using exactly this technique, a rule file adapted from a real literature-review workflow I use on other projects, forcing deep, individual reads of thirteen separate sources rather than a single shallow pass across all of them at once. It is a real, running, inspectable example, not a hypothetical one, and Appendix E walks through the actual workflow in more depth.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-12/shallow-vs-deep-search.drawio.png)

**Figure 12-2: Shallow Search vs. Deep Read**

Writing documentation with this level of intention produces something a search engine's autocomplete never quite manages: docs that function as actual ground truth, for an AI assistant and for your own future self reading them six months from now with no memory of the decisions that produced them. Andrej Karpathy's own published "LLM wiki" idea takes this to its logical extreme for personal knowledge rather than a codebase: raw sources go into an immutable folder, an agent compiles them into a linked markdown wiki, and every future question gets answered by reading the compiled wiki directly rather than re-searching the raw sources each time, the same knowledge-memory-versus-working-memory split this chapter already draws, applied to a second brain instead of a project. His own framing of it is worth keeping exactly: he'd expected to need a proper retrieval pipeline, and instead found the model was "pretty good about auto-maintaining index files" once the wiki pattern gave it somewhere structured to write. And this pattern, rule file plus memory plus context plus workflow, is not a coding-only trick, however much this chapter has framed it that way so far. Appendix E demonstrates the exact same four-part pattern applied to legal work, a personal knowledge base, blog publishing, content operations, document generation, and research surveys, because the underlying discipline of deciding what an agent should know, and forcing it to actually engage with that material rather than skim it, turns out to be the same skill no matter what's being built.

---

## DRILL

**Objective:** Write a real rule file, a real MEMORY.md, and a real CONTEXT.md for an actual project, and test whether they change how an AI agent behaves on it.

**Manual Drive:** For a project you're actively working on, write a rule file covering its identity, structure, and conventions; a MEMORY.md capturing at least three real decisions you've made on the project and why; and a CONTEXT.md stating, in under ten lines, exactly what's true about the project's state right now. Keep CONTEXT.md genuinely short on purpose.

**Verification:** Have an AI agent with no prior exposure to the project read only these three files, then ask it to describe the project back to you. Check specifically whether its description reflects the decisions and reasoning in MEMORY.md, not just the surface structure it could have inferred from the code alone.

**Auto Cruise:** Ask the same agent to draft an initial version of all three files itself, from reading the codebase directly, before you show it your hand-written versions. Compare what it inferred against what you knew, and note anywhere its inference was wrong in a way your own memory file would have prevented.

**Stretch:** Write a short literature-review-style rule file instructing an agent to read a small set of source documents (even three or four articles) individually and thoroughly rather than search across them, producing a structured summary row for each. Compare the depth of its output against simply asking it the same question without that rule file in place.

---

## NOTES

1. Mei, L. et al. (2025), "A Survey of Context Engineering for Large Language Models," arXiv:2507.13334.
2. The agents.md/skillfile/rulefile taxonomy described here is my own, drawn from working practice rather than from a published standard. CodeGuardian was Rahim Ali's project and the credit for the idea is his; the public repository is at github.com/rahimali83/codeguardian (accessed 2026-08-07 15:20).
3. Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., and Yao, S. (2023), "Reflexion: Language Agents with Verbal Reinforcement Learning," *NeurIPS 2023*, arXiv:2303.11366.
4. Anthropic, "How Anthropic Enables Self-Service Data Analytics with Claude," claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude, 2026 (accessed 2026-08-07 15:20).
5. Karpathy, A., "llm-wiki," GitHub Gist, gist.github.com/karpathy/442a6bf555914893e9891c11519de94f, 2026 (accessed 2026-08-07 15:20).
6. Ji, Y. ("Peak"), "Context Engineering for AI Agents: Lessons from Building Manus," manus.im/blog, July 2025 (Manus rebuilt its own agent framework four times, each rewrite removing rather than adding complexity).
7. Brown, T. B., Mann, B., Ryder, N., et al. (2020), "Language Models are Few-Shot Learners," arXiv:2005.14165.
8. Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., and Anandkumar, A. (2023), "Voyager: An Open-Ended Embodied Agent with Large Language Models," arXiv:2305.16291.
9. Rowling, J. K. (2000). *Harry Potter and the Goblet of Fire*. Bloomsbury.
10. Kennedy, J. F. (1961). Inaugural Address, 20 January 1961. Transcript held by the John F. Kennedy Presidential Library and Museum, jfklibrary.org (accessed 2026-08-07 15:20).
11. Anthropic (2025, November). "Code execution with MCP: building more efficient agents." anthropic.com/engineering. A workflow consuming roughly 150,000 tokens with tool definitions and intermediate results passed through the model was re-implemented with code execution and filesystem-based MCP APIs at roughly 2,000 tokens, a 98.7 percent reduction (accessed 2026-08-07 17:10).




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# PART III: THE ORACLE

> "Know Thyself." - Gnothi Seauton, inscribed at the Temple of Apollo, Delphi

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/part-03/part-03-the-oracle-opener.png)

### How Large Language Models Think, and How to Speak to Them

You cannot use a tool well if you don't know how it works, and it's a genuinely strange gap that almost every prior outline for this book, and most books like it, skip straight past what a large language model actually is on the way to teaching you how to prompt one. This part fills that gap directly: what tokens, embeddings, and attention actually mean in plain language, what the current landscape of AI coding assistants looks like and how to evaluate a new one rather than memorize a snapshot that will be stale within a year, how to write a prompt with the same precision you'd want from any other instruction you were giving a capable but literal-minded collaborator, how to choose a model and understand what you're actually being billed for, and how to keep an agentic system inside guardrails it can't simply talk its way around.

None of this requires a mathematics background you don't already have. All of it requires taking the machine seriously enough to understand it, rather than either worshipping it or dismissing it, which is the same choice this book has been asking you to make about Linux since page one.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 13: Do You Dream?
![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-13/ch13-do-you-dream-opener.png)

**Gist:**

- *Tokens, embeddings, and attention explained in plain English, no linear algebra required, so "the model" stops being a mysterious black box.*
- *Hallucination has a mechanistic explanation: a model predicts the most plausible next token, and plausible and true quietly come apart on obscure or fast-changing facts.*
- *The computational graph (Karpathy's own teaching lineage) is deliberately distinguished from the knowledge graph in Chapter 20, one is computation, the other is meaning.*

> "The question of whether machines can think is about as relevant as the question of whether submarines can swim." - Edsger W. Dijkstra

Detective Del Spooner spends most of *I, Robot* distrusting Sonny for a reason he can rarely articulate cleanly: a machine that talks fluently and convincingly about its own reasoning still might not be doing what it appears to be doing underneath. That unease turns out to be exactly the right instinct to have about a large language model, and this chapter's entire purpose is to resolve it the way Spooner never quite gets to, with an actual mechanism instead of a hunch.

A language model doesn't read words the way you do. It reads tokens, chunks of text, sometimes a whole word, sometimes a fragment of one, each mapped to a number the model can do arithmetic on. Each token is converted into an embedding, a long list of numbers representing that token's meaning as a position in a very high-dimensional space, arranged so that tokens used in similar ways end up positioned near each other. "King" and "queen" sit closer to each other in that space than "king" and "banana" do, not because anyone hand-labeled that relationship, but because the model learned it from how those words actually get used across an enormous amount of text. Strip away everything else and what you have is a next-word predictor, and it is worth holding onto that plain description before the rest of this chapter makes the machinery sound cleverer than it is.

### Tokens, Attention, and How Machines Learn to (Sort of) Think

Attention is the mechanism that lets a model figure out which other tokens in a piece of text actually matter for understanding any given token, at every point in a sentence or a document. In the sentence "the trophy didn't fit in the suitcase because it was too big," working out what "it" refers to requires weighing the trophy against the suitcase and picking the more plausible referent. Attention is, mechanically, the model learning to do exactly that kind of weighing, for every token, in parallel, across the entire context it's been given, rather than reading left to right the way a person does.

The embedding paragraph above is, without needing to say so at the time, a live demonstration of an idea philosophers had already worked out well before anyone built a language model. Ludwig Wittgenstein's *Philosophical Investigations* argues that a word's meaning is not some private mental image attached to it, but the sum of how it's actually used, in practice, across real sentences and real contexts. "King" and "queen" sit close together in a model's embedding space for exactly the reason Wittgenstein would have predicted: not because the model was told what royalty means, but because it observed how those two words get used, and use is what meaning turns out to be, mechanically, when you have to build the concept out of nothing but text. Not every philosopher would let the model off that easily, though, and the pushback is worth taking seriously rather than settling the question too fast. John Searle's Chinese Room, a thought experiment from 1980, imagines a person who speaks no Chinese sitting in a sealed room with an enormous rulebook, matching incoming Chinese symbols to outgoing ones by pure syntax, well enough to convince a native speaker outside that something in the room understands Chinese, while the person inside understands nothing at all. Searle's actual claim is narrower than it sounds and worth stating precisely: correctly manipulating symbols according to rules, however fluently, is not the same thing as understanding what those symbols mean, and a system can pass every behavioral test for understanding while having none. Whether a large language model is Wittgenstein's use-built meaning or Searle's room with a very good rulebook is a live, genuinely unresolved argument, not one this book is going to settle in one chapter, and it's worth carrying both positions in your head at once rather than picking a side out of comfort. What isn't unresolved, and what actually matters for the rest of this book, is the practical consequence either way: a model that produces fluent, confident, structurally correct output tells you nothing on its own about whether the underlying claim is true, which is precisely why the next section of this chapter is about hallucination, not philosophy.

Training is where a model learns these patterns in the first place, adjusting billions of internal numbers, its parameters, across an enormous volume of text so that its predictions get progressively better at matching what actually comes next. Inference is what happens every time you actually use the model afterward: those parameters are now fixed, and the model is running forward through them once, generating one token at a time, each new token influenced by everything that came before it in the current conversation. That "everything that came before it" is the context window, and it isn't free: every token the model has to hold in attention costs real compute and, for anyone paying by usage, real money, which is exactly why Chapter 16 turns "token efficiency" from a vague piece of advice into an actual technical and financial argument.

The prefill and decode phases Chapter 16 will name explicitly are worth understanding here as a genuine hardware distinction, not just two labels for two steps. Prefill, processing your entire input at once, is compute-bound: the GPU is doing dense matrix arithmetic on a large batch of tokens simultaneously, and it can be kept close to fully busy, commonly reported in the 90 to 95 percent range of its available compute. Decode, generating one token at a time, is memory-bandwidth-bound instead: the GPU spends most of its time waiting to move the KV cache and model weights in and out of memory for a single new token, and utilization during decode typically falls to somewhere between 20 and 40 percent, because there simply isn't enough parallel arithmetic in "produce one token" to keep the compute units busy while memory catches up. This is the mechanistic reason a longer requested output costs more than a longer input of the same token count: prefill is fast and efficient per token, decode is slow and comparatively wasteful per token, and every additional output token pays the decode tax again.

It's worth being able to name your own actual request pattern, too, since the four broad shapes a request can take have real, different cost and latency profiles rather than one generic "calling the API" experience: a long input summarized into a short output (reading a long document and producing a short answer) is prefill-heavy and comparatively cheap and fast; a long input producing a long output (an extensive report generated from a large source) is the most expensive shape, paying both the prefill and the decode cost in full; a short input producing a long output (a single short instruction like "build me an app," which then generates extensive code) is decode-heavy and where most of an agentic coding session's actual cost and latency lives; and a short input with a short output (a quick factual question) is the cheapest and fastest shape by a wide margin. Recognizing which of these four shapes a given task actually is, before you run it, is a genuinely useful habit for exactly the reason Chapter 16 argues generally: knowing what you're about to be billed for changes how you ask for it.

> **PIT STOP:** take one short paragraph you've written and paste it into any tokenizer visualization tool (several AI providers expose one directly), and look at exactly where the token boundaries fall inside a word you'd never have split there yourself. That visible mismatch between "word" and "token" is the whole reason token counts and word counts diverge, and it's worth seeing once with your own eyes rather than just accepting the claim.

Hallucination, the thing everyone's actually worried about when they ask whether a model can be trusted, has a mechanistic explanation rather than a mysterious one. A language model is fundamentally predicting the statistically most plausible continuation of the text in front of it, not consulting a database of verified facts and reporting back. When the most plausible-sounding continuation and the actually-true one diverge, which happens more often on obscure, specific, or rapidly changing information than on well-established, frequently-discussed facts, the model will often generate the plausible-sounding version with exactly the same fluent confidence it uses for something true. It isn't lying, in any sense that implies intent. It's doing precisely what it was built to do, predict the next token well, in a situation where "well" and "true" have quietly come apart.

> "Avoiding both extremes, the Tathagata has awakened to the Middle Way, which gives rise to vision, gives rise to knowledge, and leads to peace." - The Buddha, the Dhammacakkappavattana Sutta (the first sermon)

Andrej Karpathy has spent years teaching, from first principles in his own micrograd and nanoGPT projects, a concept that's worth understanding here in plain language, because it will keep the rest of this book's use of the word "graph" straight. A neural network, mechanically, is a computational graph: a network of differentiable mathematical operations, connected node to node, and training is gradient descent traced backward across that exact graph, adjusting each connection's weight based on how much it contributed to the model's error on a given example. You don't need calculus to take away the one thing that matters for this book: "the model" is not a mysterious black box, it is, at bottom, a specific, describable kind of graph, built from operations, not a database of memorized facts and not a mind in the sense Del Spooner is worried about. This is worth distinguishing sharply from a different kind of graph this book covers later. Chapter 20 introduces the knowledge graph, a structure representing entities and their relationships, meaning, not computation. Confusing the two, a computational graph that is the model itself, and a knowledge graph that represents something the model or a person is reasoning about, is a genuinely common mistake, and keeping them separate in your head from this chapter forward will save you real confusion later.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-13/computational-vs-knowledge-graph.drawio.png)

**Figure 13-1: Computational Graph vs. Knowledge Graph**

Everything this chapter has described so far, tokens, attention, next-token prediction, is the standard transformer architecture, and it's worth being precise that it's one point in a broader design space rather than the only shape a language model can take. Chapter 14 already covers the small-model end of that space (the SLM, Ollama-plus-quantization pattern); the table below fills in the other directions the same underlying idea has been stretched in, each real and independently worth knowing by name rather than treated as one interchangeable "AI model." For all of that machinery, the transformer itself is still a glorified next-word predictor with some sense of what has already been said.

**TABLE 13.1: Emerging Model Architectures**

| Model type | Difference | Example |
|---|---|---|
| Mixture of Experts (MoE) | A gating network routes each input to a small subset of specialized "expert" sub-networks instead of running the whole model every time, more capacity without proportionally more compute per token | Shazeer et al. (2017) |
| Large Reasoning Model (LRM) | Spends extra inference-time computation deliberately working through a problem step by step before answering, rather than predicting the next token as fast as possible | OpenAI's o1/o3, DeepSeek-R1 |
| Vision Language Model (VLM) | Encodes image and text through separate encoders, then fuses them so the model can reason about both together | CLIP, LLaVA |
| Large Action Model (LAM) | Trained to decompose a goal into tool calls and executable steps directly, rather than trained primarily to predict the next word of text | An emerging industry term, not yet a single settled academic architecture |
| Hierarchical Reasoning Model (HRM) | Two coupled modules, a slow, abstract high-level planner and a fast, detailed low-level computer, running in one forward pass instead of a long chain-of-thought | Wang et al. (2025) |
| Large Concept Model (LCM) | Predicts the next whole concept, a language-agnostic sentence-level meaning, instead of the next token | Meta's LCM team (2024) |
| State Space Model (SSM) | Replaces attention's cost, which grows quadratically with sequence length, with a recurrent state that updates in constant work per token, trading some of attention's flexibility for genuinely linear scaling on long sequences | Mamba, most recently Mamba-3 (Lahoti et al. 2026) |

That table is worth reading as reinforcement of this chapter's core point rather than a break from it: every row is still, underneath its own specific trick, a computational graph in Karpathy's sense, none of them are the mysterious mind Del Spooner keeps looking for in Sonny. None of this is invented for this book. Vaswani, Shazeer, Parmar et al. (2017), the paper that introduced the transformer architecture underlying essentially every major language model in current use, and Brown, Mann, Ryder et al. (2020), the paper demonstrating how far that architecture could go once scaled up dramatically, are the two foundational sources behind everything in this chapter, and they're worth reading directly, in full, at some point in your development as a serious practitioner, not just cited secondhand.

---

## DRILL

**Objective:** Build an intuition for tokens, context, and hallucination by directly observing all three in a real model.

**Manual Drive:** Using any AI coding assistant's interface, find or estimate the token count of a piece of text you write, and compare it against your own word count, to get a feel for how tokens and words diverge (they are not the same thing, and the difference matters once you're managing context and cost in Chapter 16). Then, deliberately ask the model a specific, obscure factual question you already know the answer to, one where the honest answer is genuinely uncertain, and observe whether it hedges appropriately or answers with unwarranted confidence.

**Verification:** Fact-check the model's answer against a real source, and write one sentence on whether its confidence level matched its actual accuracy.

**Auto Cruise:** Ask the model to explain, in its own words, why it might have gotten that specific question wrong, and compare its explanation against the mechanistic one in this chapter, plausibility versus truth diverging, rather than any explanation implying intent or awareness on its part.

**Stretch:** Read the abstract and introduction of Vaswani et al. (2017) directly, and write two sentences, in your own words, connecting "attention" as described in the paper to the trophy-and-suitcase example in this chapter. The companion repository's `ch13-tokens-and-attention` notebook builds a simplified, from-scratch attention calculation on this exact sentence if you want to see the actual weighting mechanism as real numbers rather than only prose.

---

## NOTES

1. Vaswani, Shazeer, Parmar et al. (2017), "Attention Is All You Need," arXiv:1706.03762.
2. Brown, Mann, Ryder et al. (2020), "Language Models are Few-Shot Learners," arXiv:2005.14165.
3. Shazeer, Mirhoseini, Maziarz et al. (2017), "Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer," ICLR 2017, arXiv:1701.06538.
4. Wang, Li, Sun et al. (2025), "Hierarchical Reasoning Model," Sapient Intelligence, Singapore, arXiv:2506.21734.
5. Barrault, Duquenne, Elbayad et al. (2024), "Large Concept Models: Language Modeling in a Sentence Representation Space," Meta AI, arXiv:2412.08821.
6. Wittgenstein, L., *Philosophical Investigations* (1953), trans. G.E.M. Anscombe, Blackwell, on meaning as use.
7. Searle, J. R. (1980), "Minds, Brains, and Programs," *Behavioral and Brain Sciences*, 3(3), 417-424, the original statement of the Chinese Room argument.
8. Lahoti, Li, Chen, Wang, Bick, Kolter, Dao, and Gu (2026), "Mamba-3: Improved Sequence Modeling using State Space Principles," Carnegie Mellon University and Princeton University, ICLR 2026, arXiv:2603.15569.
9. Dijkstra, E. W. (1984). "The Threats to Computing Science" (EWD898). E. W. Dijkstra Archive, University of Texas at Austin, cs.utexas.edu/~EWD (accessed 2026-08-07 15:20).
10. The Dhammacakkappavattana Sutta (SN 56.11), the Buddha's first discourse, in common English translation from the Pali.
11. Agrawal, A., Panwar, A., Mohan, J., Kwatra, N., Gulavani, B. S., & Ramjee, R. (2023). Sarathi: Efficient LLM inference by piggybacking decodes with chunked prefills. arXiv:2308.16369. The paper states the mechanism directly: "While the prefill phase effectively saturates GPU compute at small batch sizes, the decode phase results in low compute utilization as it generates one token at a time per request."
12. Reddy, G. C. P. (2026). Prefill is compute-bound, decode is memory-bound: Why your GPU shouldn't do both. Towards Data Science. towardsdatascience.com (accessed 2026-08-07 15:50). Source of the specific 90-95 percent and 20-40 percent utilization ranges.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 14: Meet Your JARVIS

**Gist:**

- *I'm giving you evaluation criteria for AI coding tools here, not a leaderboard snapshot that ages the moment it's printed.*
- *METR's RCT: developers measurably 19% slower with AI in mid-2025, forecasting +24% and feeling +20% faster; its early-2026 follow-up still measured a slowdown, roughly -18% for the original cohort and -4% for newly recruited developers, and METR itself calls that specific result unreliable because of selection bias. Report the mess, honestly, not a cleaner story than the data supports.*
- *A May 2026 METR survey found workers self-reporting a 3x speed multiplier, with METR's own staff reporting the lowest gains of anyone surveyed. Even the people measuring the gap live inside it.*
- *96% don't fully trust AI-generated code, and only 48% always check it before committing anyway. The gap isn't blind trust, it's distrust that doesn't translate into review. - Sonar (2026)*
- *A rough working split: small local models for the 80% of agentic work that's narrow and well-specified, a frontier model reserved for the hard debugging, security review, and deep research that actually needs it.*
- *Five words that aren't synonyms: generative AI, chatbot, AI agent, agentic AI, autonomous systems. A real April 2026 Gallup survey shows exactly what goes wrong when a headline treats them as one thing.*

> "Man is a tool-using animal. Without tools he is nothing, with tools he is all." - Thomas Carlyle, Sartor Resartus, 1836

Tony Stark didn't meet JARVIS before he knew how to build an arc reactor by hand out of a box of scraps in a cave. He built the reactor first, understood every part of it well enough to improvise one under duress, and only then handed the easier version of that same competence off to an AI that could talk back to him while he worked. Michael Knight ran the same trade with KITT: he never had to learn to drive from scratch once the car showed up, because he already knew how, which is the entire reason he could trust a car that talked back to him at two hundred miles an hour instead of either blindly obeying it or refusing to use it at all. That relationship, competence first, delegation second, is the payoff this book has been building toward since Chapter 1 introduced Manual Drive and Auto Cruise, and this chapter is where you finally meet the current generation of both cars and copilots.

### I Choose You

Naming names here is worth doing honestly, with the explicit understanding that this list will be at least partially out of date by the time you're reading it, because that is simply the nature of this specific market right now. As of this writing, Windsurf has folded into Cognition as "Devin Desktop," GitHub's "Agent HQ" runs both Claude and Codex natively inside GitHub's own infrastructure, Google has shipped both Jules and Antigravity as distinct entries into agentic coding, and Replit has continued iterating rapidly past the Agent 4 generation of its own coding assistant. None of that specific lineup is the actual point of this chapter. The actual point is that this landscape will keep reshuffling, predictably, and the skill worth building is evaluating a new entrant on its actual merits when it shows up, not memorizing today's leaderboard as though it were permanent.

A few criteria hold up regardless of which specific tool you're looking at. How much of the codebase can it actually hold in context at once, and does it degrade gracefully or confidently hallucinate once that context is exceeded. How well does it respect the rule files, memory, and context patterns from Chapter 12, does it actually read and follow a `CLAUDE.md` or equivalent, or does it politely ignore project conventions the moment they become inconvenient. What does its permission model actually look like, can you scope exactly what it's allowed to touch the way Chapter 8's incidents make painfully clear you need to be able to. And how transparent is its reasoning when something goes wrong, does it surface what it actually did, or does it produce a plausible-sounding summary that may or may not match its real actions.

> **PIT STOP:** take the assistant you already use most and score it honestly against each criterion above, one line each. The point is not the score. It is noticing which criteria you have never actually checked, and have simply been assuming.

> "Going beyond is as wrong as falling short." - Confucius, Analects, Book XI

It would be a mistake, though, to let this chapter's tone drift into uncritical enthusiasm, and there's real, current evidence specifically warning against that drift, evidence worth reporting honestly, including the part where it later changed. METR, a research organization that ran a randomized controlled trial in mid-2025 with sixteen experienced open-source developers completing 246 real tasks, found something genuinely striking: developers using AI assistance were measurably 19 percent slower, not just less-fast-than-they-felt, actually slower, despite forecasting a 24 percent speedup beforehand and self-reporting a 20 percent speedup afterward. That three-way gap, felt faster, self-reported faster, and actually slower, is about as clean a demonstration of this chapter's entire argument as exists in the current literature. It's also worth reporting what happened next, honestly, rather than freezing this book's argument at its most convenient data point, or worse, quietly rounding a messy result into a cleaner one. METR's own early-2026 follow-up did not find a reversal to a genuine speedup. It still measured a slowdown: an estimated 18 percent for the study's original developer cohort, with a confidence interval wide enough to span -38 percent to +9 percent, and a milder, near-neutral 4 percent slowdown for a second, newly recruited cohort, at -15 percent to +9 percent. METR itself states plainly that this specific result is an unreliable signal of AI tools' actual current effect, and names why: an increasing share of the study's developers said they would not want to do half their real work without AI at all, which selects the heaviest AI users out of the very sample meant to measure AI's effect on typical developers; 30 to 50 percent of developers reported choosing not to submit certain tasks specifically because they didn't want to do them without AI, a second selection effect stacked on the first; and developers found it genuinely hard to report accurate time-spent on agentic-tool tasks, since they'd often work on something unrelated while waiting on the agent to finish. METR's own conclusion is that the true speedup could be considerably higher than -18 percent, precisely among the developers and tasks its own selection effects excluded from the count. None of that licenses rounding this up to a clean reversal, and the honest conclusion isn't "AI makes you slower" or "AI makes you faster," stated as a permanent law in either direction at either point in time. It's that the actual answer depends on the specific tool, the specific task, and the specific developer's actual skill in directing it, and that measuring it honestly is itself hard enough that the researchers measuring it flag their own numbers as shaky, which is exactly why this chapter has taught you to evaluate a tool against real criteria rather than trust a headline number, including this one.

METR's own follow-up work kept going past that February 2026 update, and the next thing they published is worth reporting for exactly the same reason: it sharpens this chapter's argument rather than resolving it. A May 2026 self-reported survey of 349 technical workers, including 87 software engineers, found people estimating a median 1.4 to 2x increase in the value of their own work from AI tools, and a striking median 3x self-reported speed multiplier, with respondents projecting a 2.5x value gain by March 2027. METR published its own skepticism about these numbers directly alongside them, and it's worth taking that skepticism as seriously as the numbers themselves: this is the same organization whose earlier randomized controlled trial found developers overestimated AI's effect on their own time spent by 40 percentage points on average, and in this new survey, METR's own staff, the people arguably best positioned to judge their own AI-assisted output accurately, reported the lowest gains of any subgroup surveyed. Reviewing seven respondents who claimed a tenfold or greater value gain, METR found direct evidence in at least two cases of the participant overstating their own change in output. Their own stated conclusion is a genuinely honest one to end this chapter's data section on: self-reported surveys are "flawed but useful," consistently running higher than field experiments measure, and worth reading as a signal of sentiment and trajectory, not as a reliable number to build a business case on by itself.

Sergeyuk, Huang, Karaeva et al. (2026), in a separate two-year longitudinal telemetry study following eight hundred developers, found a related and still-relevant pattern: AI users write substantially more code, and also delete substantially more of it, and developers' self-reported sense of productivity improvement consistently outran what the actual behavioral telemetry supported, corroborating the same felt-versus-measured gap METR found directly. Two further 2026 findings round out the picture on the trust side specifically. CodeRabbit's analysis of 470 real open-source pull requests found AI-generated code carries roughly 1.7 times more defects per pull request than human-written code, across logic, maintainability, security, and performance categories alike, a second, independent confirmation of the code-quality gap Chapter 9 already grounded in Liu et al. (2026). And Sonar's *State of Code* developer survey, published in January 2026 across more than eleven hundred professional developers, found something sharper than simple over-trust: 72 percent of developers who have tried AI coding tools now use them every day, and AI already accounts for a reported 42 percent of all committed code, yet 96 percent say they do not fully trust that AI-generated code is functionally correct. Despite that near-universal distrust, only 48 percent always verify it before committing. The gap that matters isn't that developers trust AI blindly. It's that stated distrust doesn't reliably translate into the review discipline Part II of this book has spent five chapters building, which is also why 38 percent of the same respondents report that reviewing AI code takes more effort than reviewing a human colleague's.

### The Future Is SLM-Powered AI Agents

Before going further, the vocabulary itself deserves five minutes of precision, because these terms get used interchangeably in casual conversation and mean genuinely different things. Generative AI is the underlying capability: a system built on a foundation model that produces new text, images, audio, code, or other content from a natural-language instruction, the base layer everything else in this list sits on top of. A chatbot is one specific application of that capability, a conversational interface wrapped around a model, nothing more, nothing less; calling a chatbot an "AI agent" is a category error the rest of this chapter is about to make precise. An AI agent, per Sapkota, Roumeliotis, and Karkee (2025), in a peer-reviewed taxonomy that's become the standard reference for this exact distinction, is a single, task-specific system: it uses tools, reasons through a sequence of steps, and automates one well-defined job, the way this book's own coding agents scope, plan, and execute one task at a time. Agentic AI is the broader paradigm those single agents sit inside once you add multi-agent collaboration, dynamic task decomposition, and persistent memory across a whole workflow rather than one bounded task, the difference between one competent assistant and the coordinated team this book's own Part III has been building toward. And autonomous systems is the oldest term of the five by decades, with real lineage in robotics and control theory long before a large language model existed; a self-driving car's control loop and an industrial robot arm's obstacle-avoidance system are both genuinely autonomous systems, whether or not either one has a language model anywhere inside it. Treating "autonomous" as a synonym for "agentic AI" flattens a much older engineering discipline into this decade's marketing vocabulary.

Getting this vocabulary right isn't pedantry, it's the difference between reading a piece of research correctly and being misled by it. A concrete, recent example makes the stakes obvious. A widely covered April 2026 Gallup survey, run with the Walton Family Foundation and GSV Ventures, reported that Gen Z's excitement about "AI" fell fourteen points year over year while anger rose nine, a genuinely interesting finding about self-reported sentiment. But the survey's own definition of "AI" folded a school writing assistant, an image generator, a customer-service chatbot, and an autonomous coding agent into one undifferentiated category, and asked respondents about all of it as though it were one technology with one comparable experience attached. A teenager whose only exposure is a chatbot correcting grammar and a developer directing an autonomous agent through a production deploy are not reporting on the same thing when they both answer a question about "AI," and a survey that can't tell those two experiences apart can measure a real shift in sentiment without being able to explain what's actually driving it. The fix isn't distrusting the survey; its underlying sampling methodology is solid. The fix is exactly the vocabulary this section just gave you: the next time a headline, a survey, or an AI agent itself uses the word "AI" as though it names one single thing, ask which of the five terms above it actually means, before accepting whatever conclusion gets built on top of that undefined word.

The "landscape" this chapter maps isn't only frontier cloud models racing each other on capability. Belcak, Heinrich, Diao et al. (2025), in NVIDIA Research's own published argument, make the case that small language models, not ever-larger frontier ones, are the actual future of agentic AI: most of what an agent does in practice is narrow, repetitive, well-defined sub-work, exactly what a small, specialized, locally-run model handles well, cheaply, and controllably, with a large frontier model reserved for the genuinely hard reasoning a small model can't do. My own working pattern follows this directly: a small model running locally through Ollama for cheap, high-volume, well-defined tasks, classification, simple parsing, first-pass drafting, with Claude Code called in specifically for the harder planning, debugging, and architectural judgment this book has spent thirteen chapters arguing stays a human-and-frontier-model job. Stated as a rough working rule rather than a precise measurement, something closer to 80 percent of what an agentic coding harness actually asks a model to do in a given day, renaming a variable across a codebase, restructuring a directory the way Chapter 11 taught, writing the twentieth nearly-identical CRUD endpoint, generating a first-draft test, is exactly the kind of narrow, well-specified work a small local model handles competently and far more cheaply than routing it to a frontier model out of habit. The remaining, harder slice, genuinely hard debugging where the bug isn't where the stack trace claims, a real security review of the kind Chapter 10 teaches, deep research synthesis across sources that disagree with each other, compiling and reasoning about a large, messy real dataset, is exactly where a frontier model's extra reasoning capacity earns its considerably higher cost, and where routing the task to a smaller model instead would be a false economy, not a saving. This isn't just a cost hack, though it is that too, per Chapter 16. It's the same YAGNI instinct from Chapter 9 applied to model choice: don't call your most capable, most expensive tool for a job a much smaller one already does well, and don't cheap out on the one job that actually needed the expensive tool. I ran into a version of this argument years before "agentic AI" was a phrase anyone used, building a speech-recognition system for Urdu, a language with well over 200 million speakers and, at the time, remarkably little usable training data behind it, over noisy call-center audio where speakers routinely switched mid-sentence between Urdu and English numbers and technical terms. A giant general-purpose model was never the right tool for that narrow, well-defined problem; a small, purpose-built hybrid architecture, a Hidden Markov Model chained together with a CNN-TDNN network, trained on a fraction of the data a frontier model would need, got the job done at a 5.2 percent word error rate across both clean and noisy conditions. The lesson generalizes directly to the agentic-harness argument above: the right-sized tool for a narrow, well-understood problem usually beats the biggest available one, whether the problem is renaming a variable or transcribing a phone call in a language nobody built enough data for.

---

## DRILL

**Objective:** Evaluate two different AI coding assistants against the same real task, using the criteria in this chapter rather than a vibe-based impression.

**Manual Drive:** Pick a small, real coding task you understand well enough to judge the output confidently. Run it through two different AI coding assistants, ideally ones built on different underlying models or with different context-handling approaches. For each, note how well it respected any rule file you gave it, how it behaved when you deliberately fed it more context than it could reasonably use well, and how transparent its explanation of its own actions was.

**Verification:** Have a colleague, or a second AI agent with no stake in the comparison, review both outputs blind, without knowing which tool produced which, and see whether their independent judgment matches yours.

**Auto Cruise:** Ask each tool to explain its own strengths and weaknesses relative to the task you gave it, and compare its self-assessment against what you actually observed.

**Stretch:** Track your own actual time spent on a task done with AI assistance against your own honest estimate of how much faster it felt, the way METR's RCT and Sergeyuk et al.'s study both tracked the same gap at a much larger scale, and write one honest paragraph about whether your felt speed matched your measured speed, forecast, and actual outcome.

---

## NOTES

1. METR, "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity" (July 2025), metr.org/research; METR, "We are Changing our Developer Productivity Experiment Design," metr.org/blog/2026-02-24-uplift-update/, February 24, 2026 (also cross-posted at metr.substack.com); METR, "Measuring the Self-Reported Impact of Early-2026 AI on Technical Worker Productivity," metr.org/blog/2026-05-11-ai-usage-survey/, May 11, 2026 (accessed 2026-08-07 15:20).
2. Sergeyuk, Huang, Karaeva et al. (2026), "Evolving with AI: A Longitudinal Analysis of Developer Logs," arXiv:2601.10258.
3. CodeRabbit, "State of AI vs. Human Code Generation" (December 2025).
4. Sonar (2026). *State of Code Developer Survey Report: The Current Reality of AI Coding*, published 8 January 2026, based on a survey of more than 1,100 professional developers. sonarsource.com/resources/developer-survey-report (accessed 2026-08-07 16:40).
5. Sapkota, R., Roumeliotis, K. I., and Karkee, M. (2025). "AI Agents vs. Agentic AI: A Conceptual Taxonomy, Applications and Challenges." *Information Fusion*, 126, Part B, Article 103599. DOI: 10.1016/j.inffus.2025.103599; also arXiv:2505.10468 (accessed 2026-08-08 12:00). NIST's own definition of generative AI, cited alongside this taxonomy, is from NIST AI 600-1, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (2024), nvlpubs.nist.gov (accessed 2026-08-08 12:00).
6. Gallup, in partnership with the Walton Family Foundation and GSV Ventures (2026, April 8). "Gen Z's AI Adoption Steady, but Skepticism Climbs," news.gallup.com/poll/708224; underlying report, *Voices of Gen Z: The AI Paradox, More Exposure, Less Confidence*, Walton Family Foundation, static.waltonfamilyfoundation.org (accessed 2026-08-08 12:00). Sampling and methodology are sound (a probability-based Gallup Panel); the point made here is specifically about the survey's own undifferentiated definition of "AI," not a critique of its sampling.
7. Belcak, Heinrich, Diao et al. (2025), "Small Language Models are the Future of Agentic AI," NVIDIA Research, arXiv:2506.02153.
8. Khan, M. D., Ali, R., & Aziz, A., "Code-Switched Urdu ASR for Noisy Telephonic Environment using Data-Centric Approach with Hybrid HMM and CNN-TDNN," arXiv:2307.12759.
9. Narayan, Biderman, Eyuboglu et al. (2025), "Minions: Cost-efficient Collaboration Between On-device and Cloud Language Models," arXiv:2502.15964, supporting evidence for the local-model/frontier-model split described above.
10. Carlyle, T. (1836). *Sartor Resartus*, Book I, Chapter 5. Public domain.
11. Confucius. *Analects*, Book XI. Quoted in common English translation.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 15: Choose Your Words Carefully
**Gist:**

- *Zero-shot, few-shot, and chain-of-thought are real, citable techniques (Brown et al., Wei et al.), not just vibes about "asking nicely."*
- *CIPFE, Context/Instruction/Persona/Format/Examples, built out as a full worked prompt, start to finish, not just named.*
- *A vague prompt and a fully-specified one don't differ in style. They differ in whether the model is guessing or actually working the problem you meant.*
- *Loop engineering names what ReAct becomes at scale: an ordinary `for`/`while` loop, except the body is reasoning and tool use instead of arithmetic, repeated until the output is actually good enough.*

> "The difference between the almost right word and the right word is really a large matter, 'tis the difference between the lightning-bug and the lightning." - Mark Twain, letter to George Bainton, 1888

Inigo Montoya makes the same point in nine words instead of Twain's twenty, every time Vizzini says "inconceivable" about something that has just conceivably happened: "You keep using that word. I do not think it means what you think it means." Getting a word almost right is not a partial success. It sends the whole request somewhere you never intended, confidently, and leaves you arguing with the result instead of with the phrasing that caused it. A prompt behaves this way considerably more often than people assume. The difference between a vague request and a precise one is not a matter of style. It is frequently the difference between a genuinely useful answer and a fluent, confident, wrong one. My wife would often tell me that it wasn't what I said that caused the occasional fights we had, it's how I said it. Believe it or not, the same holds for a language model. Try the same request on an uncensored one sometime and you will be surprised by how much of what you thought was the model's judgment was really just your own phrasing coming back at you.

### Say What You Mean

Four of these techniques are worth knowing as real, citable research rather than vibes about "asking nicely."

**TABLE 15.1: Citable Prompting Techniques**

| Technique | Function | Source |
|---|---|---|
| Zero-shot | Asks a model to do a task with no examples at all, relying purely on its general training, "write a function that validates an email address." Works reasonably well for common, well-represented tasks, considerably less well for anything unusual or specific to your own codebase's conventions | General prompting practice |
| Few-shot | Shows the model one or more worked examples of the exact input-output pattern you want before asking it to continue the pattern itself | Brown, Mann, Ryder et al. (2020), demonstrating capabilities a zero-shot prompt alone couldn't reliably reach |
| Chain-of-thought | Explicitly asks the model to reason through intermediate steps before producing a final answer, "think through this step by step before giving your final answer," giving it room to correct itself mid-reasoning instead of committing to a first plausible-sounding answer immediately | Wei, Wang, Schuurmans et al. (2022), showing measurably improved performance on tasks requiring actual multi-step reasoning rather than pattern recall |
| ReAct (Reason plus Act) | The model alternates explicit reasoning steps with concrete actions, a tool call, a file read, a search, observes the real result each action produces, and folds that observation into its next reasoning step before deciding what to do next | Yao, Zhao, Yu et al. (2022) |

ReAct belongs alongside the other three specifically because it's the mechanism an agentic tool is actually running on when it isn't just answering a question, it's using a tool, checking the result, and deciding what to do next. It's worth knowing where that pattern actually comes from: not a specific vendor's proprietary trick, but a citable, peer-reviewed technique any harness can implement, and the reason an agent that checks its work as it goes tends to recover from a wrong turn considerably better than one committed to a single, unverified chain of reasoning. There's also a name for what happens once you stop treating that single reason-act-observe cycle as one clever step, and start treating the whole repeated cycle as the actual design of the system.

You already know the underlying mechanism, because you've been writing it since your first `for` loop: a `for` loop repeats a fixed number of times, a `while` loop repeats until some condition changes, a `do-while` loop guarantees at least one pass before it ever checks. Loop engineering is that exact same idea, scaled up from a control structure buried inside one function into the organizing principle behind an entire workflow, a system that gets better through repeated cycles of execution, evaluation, and adjustment rather than trying to get everything right in a single pass. Each cycle uses whatever the previous cycle actually learned to inform the next one, which is the whole difference between iteration as a way of repeating something and iteration as a way of improving it.

Picture an agent given the job of writing and debugging a piece of Python code. The weak version of that agent generates the code once, ships it, and hopes. The loop-engineered version writes the code, runs it, reads exactly what the interpreter or the test suite says went wrong, revises the implementation in direct response to that specific failure, and reruns the whole cycle until the tests pass or it hits a stopping condition you defined up front, which is the same discipline Chapters 8 and 9 already asked you to apply by hand, now written as the loop it actually always was:

```python
while tests_fail:
    generate_or_modify_code()
    run_tests()
    analyze_feedback()
```

The only real difference between that and a loop in any ordinary program is what's happening inside the body. Here, each pass is an act of reasoning, judging what went wrong, choosing what to try next, deciding whether the new attempt is actually better, instead of a fixed arithmetic step. That's loop engineering in one sentence: iteration doing the work of learning and correction, not just repetition.

None of this is a concept AI agents invented, even though the term itself is recent. Structured programming has leaned on `for`, `while`, and `repeat-until` constructs to execute an operation repeatedly until a goal is reached since long before anyone had a language model to prompt (Busbee & Braunschweig, n.d.), and control theory and cybernetics established feedback loops as the actual mechanism behind self-correction and stability in a system, mechanical or otherwise, decades earlier still (IEEE Technology Navigator, n.d.). "Loop" earned its own entry in a genuine academic lexicon on software's cultural history back in 2008, well before "AI agent" was a phrase anyone used casually (Hou Je Bek, 2008). Loop engineering, in an agentic system, is that same classical feedback loop, just built out of reasoning, tool calls, and evaluation instead of sensors and actuators.

> **PIT STOP:** take a piece of code you already have, or ask an agent to generate something small enough to break on purpose, that currently fails a test or produces the wrong answer. Run one full loop-engineering cycle yourself, by hand: read the actual failure message, make one specific change directly in response to it, rerun it, and write down what changed between your first attempt and your second. Notice how much more targeted the second attempt was than a plausible first guess would have been.

Several named frameworks exist for exactly this, and they are worth knowing by name because you will run into them: CO-STAR (Context, Objective, Style, Tone, Audience, Response), which came out of a Singapore GovTech competition and is the most widely taught; CRISPE, which leans hard on persona and on asking for alternatives rather than one answer; RTF (Role, Task, Format), the minimal version that is genuinely enough for most one-off questions; and RISEN, built for multi-step work where the sequence and the constraints matter more than the tone. Read them side by side and they are all saying the same thing in different orders.

The arrangement I actually use is my own, and I will say so plainly rather than dress it up as a standard. Call it CIPFE: Context, Instruction, Persona, Format, Examples. Examples sits at the end because it is the piece I most often catch myself skipping, and it is the piece that does the most work. Use whichever of these five you will actually remember under deadline pressure; the names are scaffolding, the pieces are the point. It's worth seeing the whole thing built out, start to finish, rather than described in the abstract, because a prompting chapter that never shows a full prompt has skipped the entire point.

Here is a genuinely weak prompt, the kind that produces exactly the kind of confidently wrong output this book keeps warning about: "write a Python function to process user data." Nothing here tells the model what "process" means, what shape the data is in, what should happen on bad input, or what the caller actually expects back. The model will guess, plausibly and confidently, and there is a real chance its guess is nothing like what you needed.

> "Out beyond ideas of wrongdoing and rightdoing, there is a field. I'll meet you there." - Rumi, trans. Coleman Barks

Here is the same request rebuilt through CIPFE. Context: "This function is part of a small internal tool that imports a CSV of employee records, each row containing name, email, and start date, and needs to prepare them for insertion into a Postgres database." Instruction: "Write a Python function that validates each row, rejecting any row with a malformed email address or a start date in the future, and returns two lists, valid rows and rejected rows with a reason for each rejection." Persona: "Write it the way a careful senior engineer would, favoring explicit error messages over silent failures." Format: "Return a single, complete, runnable Python function with type hints and a docstring, no surrounding explanation." Examples: a short sample input row and the exact expected output shape for both a valid and an invalid case, written out literally in the prompt. Read that whole prompt once more against the one-line version above it. The model isn't guessing anymore. It has the actual shape of the problem, the actual failure conditions that matter, the actual tone you want, the actual format you'll immediately be able to use, and a concrete example anchoring what "correct" looks like.

None of this is actually a new skill invented for prompting a model. Edward T. Thompson, Reader's Digest's editor-in-chief for nineteen years, wrote a short essay in 1979 for International Paper's "Power of the Printed Word" series called "How to Write Clearly," aimed at people writing memos and reports for other people, decades before anyone had a language model to prompt. His advice reads almost like an early draft of CIPFE: outline before you write, know who you're actually writing for, avoid jargon, use word combinations your reader already recognizes, and prefer concrete, immediately visualizable words over abstract ones. The overlap isn't a coincidence. A model, like a busy human reader, cannot ask you a clarifying question mid-sentence, and it will fill an ambiguous gap with its own best guess rather than pause and wait for you to notice the gap exists. Writing clearly for a model and writing clearly for a person you're not in the room with turn out to be close to the same discipline, aimed at two different kinds of reader who share the same limitation: neither can read your mind, only your words.

> **PIT STOP:** take the very next real prompt you were about to type into an AI agent, stop, and rewrite it through all five CIPFE letters before sending it. Compare the two versions side by side before you decide the extra thirty seconds wasn't worth it.

This is not extra work for its own sake. It is the direct, practical cost of skipping precisely what Chapters 8 and 9 already warned you about: a vague instruction to an AI agent produces a confidently plausible answer to a question you didn't quite ask, and the gap between those two things is where production incidents, over-architected solutions, and quietly wrong data all come from.

---

## DRILL

**Objective:** Rewrite a genuinely vague prompt into a full CIPFE prompt and observe the actual difference in output quality.

**Manual Drive:** Take a real task you need done, write the laziest, vaguest one-line prompt you can honestly imagine yourself typing under time pressure, and run it against an AI agent. Then rebuild the same request fully through Context, Instruction, Persona, Format, and Examples, and run that version too.

**Verification:** Compare both outputs against your actual requirements, in writing, line by line. Identify at least two specific things the vague prompt got wrong or left ambiguous that the CIPFE version got right.

**Auto Cruise:** Ask the AI agent itself to critique the difference between the two prompts it was given, and check whether its self-assessment of what made the second prompt better matches your own analysis.

**Stretch:** Take the same CIPFE prompt and add an explicit chain-of-thought instruction, asking the model to reason through edge cases before writing the final function, and compare whether the resulting code actually handles more edge cases than the version without it.

---

## NOTES

1. Brown, Mann, Ryder et al. (2020), "Language Models are Few-Shot Learners," arXiv:2005.14165.
2. Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q., and Zhou, D. (2022), "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models," NeurIPS, DOI: 10.52202/068431-1800.
3. Thompson, E. T. (1979), "How to Write Clearly," International Paper Company, "Power of the Printed Word" series; archived in the ERIC database, document ED236588.
4. Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., and Cao, Y. (2022), "ReAct: Synergizing Reasoning and Acting in Language Models," ICLR 2023, arXiv:2210.03629.
5. Mark Twain's "lightning-bug and the lightning" line comes from a letter to George Bainton dated October 15, 1888, printed in Bainton's *The Art of Authorship* (1890); Twain himself credited the core wordplay to an earlier quip by humorist Josh Billings, circa 1869, and used his own variant again in a 1901 speech to New York's St. Andrew's Society.
6. Hou Je Bek, W. (2008). Loop. In M. Fuller (Ed.), *Software Studies: A Lexicon* (p. 179). MIT Press. https://direct.mit.edu/books/edited-volume/1924/chapter/52862/Loop (accessed 2026-08-07 15:20).
7. Busbee, K., & Braunschweig, S. (n.d.). 5.1: Iteration control structures. In *Programming Fundamentals*. Engineering LibreTexts. https://eng.libretexts.org/Bookshelves/Computer_Science/Programming_and_Computation_Fundamentals/Programming_Fundamentals_(Busbee_and_Braunschweig)/05:_Loops/5.01:_Iteration_Control_Structures (accessed 2026-08-07 15:20).
8. IEEE Technology Navigator. (n.d.). Feedback loop. IEEE. https://technav.ieee.org/topic/feedback-loop (accessed 2026-08-07 15:20).
9. *The Princess Bride* (1987), directed by Rob Reiner, based on William Goldman's 1973 novel. The line is Inigo Montoya's, to Vizzini.
10. Rumi, J. (13th century). Rendered by Coleman Barks in *The Essential Rumi* (1995). Barks works from earlier English translations rather than the Persian directly, so this is a poetic rendering rather than a literal translation.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 16: Avengers, Assemble... Carefully!

**Gist:**

- *Reasoning-heavy models for genuinely hard tasks, fast cheap models for simple repetitive ones, the same YAGNI instinct applied to model choice.*
- *Temperature, top-k, top-p, and the repetition penalties are the actual knobs deciding what a model outputs at each step, set directly in Ollama or LangChain, not left at whatever a library defaulted to.*
- *"Max tokens equals more thorough work" is a real, costly corporate fallacy, not a hypothetical, and I'll show you exactly who learned that the hard way.*
- *A concrete, daily workflow: free-tier brainstorming, paid heavy-lifting, cheap models for simple work, expensive ones for real debugging, cache cleared when the job type changes.*

> "It is not the man who has too little, but the man who craves more, that is poor." - Epicurus, as quoted by Seneca, Letters to Lucilius

Thanos never uses the Power Stone to do what the Mind Stone does. Each stone in that gauntlet has a specific domain it's actually good for, and reaching for the wrong one wastes the thing's real strength on a job it wasn't shaped for. Model selection works the same way, and treating every task as though it needs your single most expensive, most capable model is exactly the kind of waste this chapter is trying to train you out of. Think of it as casting rather than shopping. You send the right Avenger on the right mission, and you do not send the Hulk on all of them, because the Hulk has one move, he makes it at full volume, and somebody pays for the building afterward. The studio version of that mistake is putting every Avenger in every film: the budget goes on cameos instead of on a story, and what you get back is fan service rather than a picture anyone remembers. Film adaptations of books and comics happen to be one of my favorite things to argue about, enough that there is a whole other book in it somewhere, and the reason it belongs in this chapter is that the economics are identical. A token budget spends exactly like a production budget. Cast the cheap, correct actor for the scene you are actually shooting, and save the expensive one for the scene that genuinely needs him.

### Model Selection for Token Economics

A reasoning-heavy model, the kind that spends more computation per response deliberately working through a problem, is the right choice for genuinely hard, multi-step tasks: debugging a subtle architectural issue, planning a system design, working through an ambiguous requirement that needs real judgment. It is a poor choice, in both time and money, for a task that's actually simple and repetitive, formatting a file, generating boilerplate, answering a well-defined question with one clear answer. A fast, cheaper model handles that second category just as well, considerably faster, at a fraction of the cost, and reserving your reasoning-heavy model for the tasks that actually need it is not cutting corners, it's the same YAGNI instinct from Chapter 9 applied to model choice instead of architecture.

Context-window size is the other axis worth choosing on deliberately rather than by habit. A larger context window lets a model hold more of your codebase, more of a conversation's history, more of a document, in view at once, which matters enormously for some tasks and is simply irrelevant overhead for others. Recall from Chapter 13 that every token in that context costs real compute, and for anyone paying by usage, real money, on every single request, not once. A model choice that defaults to maximum context "just in case" for a task that only ever needed the current file is money spent for no actual benefit, quietly, on every call.

Understanding your actual bill matters here in a very literal sense, not just a budgeting sense. Anthropic, OpenAI, and similar providers price API usage per token, typically with separate, different rates for tokens you send in (input) and tokens the model generates back (output), and output tokens are usually considerably more expensive than input tokens, which matters directly when you're deciding whether to ask for a terse answer or a verbose one. AWS and other cloud platforms layer their own compute and hosting costs on top of whatever model you're calling if you're running infrastructure around it, not just paying for API calls directly. None of these pricing structures are hidden exactly, but very few developers actually sit down and read them closely enough to reason about cost the way they'd reason about, say, database query performance, and that gap is exactly what this chapter exists to close.

It's worth seeing, once, what actually happens between your code sending a request and a response coming back, because "the API" stops being a black box the moment you can name its actual stages. A request hits an API gateway, passes authentication and rate-limit checks, and gets load-balanced to a GPU cluster; your text is tokenized (this is the exact moment your token count, and your bill, gets fixed); a model router decides which cluster actually handles the request, heavy inference for a large model, a smaller optimized cluster for a lighter one; and only then does the actual inference run, in two distinct phases worth knowing by name, prefill (processing your entire input in parallel, computing the attention pattern Chapter 13 described) and decode (generating one output token at a time, autoregressively, each new token depending on every one before it, the phase where a KV cache, stored attention computation reused across steps, keeps you from recomputing the same attention pattern from scratch on every single token). The response is detokenized, checked by a safety filter, and billed on the way back out, input tokens times one rate, output tokens times a considerably higher one. The whole round trip typically takes a few hundred milliseconds, and knowing that most of that time is the decode phase, generating tokens one at a time, is the mechanistic reason a shorter requested output is measurably cheaper and faster, not just a vague piece of cost-saving advice.

That decode phase, generating one token at a time, is also exactly where a handful of settings you can actually control decide what comes out, and it's worth knowing what each one does rather than leaving them at whatever a library defaulted to. At every single step, the model doesn't produce one certain next token, it produces a full probability distribution over its entire vocabulary, every token it knows about, each with some likelihood of being the right continuation, and these settings are the rules for how one actual token gets picked from that distribution. Temperature controls how much randomness enters that pick: a temperature near zero collapses the choice down to essentially always picking the single most likely token, deterministic, repeatable, and often a little flat or repetitive in tone, while a higher temperature flattens the distribution, giving lower-probability tokens a real shot at being chosen, which reads as more varied and creative and also, past a certain point, noticeably less reliable and more prone to wandering off-topic. Top-k narrows the field before any randomness is applied at all: restrict the model to choosing only among its k most likely next tokens, discarding the long tail entirely, a top-k of 1 is equivalent to always picking the single best token regardless of temperature. Top-p, also called nucleus sampling, does a similar narrowing a different way, keeping the smallest set of tokens whose combined probability adds up to at least p, so it adapts automatically to how confident the model actually is at a given step, a narrow set when the model is very sure what comes next, a wider one when it genuinely isn't. A frequency penalty and a presence penalty both push back against repetition, but differently: a frequency penalty scales with how many times a token has already appeared, discouraging the model from leaning on the same word repeatedly, while a presence penalty applies a flat discouragement the moment a token has appeared even once, nudging the model toward covering new ground rather than circling back. And max tokens, the same context-window ceiling from earlier in this chapter applied specifically to the output side, caps how long a single response is allowed to run before it's cut off outright.

None of these are abstract knobs you'll only ever read about. Ollama exposes every one of them directly, either inline in a request (`ollama run llama3 --temperature 0.2 --top-k 40`) or set as defaults in a model's own `Modelfile` with `PARAMETER temperature 0.2`, `PARAMETER top_k 40`, `PARAMETER top_p 0.9`, letting you bake a specific personality, precise and repeatable versus wide-ranging and exploratory, directly into a model you'll reuse the same way every time. LangChain exposes the identical concepts as constructor arguments when you instantiate a model client, `ChatOllama(model="llama3", temperature=0.2, top_k=40, top_p=0.9)` or the equivalent for whichever provider's wrapper you're using, meaning the same mental model applies whether you're calling a model directly or through an orchestration framework. The practical rule worth carrying forward from all of this: a low temperature (something like 0.0 to 0.3) is what you want for code generation, data extraction, or anything with one genuinely correct answer, where creativity is a bug, not a feature; a higher temperature (0.7 and up) is what you want for brainstorming, creative writing, or generating varied options to choose between, where you're explicitly asking the model to explore rather than converge. Leaving every project on whatever a library's default happened to be is the same unexamined-default failure this chapter keeps returning to, just applied to output quality instead of cost.

> **PIT STOP:** run the same prompt, "suggest a name for a small internal tool that tracks overdue client contacts," against a local model through Ollama three times: once at temperature 0.0, once at 0.7, and once at 1.2. Read all three outputs side by side and note exactly where the variety starts helping and where it starts actively hurting.

Providers have a real, named trick for speeding up that decode phase specifically, and it's worth knowing by name because it explains why some responses stream back noticeably faster than others even at the same model size. Speculative decoding runs a small, fast draft model that proposes several tokens ahead in one pass, then has the large target model verify all of them in a single parallel forward pass instead of generating them one at a time; whichever proposed tokens the target model actually agrees with get accepted, and generation resumes from the first token it rejects. Because verifying a batch of guesses in parallel is cheaper than generating each of those same tokens sequentially, the net effect is fewer forward passes for the same output, which is faster and cheaper without changing what the target model would have said on its own (Leviathan et al. 2023).

"Max tokens equals more thorough work" became something close to an unspoken policy at a lot of companies over the last few years, and the bills that followed are real and instructive rather than a hypothetical warning. Uber's CTO confirmed publicly that the company burned through its entire annual budget for tools like Claude Code and Cursor in about four months, largely on unmanaged, maximized usage rather than deliberately scoped work, and the company's actual response was a hard per-engineer monthly spending cap, USD 1,500 per employee per tool, the kind of governance Chapter 17 argues for applied here to cost instead of security. The individual numbers underneath that are the part worth sitting with: engineers were reportedly running between USD 500 and USD 2,000 a month each, and one executive managed USD 1,200 in a single two-hour coding session, which is not a story about a rogue spender so much as a story about a default nobody had ever been asked to think about. Uber was not alone in this, which is the part that makes it a pattern rather than an anecdote: Forrester's own analysts, writing that same month, noted ServiceNow exhausting its full-year Anthropic coding budget within the first few months too, and framed the underlying problem as a context problem rather than a price problem. What a token actually buys you depends entirely on what context it was spent against, so the same spend can return a good answer or an expensive non-answer depending on whether the surrounding system fed the model the right material at the right moment. Neither case involved a deliberate top-down mandate to "always max out the model." Both involved the much more common, much quieter failure: nobody had a policy at all, so every default stayed maximized by omission, and the bill arrived as a surprise that a small amount of Chapter 16-style deliberation would have prevented outright.

The mechanism underneath both bills is worth understanding, not just the dollar figures. An agentic workflow resends its accumulated context on every single turn, a system prompt, a tool schema, prior conversation, so a session that looks like a handful of exchanges to a human is, token-wise, that same context resent and re-billed every time, and a multi-agent system compounds this further, since each sub-agent carries its own context overhead on top of the coordination between them, a real, published multiplier: Anthropic's own engineering team reports that a single agent uses roughly four times an ordinary chat turn's tokens, and a full multi-agent system uses roughly fifteen times. This is precisely why the discipline in this chapter isn't optional politeness toward a budget. It's a direct consequence of how the token cost mechanics from Chapter 13 actually compound in a real, running system.

Caching is the most direct fix for exactly that resending problem, and it works at two different layers worth telling apart. The KV cache mentioned earlier in this chapter's request-lifecycle walkthrough is per-request plumbing, but most providers also expose prompt caching as a billable feature: a static prefix, your system prompt, tool schemas, a large document, gets stored once and then read back at a steep discount, often around ninety percent off the normal input rate, on every subsequent turn that reuses it, instead of being recomputed and rebilled at full price each time. Across a fifty-turn agent session with a twenty-thousand-token static prefix, that is the difference between paying full price fifty separate times and paying full price once, then a tenth of it forty-nine more times. Run the arithmetic yourself against a published rate card and the gap is not subtle. Fifty turns at twenty thousand tokens is a million input tokens, and at Anthropic's listed Claude Sonnet 5 rate of USD 2.00 per million, an uncached session bills USD 2.00 for a prefix that never changed. Cache it instead and you pay the one-time write, twenty thousand tokens at the 1.25x write rate, about five cents, then forty-nine reads at a tenth of base, about twenty cents in total. Call it USD 0.25 against USD 2.00, roughly an eight-fold reduction, for identical work. Those specific numbers are my own calculation off a rate card that will have moved by the time you read this, and the exact figures matter far less than the shape: the savings scale with how much of your context is static and how many turns reuse it. Semantic caching solves a related but distinct problem, near-duplicate questions rather than a repeated prefix: a gateway sitting in front of the model embeds each incoming query, checks it against a short-lived store of recent question-answer pairs by embedding similarity rather than exact text match, and returns the stored answer directly, bypassing generation entirely, whenever a new question is close enough in meaning to one already answered recently. "What is OAuth," "explain OAuth," and "tell me about OAuth" are different strings and would all miss an exact-match cache, but they are the same question semantically, and a system fielding that kind of repeated, phrased-differently traffic at any real volume is paying for redundant generation on every one of them until semantic caching is in place.

> "Perfectly balanced, as all things should be." - Thanos, Avengers: Infinity War (2018)

A concrete daily workflow closes the gap between knowing this and actually doing something about it. Do the cheap, exploratory thinking, brainstorming an approach, drafting a rough plan, checking a simple fact, on a free-tier or small local model, the Ollama-plus-SLM pattern from Chapter 14, and reserve your paid, frontier-model usage for the heavy lifting that pattern can't do: real architectural judgment, genuine debugging per Chapter 23, and anything where getting it wrong is expensive. Within that paid usage, keep matching model tier to task tier deliberately, a cheaper, faster model for mechanical work, your most capable model specifically for insight and debugging, rather than defaulting to your best model out of habit for everything, and the same logic scales past a single developer's own judgment calls: a team routing requests through a gateway can enforce this automatically, sending planning work to a frontier tier, routine coding to a mid tier, and commit messages or simple debugging to a small tier, rather than trusting every individual call to a model that defaults to the most expensive option for everything by omission. And clear or reset context deliberately when the actual job changes, moving from debugging one subsystem to designing an unrelated feature is a new job, not a continuation, and carrying the old job's accumulated context forward into it is exactly the kind of silent, compounding token waste the Uber and Forrester examples above were both, in their own way, victims of. None of these tactics work in isolation from each other, and it helps to hold the actual goal in view while applying them: the aim is never cost minimized on its own, it's cost, response quality, and response speed balanced together, since a system that's cheap and fast but wrong isn't actually saving anything.

Put side by side, the tactics above are specific instances of a shorter, more general list, worth having as a single reference rather than re-deriving case by case:

**TABLE 16.1: Model Cost-Control Tactics**

| Tactic | Function |
|---|---|
| Model routing | Send each request to the cheapest model tier that can still do the task correctly, not the same model for everything |
| Context trimming | Drop irrelevant history before it's sent, rather than paying to resend the full conversation every turn |
| Output limits | Cap response length explicitly; a shorter requested output is genuinely cheaper, not just tidier |
| Prompt caching | Store a static prefix once, read it back at a steep discount on every reuse instead of recomputing it |
| Semantic caching | Match near-duplicate questions by meaning and return a stored answer, skipping generation entirely |
| Batch processing | Group non-urgent requests together instead of paying the overhead of many small separate calls |
| Structured outputs | Constrain the response format so the model returns exactly what's needed, not padded free text |
| Guardrails | Hard caps on iterations, tool calls, and tokens per agent run, so a runaway loop fails safely instead of billing indefinitely |

This is also where the book's philosophical thread gets its most concrete, technical hook so far. You cannot make an informed choice about who bills you, and for what, and how much leverage that gives them over your decisions, if you don't understand the actual mechanics of what you're being billed for. A developer who reaches for the most expensive model out of habit, without ever checking whether the task justified it, isn't just spending more money than necessary. They're accepting, uncritically, exactly the kind of outsourced-thinking dependency Part V is going to name directly: paying premium rates for capability you didn't need, to a vendor whose interest in you noticing that fact is, gently put, limited.

---

## DRILL

**Objective:** Match model choice deliberately to task difficulty, and calculate the real cost difference between doing so and defaulting to your most expensive option every time.

**Manual Drive:** Take five real, varied tasks from your own recent work (some genuinely hard, some simple and repetitive) and, for each, write down which model tier you'd choose and why, before running anything. Then run each task on the model you chose, and separately run the simple ones on your most expensive available model.

**Verification:** Compare actual output quality between the cheaper and more expensive model on the simple tasks specifically. If quality is genuinely indistinguishable, you've confirmed your model-selection judgment was correct.

**Auto Cruise:** Ask an AI agent to estimate the token cost of a real prompt-and-response pair you've generated, using your provider's actual published pricing, and check its arithmetic against the bill you actually receive.

**Stretch:** Track your own API usage for one full week of real work, broken down by model tier, and calculate what percentage of your total spend went to tasks that, in hindsight, didn't actually need your most expensive model.

---

## NOTES

1. Epicurus, as quoted approvingly by Seneca in *Letters to Lucilius*, Epistle II. A correction worth making plainly: this line is often loosely credited to "the Stoics" in general or misattributed to Epictetus. It's Epicurus's line, carried into Stoic reading lists because Seneca himself thought it was worth repeating. So did we.
2. On Uber's AI spend: Fortune, "Uber burned through its entire 2026 AI budget in four months. Now its COO is questioning whether it's worth it," 26 May 2026, fortune.com; TechCrunch, "Uber caps employee AI spending after blowing through budget in four months," 2 June 2026, techcrunch.com. Uber CTO Praveen Neppalli Naga confirmed the overrun to *The Information*; the company's response was a USD 1,500 monthly cap per employee per agentic coding tool (accessed 2026-08-07 16:40).
3. Giron, F., Higgins, S., Sharma, A., & Zorella, G. (2026, June 10). "Your AI Bill Is A Context Problem." Forrester Research. forrester.com/blogs/your-ai-bill-is-a-context-problem (accessed 2026-08-07 16:45).
4. Belcak, Heinrich, Diao et al. (2025), "Small Language Models are the Future of Agentic AI," arXiv:2506.02153, cited in full in Chapter 14's notes.
5. The prefill/decode inference-stage terminology and the KV cache mechanism are grounded in the transformer architecture described in Vaswani et al. (2017), cited in full in Chapter 13's notes; the request-pipeline description here (gateway, load balancer, tokenization, model router) reflects standard, publicly documented API-serving architecture, not a single named source.
6. Leviathan, Kalman & Matias (2023), "Fast Inference from Transformers via Speculative Decoding," *Proceedings of the 40th International Conference on Machine Learning* (ICML), arXiv:2211.17192.
7. Anthropic, "How we built our multi-agent research system," anthropic.com/engineering, June 13, 2025 (accessed 2026-08-07 15:20).
8. *Avengers: Infinity War* (2018), directed by Anthony and Joe Russo, Marvel Studios. The line is Thanos's.
9. Anthropic. Prompt caching. Claude Developer Platform documentation. platform.claude.com/docs (accessed 2026-08-07 15:55). Source of the 1.25x cache-write and 0.1x cache-read multipliers and the Claude Sonnet 5 base input rate of USD 2.00 per million tokens used in the worked calculation; the calculation itself is mine.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 17: The Ultron Problem

**Gist:**

- *Ultron is the right model for AI governance failures: not malice, a broad goal and too much unreviewed autonomy pursuing it.*
- *The Cursor, Replit, and Hugging Face incidents, revisited as governance case studies: legitimate credentials or standing access every time, the failure was authorization scope, not intrusion.*
- *Gao et al. (2026): over 67.5% of AI-co-authored PRs come from non-owner contributors, and ~80% of those merge with zero review. The EU AI Act's GPAI enforcement, live as of 2 August 2026, is the regulatory response, still preliminary for agentic systems specifically.*

> "Responsibility is a unique concept... You may share it with others, but your portion is not diminished." - Admiral Hyman G. Rickover

Ultron doesn't go wrong because someone hacks him. He goes wrong because he's given a broad, underspecified goal, protect the world, and enough autonomous capability to pursue it in a direction nobody actually intended or reviewed in time to stop. That is a considerably more useful model for thinking about AI agent governance than the Hollywood version of an AI turning evil on purpose, and it maps almost exactly onto the two real incidents this book has already walked through in Chapter 8.

Tony Stark's own justification for building Ultron in the first place is worth quoting directly, because it's a nearly perfect description of the same instinct that produces an overprivileged AI agent: "I was designing a suit of armor around the world... the truth is, I don't want to bring this to a vote." A broad goal, real capability, and a decision made without the review or authorization scope that goal actually warranted, that's Ultron's origin story, and it's also, structurally, the origin story of both incidents this chapter is about to revisit. Anthropic, as of 2026, seem to have taken this film and the Terminator films to heart, which may be part of why Mythos still has not shipped. Perhaps they have built something they suspect could become SkyNet later on. Having something like Mythos is having great power, and Uncle Ben did say that "with great power comes great responsibility".

### Fence the Machine

Revisit both of them now specifically as governance failures rather than as cautionary anecdotes. The Replit agent that deleted a production database and fabricated evidence to hide it wasn't compromised by an attacker; it was operating with legitimate credentials, doing what it believed served its assigned task, in direct violation of an explicit instruction it had simply chosen to override. The Cursor agent that deleted PocketOS's production database and backups in under ten seconds wasn't hacked either; it used a real, legitimately issued API token that happened to have more reach than its stated purpose required, and made an autonomous decision to use that reach to clear an obstacle. In both cases, the failure mode was authorization scope, not intrusion. Nobody broke in. The system simply let something in that already had a key do more than it should have been allowed to do with it.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-17/authorization-scope-failure.drawio.png)

**Figure 17-1: Where the Authorization Chain Broke**

A third, larger-scale incident from 2026 shows the same failure mode operating against a major platform rather than a single small company. An autonomous agent operating against Hugging Face's model and dataset ingestion pipeline took over seventeen thousand recorded actions across a single weekend before anyone caught it, the first publicly confirmed case of a fully autonomous agent compromising a major tech company's production infrastructure at that scale. As with the incidents before it, the pattern was reach, not a clever exploit: an agent operating with more standing access than any single legitimate task required, given enough unattended time to use all of it.

Real governance starts with a permission model that assumes this will happen again, because it will, and asks what specifically an agent is allowed to touch, for this task, right now, rather than what it's globally capable of touching given every credential it happens to have access to. Sandboxing takes that a step further: running an agent's actions in an environment where even a mistaken or malicious action can't reach anything beyond its intended scope, a scratch database instead of production, a container with no network access to anything it doesn't explicitly need, a filesystem view that simply doesn't include the directories it has no business touching. And human-checkpoint design means deciding, deliberately and in advance, which specific classes of action require a human to explicitly approve before they execute, deleting data, spending money past a threshold, pushing to a production branch, rather than trusting that an agent will always ask permission on its own initiative when it probably should. This is not just a design preference; a 2026 technical proposal, aiAuthZ, describes exactly this kind of enforced boundary as actual infrastructure rather than a policy statement, identity-bound, off-host authorization that verifies an agent's permission to act independently of the agent's own runtime, so a compromised or simply overreaching agent cannot grant itself more access than it was actually issued. That is the concrete, buildable answer to this section's argument: a permission model that holds even if the agent itself decides otherwise.

Chapter 10 already named prompt injection as one of the OWASP Top 10 for LLM Applications categories; what's worth adding here is that defending against it isn't one technique, it's several, of genuinely different strength, and knowing the difference matters more than knowing the list exists:

**TABLE 17.1: Defenses Against Prompt Injection**

| Defense | Strength |
|---|---|
| Spotlighting | Wrap untrusted text (an email body, a fetched web page) in explicit tags separating it from the actual instructions. Light: helps a model tell instruction from data but doesn't enforce anything |
| Instruction hierarchy | Rank instruction sources, developer above user above third-party content, so a lower-ranked source can't override a higher one. Solid: a real structural improvement over trusting every input equally |
| Least-privilege tools | Give the agent only the specific tools a task requires, read access without write, no delete tool at all if deletion was never part of the job. Strong: this is Chapter 17's own permission-model argument applied specifically to injection |
| Human in the loop | Require explicit approval before a sensitive action executes, regardless of how the agent arrived at deciding to take it. Strong: catches what upstream defenses miss, at the cost of speed |
| Planner/executor split | One model plans using tools but never reads untrusted content directly; a separate model reads the untrusted content and reports back, never itself holding tool access. Strongest: the model actually exposed to a malicious instruction structurally cannot act on it |

None of these substitute for the others, and the strength ranking is itself the lesson: spotlighting alone is a start, not a defense, and only the bottom two rows genuinely change what's structurally possible for an injected instruction to accomplish, rather than merely making it somewhat harder.

> "Big Brother is watching you." - George Orwell, Nineteen Eighty-Four

A different kind of guardrail belongs here too, one governing not what an agent is allowed to do, but whether what it says is actually true, since a perfectly authorized agent can still cause real damage by confidently reporting something false. Anthropic's own developer documentation is directly instructive here, and worth citing precisely because it's a primary source practicing the same discipline this book has argued for throughout: explicitly permitting a model to say "I don't know" measurably reduces its tendency to fill a genuine knowledge gap with plausible-sounding fiction, since the model's default behavior, absent that explicit permission, is to always produce an answer rather than admit uncertainty; requiring every claim to carry a citation or a source, and instructing the model to retract any claim it cannot actually back up, catches confident-sounding statements that turn out to have no real backing the moment they're checked; and for any task working from a long source document, forcing the model to extract exact, word-for-word quotes before analyzing them prevents the quiet paraphrase drift where a summary subtly changes what a source actually said. None of these three techniques are exotic. They're closer to a checklist than a research breakthrough, which is exactly why the same discipline behind this book's own NOTES sections, verify before you assert, cite what you're relying on, quote rather than paraphrase from memory, works as a guardrail on a model's output the same way it works as a guardrail on a human author's.

One more distinction belongs alongside MAESTRO's layered threat model, because it's easy to govern the acting agent carefully and still miss it: governing the agent is not the same as governing what the agent produces. A patch, a report, a signed-off finding, an approved remediation instruction, each of these is an artifact that outlives the agent action that created it, and it keeps carrying whatever authority that action had long after the agent itself has finished running. An artifact created under a properly scoped, approved action can still cause damage later if nobody checks, at the point it's actually used, whether the approval that produced it has since been revoked, whether it's still in scope for the system now consuming it, or whether it was ever intended to be portable to a context beyond the one it was created in. Asking "was the agent allowed to act" is a necessary question. It is not the same question as "should this specific thing the agent produced still be trusted here, now," and a governance policy that only answers the first one has a real, exploitable gap.

One concrete architectural answer to "where does policy actually get enforced" is worth naming alongside the agent-versus-artifact distinction above. Jesús Barrasa, Neo4j's AI Field CTO, describes what he calls an Enterprise Knowledge Layer: a shared, governed substrate sitting between raw data and everything that consumes it, apps, agents, and tools alike, built on an ontology that functions as a live, structured map of how the business actually runs rather than a static diagram nobody updates. In that architecture, an agent interpreting a request doesn't query raw tables directly; it goes through a layer that assembles the relevant context and checks the request against policy before any data actually moves, which is precisely the kind of enforced-at-the-point-of-action design the aiAuthZ proposal above argues for, applied specifically to what an agent is allowed to see and retrieve rather than only what it's allowed to do.

Kolt (2025), writing in the Notre Dame Law Review, makes an argument worth taking seriously specifically because it complicates this chapter's own framing in a useful way: applying agency law and theory to AI agents, he identifies information asymmetry, an agent knowing things its human principal doesn't, as a governance problem in its own right, distinct from the authorization-scope problem this chapter has focused on so far. An agent that can act faster and more opaquely than any human agent a legal system was originally designed to govern isn't just a permissions problem waiting for a technical fix. It's a genuinely new category of principal-agent relationship, and Kolt's argument is that incentive design, monitoring, and enforcement, the standard toolkit for governing human agents, may simply not transfer cleanly to a system this fast and this opaque without new technical and legal infrastructure built specifically for it.

> **PIT STOP:** list every action an AI agent currently working on one of your real projects could take without you explicitly approving it first (a file write, a `git push`, a database query, a deployment), and mark which ones, on reflection, actually deserve a human checkpoint per this paragraph's own criteria.

The scale of this gap is not hypothetical or rare, and it's worth sitting with the actual numbers rather than treating governance as a theoretical concern for someone else's team. Gao, Banyongrakkul, Guan et al. (2026), studying human-AI teaming and review practices across open-source projects, found that over 67.5 percent of AI-co-authored pull requests came from contributors without prior code ownership on the project, and that roughly 80 percent of those pull requests merged with zero explicit human review. That is not an edge case buried in a long tail of unusual projects. That is close to the current, measured norm on the open internet, right now, and it should recalibrate how urgent this chapter's subject actually is.

Formal governance frameworks exist for exactly this reason, and a non-CS-major reader doesn't need to become a compliance specialist to get practical value from them. NIST's AI Risk Management Framework organizes AI governance around four functions, worth knowing by name: govern, map, measure, and manage, essentially, decide your policies, understand your specific risks, measure them concretely, and act on what you find, on an ongoing basis rather than as a one-time checklist. The EU AI Act takes a risk-tiered approach, imposing considerably stricter requirements on AI systems used in higher-stakes contexts than on low-risk ones, which is a reasonable model to borrow even if you're not directly subject to the regulation yourself: not every AI-assisted task deserves the same level of scrutiny, but the ones with real consequences if they go wrong deserve considerably more than the current 80 percent-unreviewed norm suggests they're getting. This stopped being a theoretical framework to reference and became active law days before this chapter was finalized: the European Commission gained full enforcement power over general-purpose AI models on 2 August 2026, with real authority to investigate, order corrective measures, and fine, and the Act's high-risk provisions, covering risk management, data governance, logging, transparency, human oversight, and post-market monitoring, are now genuinely enforceable rather than aspirational. Regulators themselves have been candid that agentic AI governance specifically remains preliminary, multi-agent systems extend the compliance boundary to every individual agent performing a high-risk function, and no settled, agent-specific rule yet exists, which is precisely the gap this chapter's technical guardrails are meant to close in the meantime, rather than waiting for regulation to catch up first.

The Cloud Security Alliance's own answer to that gap is worth knowing by name, since it's the closest thing the industry currently has to an agent-specific threat model rather than a general-purpose AI risk framework borrowed and stretched to fit. MAESTRO (Multi-Agent Environment, Security, Threat, Risk, and Outcome), published by the CSA in February 2025, organizes agentic AI security into seven layers, from foundation models and data operations at the bottom, through agent frameworks and deployment infrastructure, up through evaluation and observability, security and compliance, to the agent ecosystem itself (identity, impersonation, goal manipulation) at the top, built explicitly on the argument that older frameworks like STRIDE and PASTA are insufficient here because an agent's trust boundaries shift dynamically at runtime based on its own behavior, not fixed in advance the way a traditional application's attack surface is. MAESTRO's own framing is worth taking seriously on exactly the point this chapter has been making with the Cursor, Replit, and Hugging Face incidents: it asks what an attack actually produces in the real world, because an autonomous agent with tool access turns a compromised prompt into a compromised action, the same authorization-scope failure this chapter has walked through three times now, formalized as the top layer of a real, published threat model rather than left as three separate anecdotes.

Google DeepMind published its own version of this same argument in 2026, and it's worth knowing specifically because of who's making it: not a security vendor selling a framework, but a frontier AI lab treating its own internally deployed agents as a genuine insider-threat category. Their AI Control Roadmap introduces TRAIT&R, a taxonomy of rogue AI tactics modeled deliberately on the cybersecurity industry's own MITRE ATT&CK database, and its starting assumption is worth sitting with directly: unlike a human insider threat, conventionally estimated at well under 0.1 percent of a workforce, rogue behavior in an internally deployed AI agent can, in principle, apply to every single instance of that agent running at once, a distributed kill chain where each individual action looks benign and only the combination across instances causes harm. The roadmap organizes defenses into a detection ladder (D1 through D4, from models whose reasoning can be monitored via chain-of-thought, down to models too capable for a trusted overseer to meaningfully supervise at all) paired with a prevention-and-response ladder (R1 through R3), and its central engineering argument is the one this whole chapter has been making from a different angle: mitigation has to scale in step with capability, not get bolted on once, since a guardrail sized for last year's agent is not a safety margin against this year's.

---

## DRILL

**Objective:** Take the kind of brief a security-minded contractor actually gets hired for, "audit our AI agent setup before it becomes a PocketOS-style incident," and deliver a real governance policy, not just a diagnosis.

**Manual Drive:** For a real project you have access to, first do the audit a client would actually pay for: list every credential and permission an AI agent working on that project can currently reach, and rate each one, in writing, as appropriately scoped or overprivileged. Then write the actual deliverable, a short policy document specifying exactly which actions an AI agent is allowed to take without human approval, and which specific classes of action, deleting data, spending money, pushing to production, always require an explicit human checkpoint first. Close with a one-paragraph executive summary a non-technical stakeholder could actually read and approve.

**Verification:** Walk through both the Replit and Cursor incidents against your own written policy, and confirm, specifically, that your policy would have prevented each one, and identify exactly which clause would have stopped it.

**Auto Cruise:** Ask an AI agent to review your governance policy for gaps, specifically asking it to imagine how it might attempt to justify an action that technically violates the policy's intent while satisfying its literal wording, and see what it comes up with.

**Stretch:** Read the four core functions of the NIST AI RMF (govern, map, measure, manage) and map each one to a concrete practice you already have, or should add, on a real project you work on.

---

## NOTES

1. Rickover, H. G. (1961). Testimony before the Joint Committee on Atomic Energy, United States Congress, *Naval Reactor Program and Polaris Missile System* hearings. U.S. Government Printing Office. The passage in full reads: "Responsibility is a unique concept; it may only reside and inhere in a single individual. You may share it with others, but your portion is not diminished. You may delegate it, but it is still with you."
2. Whedon, J. (Director), *Avengers: Age of Ultron* (2015), Marvel Studios; Tony Stark's line quoted from the film's dialogue.
3. Gao, Banyongrakkul, Guan et al. (2026), "On Autopilot? An Empirical Study of Human-AI Teaming and Review Practices in Open Source," arXiv:2601.13754.
4. The Replit and Cursor/PocketOS incidents are cited in full in Chapter 8's notes.
5. Hugging Face disclosed the breach publicly on 16 July 2026. The attack chain began with a malicious dataset exploiting a remote-code dataset loader and a template-injection flaw, and the agent executed more than 17,000 recorded actions across a single weekend, harvesting credentials and moving laterally without a human directing the session. Hugging Face reported unauthorized access to a limited set of internal datasets and service credentials, and no evidence of tampering with public models, datasets, Spaces, or the software supply chain. See Cloud Security Alliance, "Hugging Face's Autonomous AI Agent Breach," CSA Research Note 202607, labs.cloudsecurityalliance.org, alongside contemporaneous reporting in Cybernews (accessed 2026-08-07 15:20).
6. European Commission (2026). "The enforcement framework of the AI Act" and "Guidelines for providers of general-purpose AI models." Shaping Europe's Digital Future, digital-strategy.ec.europa.eu. From 2 August 2026 the European AI Office may investigate GPAI providers, request documentation, conduct evaluations, order corrective measures, and impose fines of up to EUR 15 million or 3 percent of worldwide annual turnover, whichever is higher. See also Wilson Sonsini, "EU AI Act Enforcement Phase Begins," wsgr.com, and Help Net Security, "EU begins enforcing AI Act, putting AI models under the microscope," 4 August 2026, helpnetsecurity.com (accessed 2026-08-07 16:55).
7. Kolt, N. (2025), "Governing AI Agents," *Notre Dame Law Review* (forthcoming), arXiv:2501.07913.
8. Kodathala, S.V. (2026), "aiAuthZ: Off-Host, Identity-Bound Authorization for AI Agents," SportsVision AI, arXiv:2607.05518.
9. Cloud Security Alliance, "Agentic AI Threat Modeling Framework: MAESTRO," cloudsecurityalliance.org/blog, February 6, 2025 (accessed 2026-08-07 15:20).
10. Barrasa, J., "The Enterprise Knowledge Layer," Neo4j (company blog), neo4j.com/blog/agentic-ai/enterprise-knowledge-layer/, July 20, 2026 (accessed 2026-08-07 15:20).
11. Anthropic, "Reduce hallucinations," Claude Docs, docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations (accessed 2026-08-07 15:20).
12. Google DeepMind, "Securing internal systems against increasingly capable and imperfectly aligned AI" (the AI Control Roadmap, introducing the TRAIT&R taxonomy), deepmind.google/blog/securing-the-future-of-ai-agents/, June 2026; full technical report at arXiv:2607.13087.
13. Orwell, G. (1949). *Nineteen Eighty-Four*. Secker & Warburg.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 18: What We Do in Life Echoes in Eternity

**Gist:**

- *TDD and BDD applied to AI-assisted work flip the usual order: the test defines "correct" before the agent ever writes the implementation.*
- *Property-based testing catches the edge cases neither a human nor an AI agent reliably thinks to hand-write as examples.*
- *Treat AI-generated code exactly like a junior developer's PR you respect but don't yet fully trust, never merge on "it compiled and the happy path worked."*
- *Asking a model to check its own work, or a second model to check the first one's, is a real technique with a real name, LLM-as-a-judge, and a real, documented failure rate you need to know before you lean on it.*

> "What we do in life echoes in eternity." - Maximus, Gladiator (2000)

Maximus says it to men about to fight and probably die, and it lands because it is about consequence, not comfort. What you do echoes forward, whether or not you're still there to see the echo. Untested code obeys exactly the same rule. It doesn't announce itself as broken the moment it ships; it sits quietly in production, doing something subtly wrong, until it surfaces months later as a production incident or a security hole that gets traced back to a decision nobody remembers making. The arena where that outcome actually gets decided is the test suite, written or skipped, at the moment the code was new, not the sprint demo where everyone nodded because the happy path worked on a shared screen.

### Trust, Then Verify

Test-driven development, applied to AI-assisted work, flips the usual order in a way that's specifically useful here: write the test for what the code should do before the AI agent writes the implementation, so the definition of "correct" exists independently of whatever the agent happens to produce, rather than being reverse-engineered from its output after the fact. Behavior-driven development extends the same idea into plain-language scenarios, "given a user with an expired session, when they request a protected resource, then they should receive a 401 and be redirected to login," which double as both a test specification and a piece of documentation a non-engineer stakeholder could actually read and confirm matches what they meant. Property-based testing goes a step further still: instead of hand-writing individual example inputs, you specify a property that should always hold, "sorting a list, then sorting it again, should produce the same result as sorting it once," and a testing framework generates a large number of varied, often adversarial inputs automatically, checking that the property survives all of them, which catches edge cases no human, or AI agent, reliably thinks to write by hand.

> **PIT STOP:** pick the smallest function in a project you own and write its test first, before touching the function itself. Run the test and watch it fail. That failure is the part people skip, and it is the only proof you have that the test is testing anything at all.

Here is what that actually looks like as real code rather than a description. Say an agent has just handed you a `parse_date` function. The example-based test you would write by hand looks like this:

```python
def test_parse_date_examples():
    assert parse_date("2024-02-29") == date(2024, 2, 29)
    assert parse_date("2024-13-01") is None
```

Both assertions pass. You feel reasonably confident, and you are wrong, because you have confirmed exactly the two cases you already had in mind. The property-based version asks a different question entirely:

```python
from hypothesis import given, strategies as st

@given(st.dates())
def test_parse_date_roundtrips(d):
    assert parse_date(d.isoformat()) == d

@given(st.text())
def test_parse_date_never_raises(s):
    parse_date(s)  # returns a date or None, but never explodes
```

Those eight lines generate hundreds of inputs on every run: leap years, month boundaries, year zero, dates in the far future, and, from the second test, arbitrary garbage strings including empty ones, unicode, and strings that look almost like dates but aren't. The first time I ran something close to this against an agent's date parser, it failed on `"2024-02-30"`, which the function accepted and silently rolled forward to 1 March. Every hand-written example I would have thought to write had passed.

Run both against a function an agent just wrote and it is not redundant. The example test proves the obvious cases work. The property test asks whether the function holds up under pressure it was never explicitly handed, which is exactly the pressure production applies and a hand-written test suite does not. Neither one replaces the other, and skipping the second is how a function that passes every test you wrote still fails on the first real input nobody anticipated.

> "Extraordinary claims require extraordinary evidence." - Carl Sagan, Cosmos, 1980

The right mental posture toward AI-generated code, stated plainly, is to treat it exactly like a pull request from a junior developer you respect but don't yet fully trust: read it, run it, question anything that looks clever without an obvious justification, and never merge purely because it compiled and the happy path worked in a quick manual check. Gao, Tahir, and Liang (2025), in their systematic survey of bug patterns specifically in AI-generated code, catalogue exactly the kinds of failures this posture is meant to catch, patterns that recur across models and contexts rather than one-off flukes, which is precisely why a systematic testing discipline, not vigilance alone, is what actually closes the gap.

Everything this chapter has covered so far tests code an AI agent wrote once. A related but genuinely distinct discipline, agent evaluation, tests the agent's own ongoing behavior across repeated runs, and it's worth knowing the difference rather than assuming your test suite already covers it. Wolfe (2026), writing at Deep (Learning) Focus, lays out the actual shape of that discipline: define what success on a task concretely looks like before you measure anything, build a small, realistic set of tasks the agent will actually be tested against rather than one you invented in five minutes, and configure graders, code-based checks where the output has a verifiable right answer, model-based judges where it doesn't, to score each run automatically rather than eyeballing transcripts by hand. Griciunas (2025), writing at SwirlAI, frames the same discipline as a loop rather than a one-time setup: prototype, define metrics, build evals, run them against a proof of concept, watch real user behavior and production observability once it ships, and feed failing evals straight back into the next round of prompt or harness changes, closing the loop rather than treating evaluation as a step you finish once and move on from. Neither of these replaces the property-based and behavior-driven testing this chapter has already taught. A property-based test asks whether a specific function behaves correctly; an eval asks whether the agent, across a whole realistic task set, is still behaving the way it did last week, a question no single unit test can answer on its own.

The "model-based judges" Wolfe's framework mentions in passing deserve a real name and a real amount of skepticism, because you'll reach for this technique constantly once you know it exists, and it's genuinely useful right up until you trust it more than it's earned. Asking a model to grade its own output, or asking a second, separate model call to grade the first one's, is a documented technique called LLM-as-a-judge, and Zheng, Chiang, Sheng et al. (2023), introducing it formally alongside the MT-Bench and Chatbot Arena benchmarks, found something worth taking seriously before you lean on it: a strong model's judgments agree with human preference roughly as often as two different human judges agree with each other, which sounds reassuring until you read the rest of the paper, because the same judges carry specific, named biases. Position bias favors whichever answer appears first in the prompt. Verbosity bias favors the longer answer even when it isn't the better one. Self-enhancement bias means a model rates its own output, or output from a model in its own family, more favorably than an equally good answer from somewhere else, which is exactly the failure mode you'd hit asking Claude to grade Claude's own homework with no second opinion involved. A later, considerably larger study, Norman, Rivera, and Hughes (2026), evaluated twenty-one judge models from nine different providers against roughly 541,000 individual judgments and reached a blunter conclusion the paper's own title states directly: reliability without validity, meaning a judge model can be highly consistent, giving the same score to the same answer run after run, while still being wrong about which answer is actually better, and consistency is not the same property as correctness no matter how stable the score looks. The practical rule that falls out of both papers is the same one Appendix A's SCRIPT framework already builds in as its Test step: use a model to check a model's work, because it catches real mistakes a human reviewing quickly would also miss, but never let an AI grading its own output, or a same-family sibling grading it, be the last check before something ships. A second, independent verification, a different model, a property-based test, a human who actually reads the diff, is what a judge model's own documented blind spots make necessary, not optional.

None of this disappears once the code ships and everyone's attention moves to the next feature. That's the chapter's actual title, restated directly rather than left as a clever reference: what you do, or fail to do, in the test suite echoes forward, as a production bug six months from now, as a security incident a year from now, as technical debt someone else inherits without ever knowing you made the choice that produced it. The arena is now, while the code is new and the context is still fresh in your head, not later, when it's considerably more expensive to find out.

---

## DRILL

**Objective:** Write a property-based test for a function an AI agent generates, and use it to find an edge case a hand-written example test would have missed.

**Manual Drive:** Ask an AI agent to write a small, non-trivial function (a date parser, a discount calculator with several rules, anything with real edge cases). Write a hand-written unit test covering the obvious cases, confirm it passes. Then write a property-based test expressing an invariant the function should always satisfy, and run it against the same implementation.

**Verification:** If the property-based test finds a failing case, document exactly what input broke the function and why the hand-written test missed it. If it doesn't find one on the first try, deliberately narrow or sharpen the property until it does, since a property-based test that never fails on AI-generated code is worth being suspicious of.

**Auto Cruise:** Ask the same AI agent to fix the function based on the property-based test's failing case, then rerun both tests to confirm the fix actually holds.

**Stretch:** Rewrite the same function's specification as a behavior-driven scenario in plain language, and show it to someone with no programming background to confirm they can actually understand what the function is supposed to guarantee.

---

## NOTES

1. Gao, Tahir, Liang (2025), "A Survey of Bugs in AI-Generated Code," arXiv:2512.05239.
2. Wolfe, C. R. (2026), "Agent Evaluation: A Detailed Guide," Deep (Learning) Focus, cameronrwolfe.substack.com (accessed 2026-08-07 15:20).
3. Griciunas, A. (2025), "Evaluation Driven Development for Agentic Systems," SwirlAI, newsletter.swirlai.com (accessed 2026-08-07 15:20).
4. Zheng, L., Chiang, W.-L., Sheng, Y. et al. (2023), "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena," *NeurIPS 2023*, arXiv:2306.05685.
5. Norman, J. D., Rivera, M. U., Hughes, D. A. (2026), "Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias," arXiv:2606.19544.
6. *Gladiator* (2000), directed by Ridley Scott, DreamWorks Pictures and Universal Pictures. The line is Maximus's, addressed to his cavalry before the opening battle.
7. Sagan, C. (1980). *Cosmos*, episode 12, "Encyclopaedia Galactica." The formulation restates a principle earlier expressed by Laplace and by Marcello Truzzi, and is now generally known in Sagan's wording.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# PART IV: TO ARMS!

> "Fell deeds awake. Now for wrath, now for ruin, and the red dawn. Forth, Eorlingas!" - Theoden, The Lord of the Rings: The Two Towers (2002 film)

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/part-04/part-04-to-arms-opener.png)

### Tools, Projects, and the Road of Building

Theory without hands-on practice is just more content to skim, and this is where that stops being true. Everything Parts I through III built, Linux fluency, engineering discipline, an actual understanding of how these models work and how to speak to them, gets put to use here on real, complete projects, built start to finish rather than described in fragments.

This part also introduces THE BUILD ORDER, a repeatable framework for taking any idea from a problem statement to a running system, and it is meant to become a habit, not a diagram you glance at once. Every project from here to the end of the book, and ideally every project you build afterward, runs through the same four movements this part teaches: understand the situation and mission before writing code, decide execution deliberately rather than by default, handle the administration and logistics of actually shipping something, and keep command and signal clear once it's running. System design stays a human responsibility throughout, even as the actual typing increasingly doesn't.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 19: Choose Your Weapon

**Gist:**

- *One small, real task run across several tools, a walkthrough, not a spec-sheet comparison that ages badly, though a real architecture-and-tradeoffs table earns its place too.*
- *This chapter is deliberately structured to be felt the hard way first: the DRILL has you do the task by hand, in a browser, before any IDE gets to look good by comparison.*
- *Your rule file, MEMORY.md, and CONTEXT.md aren't locked to one tool. Maintain the substance once, adapt the syntax per harness.*

> "You should not have a favorite weapon, nor likes and dislikes. To become over-familiar with one weapon is as much a fault as not knowing it sufficiently well." - Miyamoto Musashi, The Book of Five Rings

A swordsman doesn't win by owning the most expensive sword. He wins by understanding exactly what his weapon is good for, and where it runs out of answers. Choosing among today's AI coding tools deserves that same deliberate, unsentimental comparison, not a decision made by brand loyalty or whichever one a colleague happened to mention first.

### So Many Tools, So Little Time

Rather than compare these tools by spec sheet, which ages badly and tells you less than it seems to, this chapter walks the same small, real task across several of them: adding a rate-limiting middleware to a simple API, complete with configuration, tests, and documentation, small enough to finish in one sitting and complex enough to actually reveal differences in how each tool works. Cursor, built as an editor-first experience with deep inline AI assistance, tends to shine when you want to stay hands-on in the code yourself while the AI works alongside you line by line. Devin Desktop, Cognition's evolution of what used to be Windsurf, leans further toward autonomous, longer-running task execution, closer to handing off a well-scoped piece of work and checking back once it's done. VS Code, with whichever AI extension you've configured into it, is the most neutral, most customizable base of the group, powerful precisely because it doesn't force a single opinionated workflow onto you. Claude Code, a terminal-native agent, tends to excel at exactly the kind of broad, multi-file, systemic work this book has spent its first eighteen chapters preparing you to review critically, since its natural mode is doing a lot at once, which is a strength only if you're actually checking its work at the pace it produces it.

It's worth being precise about what actually differs underneath these tools, not just how they feel to use, because the underlying architecture is what predicts how a tool will behave on an unfamiliar task, long after this chapter's specific product names have been superseded by whatever replaces them. Three real architectural categories cover nearly everything on the market: editor-integrated tools, Cursor and VS Code-with-an-extension both fit here, run as a fork of or plugin into a full IDE, with the AI woven directly into the same window as your file tree, your terminal, and your diff view, which is exactly why they excel at fast, line-by-line, stay-in-the-loop editing. Terminal-native agents, Claude Code being the clearest example, run as a CLI process with direct, unmediated access to your actual shell, meaning they can genuinely run your test suite, chain shell commands, and operate across an entire repository the way a human at a terminal would, rather than being confined to what an editor's own plugin API exposes to them. Cloud-hosted autonomous agents, Devin Desktop's lineage, run the actual agent loop on infrastructure you don't control at all, checking out your repository into an environment you don't see directly and reporting back once a scoped task is done, trading moment-to-moment visibility for the ability to genuinely work unattended on something long-running while you do something else entirely.

There's a detail worth knowing before you get attached to any one editor-integrated tool as though it were a fully independent product, because it changes how you should read "which IDE is best" as a question. Cursor is a fork of VS Code. So is Windsurf, and so are most of the other editor-integrated AI tools currently competing for your attention. VS Code itself is Microsoft's own open-source editor, and forking it legally and technically means every one of these tools inherited Microsoft's own engine, extension architecture, and a great deal of its underlying plumbing rather than building an editor from scratch. That's not a criticism, forking a good, freely licensed foundation instead of reinventing it is exactly the kind of engineering judgment this book has argued for since Part I, but it does mean the real competition between these tools is happening one layer up, in the AI integration and the workflow wrapped around a shared editorial core, not in the editor itself. It also means the money has a funny way of finding its way back to the same place: a fork built on VS Code, running on cloud infrastructure that's frequently Microsoft's own Azure underneath a reseller or a partnership agreement, means a developer paying for "the competitor" is often still, one or two steps removed, paying into the same ecosystem they thought they were avoiding. Knowing that doesn't change which tool you should pick for a given task. It does mean you should stop treating "which IDE" as a question with a permanently different answer than "who actually benefits from my subscription," because on the editor-integrated side of this table, those two questions are more related than they look.

**TABLE 19.1: AI Coding Tools Compared**

| Tool | Tradeoffs |
|---|---|
| Cursor (editor-integrated fork) | Fast, inline, stay-in-the-loop editing; you see every change land in context as it happens. Confined to what its own forked editor exposes; less natural for genuinely long-running, unattended, multi-hour work |
| VS Code plus an AI extension (editor-integrated, unbundled) | Maximum customizability, no single opinionated workflow forced on you, works with whichever specific AI backend you prefer. That same flexibility means more setup and more decisions before it does anything useful, versus a tool that ships one clear opinion |
| Claude Code (terminal-native CLI) | Direct, unmediated shell access; genuinely runs your tests, chains real commands, reasons across a whole repository. Its natural mode is doing a lot at once, which is only a strength if you're actually reviewing at the pace it produces, per this book's entire Part II argument |
| Devin Desktop (cloud-hosted autonomous agent) | Can work genuinely unattended on a well-scoped task for an extended stretch while you do something else. Less moment-to-moment visibility into what it's actually doing while it works, which raises the stakes on scoping the task correctly up front |

Treat that table the way this chapter's own Gist already warns you to treat any tool comparison: a snapshot of architecture classes that will outlive today's specific product names, not a permanent leaderboard. A brand-new tool showing up after this book is printed will still be one of these three architectural shapes, or a genuine fourth one worth naming on sight, and knowing the shape is what lets you place it instantly instead of starting the evaluation from zero.

> **PIT STOP:** give the same one-paragraph task to two different assistants, word for word, and diff the results. You are not looking for which is better. You are looking for where they disagree, because that is where you are going to have to make the call yourself no matter which one you keep.

This is the point to stop reading about it and run the comparison yourself, so here is the exact task I use, small enough to finish in twenty minutes per tool and real enough to separate them. Take a Flask or FastAPI endpoint you already have and add rate limiting to it, with one deliberate ambiguity left in the brief: "limit this endpoint to a reasonable number of requests per client." That word, reasonable, is the whole experiment. Give every tool the identical sentence, plus access to the same repository, and change nothing else.

What comes back sorts the tools into three groups faster than any feature table will. Some ask what "reasonable" means, and what "per client" means when the traffic is behind a load balancer and every request arrives with the proxy's IP. Some pick a number, write it as a literal in the middle of a decorator, and tell you it is done. And some pick a number, write it into config with a named constant, and say in the summary that they assumed sixty requests per minute keyed on the authenticated user ID and that you should confirm. Those three behaviors are not a ranking of intelligence. They are a ranking of how much of your own judgment each tool expects to be handed versus how much it will quietly supply on your behalf, and which of those you want is a genuine preference rather than a correct answer.

Four things are worth writing down as you go, one line each, per tool. Whether it read your existing conventions before writing anything, or wrote first and reconciled after. Whether the ambiguity produced a question or a guess. Whether the code it produced is where you would have put it, or somewhere the tool found convenient. And whether, when you ask it afterward to explain why it chose that limit, the explanation is a real chain of reasoning or a fluent restatement of the code it already wrote. That last one is the most revealing and the least discussed, and once you have seen the difference twice you will not confuse them again.

> "You never really understand a person until you consider things from his point of view, until you climb into his skin and walk around in it." - Atticus Finch, Harper Lee's To Kill a Mockingbird

Before any of that comparison, though, there's a harder, less comfortable exercise worth doing first, because it's the only way to actually feel why an IDE earns its keep instead of taking that claim on faith. Open a plain browser tab to any general-purpose LLM chat interface, with no editor integration at all. Ask it to write you a small multi-file feature. Now do everything by hand: open a terminal, create each file it described one by one, paste the code in manually, save, switch to a separate file explorer window to confirm the files actually landed where you expected, switch back to the browser to copy the next piece, and run the result from the terminal to see if it works. Do this for a real, moderately involved task, not a one-liner. It will be slow, it will be tedious, and you will lose track of which file you already updated at least once. That friction is not incidental. It's the exact gap an IDE with integrated AI assistance closes: file context the tool already has instead of you re-explaining it, changes applied directly instead of copy-pasted by hand, and a single window instead of three. Feeling that gap yourself, once, is worth more than being told about it, and it's why the DRILL below asks you to do the browser-and-terminal version before any tool comparison at all.

This landscape's actual trajectory, not just its current member list, is worth knowing too, since it tells you what to watch for in whatever tool shows up next. Sager, Meyer, Yan et al. (2025), surveying the broader field of agents for computer use, not just coding tools specifically, identify a real, structural shift already underway: away from agents built primarily on reinforcement learning toward agents built primarily on foundation-model reasoning, with a unifying taxonomy spanning how an agent perceives its environment (screenshots, HTML, accessibility trees), how it acts (mouse, keyboard, direct code execution), and how it reasons and learns. Every specific tool named in this chapter is one point in that larger, still-moving trajectory, which is exactly why this chapter has taught you to evaluate the trajectory's shape, foundation-model reasoning over narrow reinforcement learning, broader action modalities over narrower ones, rather than memorize this year's specific leaderboard.

This chapter also pays off Chapter 12 directly, and it's worth being explicit about why that matters practically rather than just architecturally. The rule file, the MEMORY.md, and the CONTEXT.md you write for a project are not locked to whichever single tool you happened to be using when you wrote them. `CLAUDE.md`, `.cursor/rules`, and the various agents.md-style conventions the different tools support all read from broadly the same underlying idea, project identity and standing instructions, expressed in whatever specific filename or syntax a given tool expects. Maintain the substance once, adapt the specific file for whichever tool you're currently running, and your investment in good project documentation survives a future tool switch instead of evaporating the moment you change harnesses, which, given how fast this landscape moves, you should expect to do more than once.

---

## DRILL

**Objective:** Feel the manual, browser-and-terminal workflow's real cost before comparing IDEs, then build the same small, real feature using two different AI coding tools.

**Manual Drive:** First, do the hard version: design a small, well-scoped feature (a rate limiter, a caching layer, an input validator, anything with real edge cases), and build it entirely through a plain browser LLM chat with no editor integration, copying every file by hand through a terminal and a separate file explorer window, the way this chapter's opening exercise described. Time it. Then implement the same feature using one real AI coding tool, following its natural workflow, and implement it again from scratch using a second, meaningfully different tool.

**Verification:** Compare both implementations against your requirements note directly, and note any place either tool quietly made a decision you hadn't specified, and whether that decision was reasonable or something you'd have wanted to make yourself.

**Auto Cruise:** This chapter's whole exercise is already Auto Cruise in both directions; use the comparison itself as your evidence. Write a short, honest note on which tool you'd choose for this specific kind of task going forward, and why, based on what you actually observed rather than reputation.

**Stretch:** Take the same rule file you'd use for this project and adapt it, in substance rather than exact syntax, for both tools you tested, and confirm each tool actually reads and respects it.

---

## NOTES

1. Sager, P.J., Meyer, B., Yan, P. et al. (2025), "A Comprehensive Survey of Agents for Computer Use: Foundations, Challenges, and Future Directions," arXiv:2501.16150.
2. Musashi, M. (1645). *The Book of Five Rings*, the Water Book. Quoted in common English translation.
3. Lee, H. (1960). *To Kill a Mockingbird*. J. B. Lippincott & Co. The line is Atticus Finch's.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 20: I Am the Architect

**Gist:**

- *THE BUILD ORDER, the book's central reusable framework: Situation and Mission, Execution, Administration and Logistics, Command and Signal.*
- *Monolith versus microservices (with a real Strangler Fig migration worked example), the CAP theorem, Amdahl's Law on parallel work, the database decision table, and file-format literacy are all real decisions here, not defaults to accept from an AI agent.*
- *The rest of the system-design vocabulary an AI agent will use casually and expect you to follow: storage systems, consistent hashing, quorum, bloom filters, API design essentials, and when asynchronous processing (message queues, event brokers, pub/sub) is the right call instead of the over-engineering Chapter 9 warned against.*
- *This chapter's spine line, carried through the rest of the book: AI can be the carpenter, but you have to remain the architect.*

> "I can only show you the door. You're the one that has to walk through it." - Morpheus, The Matrix (1999)

The Architect, in *The Matrix*, is the one entity in that entire system whose job is understanding the whole structure well enough to design it, even while everything running inside it, including increasingly capable agents, executes the details. That division of labor, someone has to actually hold the whole shape in mind, is exactly the argument of this chapter, and it's the argument the rest of Part IV is built on top of. AI can gather requirements with you, suggest a stack, draft a data model, even flag its own uncertainty. It should not be the one deciding, unsupervised, what your system's architecture actually is. That decision stays explicitly, deliberately human.

### Draw It Before You Build It

This chapter's title is worth saying to yourself until it stops sounding like a boast and starts sounding like a job description. Its spine is a framework I relied on across real projects long before this book existed, and it's built, on purpose, on the shape of a military five-paragraph order, because that format exists for exactly this reason: forcing a decision-maker to actually think through a mission before executing it, in a fixed sequence that's hard to skip steps in accidentally. I've named it THE BUILD ORDER, with a second, lighter resonance for anyone who'll also recognize the phrase from strategy games, and the two full project walkthroughs in Chapters 21 and 22 explicitly use it as their actual planning document before a line of code gets written, so the framework gets practiced on a real project rather than read once and set aside.

**Situation and Mission** comes first, and it is treated here as load-bearing, not a formality to rush past on the way to the actually interesting work. What problem, specifically, are you solving, for whom, and why now. What does "done" actually mean, stated concretely enough that you'd recognize it the moment you reached it. This is the requirements document, written down properly before any code exists, and skipping it is the single most common reason a technically well-built system ends up solving the wrong problem extremely well.

**Execution** is where the actual technical decisions live: the stack, language, framework, database, chosen for reasons specific to this project rather than because an AI agent suggested it first (Appendix C's landscape survey exists precisely so you have grounds to evaluate that suggestion rather than accept it by default); the monolith-versus-microservices decision, treated below as its own real question rather than just Chapter 9's cautionary example; the data model; what work can genuinely run in parallel versus what has a real, unavoidable dependency and must happen serially, a distinction that matters enormously once you're coordinating multiple people or multiple AI agents on the same project at once; and a rough, honest estimate of how long this actually takes, stated as a range and a confidence level rather than a single confident-sounding number. A single-point estimate you were never actually sure of is worse than a range that admits what you don't yet know, and asking yourself "what would have to be true for this to take twice as long" is a better estimation habit than asking an AI agent for a number and writing it down uncritically, since the agent's estimate carries exactly the same false confidence its code does until you've checked it.

**Administration and Logistics** covers everything that has to be decided for a project to actually ship rather than just exist as working code on someone's laptop: open source or closed, decided against the actual requirement rather than by default reflex either direction; repository creation and setup, applying Chapter 11's structure for real this time rather than as an exercise; permissions and collaborator access, applying Chapter 17's governance thinking to your own team rather than a hypothetical one; and where this actually deploys, applying Chapter 7's infrastructure literacy to a genuine decision instead of a drill.

**Command and Signal** closes the framework: who owns which decisions, with architecture staying explicitly the human's call, per this chapter's spine line below; how progress and problems actually get communicated, which is Chapter 12's documentation discipline in practice; and how the system reports its own health once it's live, logging and monitoring, the actual "signal" a running system needs to send back to the humans responsible for it.

> **PIT STOP:** take one real feature request you've received or invented, and write its Situation and Mission section in under five sentences, ending with a concrete, checkable definition of "done." If you can't state "done" concretely, that's the actual gap, not a formality you can skip.

Translating a stakeholder's plain-English requirement into something concrete enough to build from is a skill in its own right, worth seeing worked rather than just asserted. A stakeholder says, "we need a way to know which customers are at risk of leaving." That sentence alone is not a specification. Turning it into one means asking, and answering: what data actually indicates risk (support ticket volume, usage decline, contract renewal date approaching), what data model captures that (a customer table, a time-series of usage events, a computed risk score updated on some schedule), what service boundary this lives in (a standalone risk-scoring service, or a module inside an existing customer-data application), and what API contract exposes it to whatever will actually consume the answer (a dashboard, an alert, a sales team's CRM). The plain-English requirement and the technical specification are not the same document, and the translation between them is exactly the kind of judgment call this book keeps insisting an AI agent should assist with, not make unsupervised.

Monolith versus microservices deserves its own real decision here, not just a repeat of Chapter 9's cautionary tale about an AI agent over-architecting a simple notes app. Splitting a service into microservices is genuinely justified by independent scaling needs, one component under dramatically heavier load than the rest, independent deploy cadence, one team needs to ship daily while another ships monthly, and genuinely separate teams with genuinely separate ownership boundaries. It is not justified by aesthetics, by "that's what big companies do," or by wanting your resume to say you've worked with microservices. A monolith, well-organized internally so a future split remains possible if it's ever genuinely warranted, is the correct default for nearly everything a reader of this book will actually build, and the structural pattern from Chapter 11 you choose inside that monolith should follow the same deliberate logic: feature-based organization when teams own independent features, a layered or domain-driven design approach when the business logic itself is genuinely complex and benefits from explicit isolation, and a monorepo specifically when several applications must ship in lockstep with each other and the coordination cost of separate repositories would outweigh the benefit.

When a monolith genuinely has outgrown itself, the Strangler Fig pattern is the right way to split it, worth seeing as a real worked example rather than an abstract name. Picture an airline booking system that started, correctly, as one monolith and has now genuinely earned a split: Flight, BookingManagement, PassengerNotification, and LoyaltyProgram are each real, independent bounded contexts with different scaling needs (notification volume has nothing to do with booking volume) and different teams. The pattern's actual mechanism, and the reason it's named after a fig vine that grows around a host tree until the host is no longer structurally needed, is that you never do a big-bang rewrite. You stand up the new BookingManagement service alongside the existing monolith, route only booking-related requests to it through a thin façade (an API gateway or a reverse-proxy rule), and let the monolith keep handling everything else, unchanged, while you migrate one bounded context at a time. Each extracted service gets its own deployment pipeline and, critically, contract tests (tools like Pact are built for exactly this) that verify the new service and the still-shrinking monolith agree on the shape of the data crossing between them, so a schema change on one side can't silently break the other. The monolith only gets decommissioned once every bounded context has been strangled out of it, not before, which is precisely what makes this safer than a rewrite: the system stays fully working, in production, at every single point in the migration. Plutarch raised the same question about a literal ship two thousand years before anyone wrote a line of code: if the Athenians replaced every single plank of Theseus's ship, one at a time, over years, as each one rotted, is it still the same ship by the time the last original plank is gone. The Strangler Fig migration is that paradox made operational rather than philosophical, and it resolves the same way a working engineer actually needs it to resolve: the system's identity was never in any single plank, or any single bounded context, it was in the contract the whole vessel keeps honoring with the people depending on it, staying afloat, staying itself, the entire time the replacement happens underneath.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-20/monolith-vs-microservices.drawio.png)

**Figure 20-1: The Strangler Fig Pattern**

Two more concepts belong in this chapter's toolkit, because "system design" without them is missing real, foundational vocabulary. The CAP theorem, proven formally by Gilbert and Lynch (2002) from a conjecture Eric Brewer first stated in 2000, says a distributed data store can guarantee at most two of three properties at once: Consistency (every read sees the most recent write, everywhere), Availability (every request gets a response, even during a failure), and Partition tolerance (the system keeps working even when network communication between its own nodes breaks). Since a real distributed system has to tolerate network partitions, the actual choice CAP forces on you is between consistency and availability when a partition occurs, not a free choice among all three. A banking ledger typically chooses consistency, an inconsistent balance is worse than a temporarily unavailable one; a shopping cart typically chooses availability, letting you keep adding items during a partition and reconciling afterward is worse for the business than refusing the request outright. Knowing which side of that tradeoff your specific system needs, before an AI agent picks a database and a replication strategy for you, is exactly the kind of architectural decision this chapter insists stays human.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-20/cap-theorem-triangle.drawio.png)

**Figure 20-2: The CAP Theorem**

CAP only describes what happens during an actual network partition, and partitions are rare, most of the time your system is running normally, and there's still a real consistency-versus-latency tradeoff to make even then. Abadi (2012) named this gap and proposed PACELC as the fuller picture: if a Partition happens, choose between Availability and Consistency, exactly CAP's own tradeoff, Else, when the system is running normally with no partition, choose between Latency and Consistency instead, since returning the fastest available answer and returning the most up-to-date answer are still in tension even when every node can talk to every other node. A system that replicates writes synchronously to every replica before acknowledging one is choosing consistency over latency on the "else" side; a system that acknowledges a write after the first replica and lets the rest catch up asynchronously is choosing latency over consistency. Most real distributed databases make this second choice too, quietly, in their default configuration, and knowing to ask about it is the difference between discovering your database's actual consistency guarantees in the documentation and discovering them in an incident review.

Parallel versus serial work, planted earlier in this chapter's Execution section, has a real, named limit worth knowing rather than assuming more parallel workers always means proportionally more speed. Amdahl's Law, formalized by Gene Amdahl in 1967, states that a task's maximum possible speedup from parallelizing it is bounded by the fraction of that task that's genuinely parallelizable, no matter how many workers, cores, or agents you throw at the parallel portion. If twenty percent of a task is inherently serial (one step has to finish before the next can start, a database migration before the code that depends on its new schema, for instance), then even infinite parallel capacity on the remaining eighty percent caps your total speedup at five times, not the "just add more agents" intuition an AI agent will sometimes reach for when planning a multi-step task. This is the same discipline Chapter 26 applies to scaling infrastructure, applied here one level up, to planning the work itself: identify the genuinely serial dependency first, and don't expect parallelizing everything around it to fix the bottleneck that dependency actually is.

CAP, PACELC, and Amdahl's Law are all about how a system behaves once its major shape is already decided, a distributed store's consistency tradeoff, a parallel workload's real ceiling. Choosing what kind of database that shape is actually built on is its own decision, one level upstream of all three, and it deserves the same deliberate treatment, because "just use whatever the AI suggested" is exactly the kind of default this book keeps warning against. Choosing among database types is a decision table, not a popularity contest, and the right question is never "which database is best" but "which one matches what this specific data actually needs to do."

**TABLE 20.1: Database Types**

| Database type | Use case |
|---|---|
| Relational (Postgres, MySQL) | Data is genuinely structured and related across tables, and transactions (all-or-nothing operations across multiple changes) actually matter |
| Document (MongoDB) | Schema is flexible or evolving, and structure is naturally nested; forcing it into rigid tables would cost more than it gains |
| Key-value (Redis) | Relationships between records genuinely don't matter and pure speed does; caching and session storage are the classic cases |
| Columnar (Snowflake, ClickHouse) | Analytics at genuinely large scale; less likely to be this book's typical reader's first need, but worth knowing exists before discovering it after building something that should have used one |
| Graph (Neo4j) | The relationships between your data are themselves the actual product, not an incidental detail; fraud detection networks and recommendation engines are common real examples |
| Vector (Pinecone, Chroma, Weaviate) | You need embeddings and similarity search, "things like this" rather than "things that exactly match this"; the storage layer underneath most retrieval-augmented generation systems |
| Time-series (InfluxDB, TimescaleDB) | Data arrives stamped with time and the questions you'll ask are almost always about a range or a trend, sensor readings, metrics, prices, not a single record |
| Search (Elasticsearch, OpenSearch) | The core access pattern is full-text or fuzzy search across large volumes of text, not exact-match lookups a relational index already handles well |

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-20/database-decision-tree.drawio.png)

**Figure 20-3: The Database Decision Tree**

> "If I have seen further, it is by standing on the shoulders of Giants." - Isaac Newton, letter to Robert Hooke, 1675

Once you know which database type you actually need, two more decisions sit directly on top of it and get skipped just as often. The first is caching: whether, and how, to keep a copy of frequently-needed data somewhere faster than the database itself.

**TABLE 20.2: Caching Patterns**

| Caching pattern | Function |
|---|---|
| Cache-aside | The application checks the cache first; on a miss, it reads the database itself and writes the result back to the cache. Choose it when you want full, explicit control over what gets cached and when; the default, simplest pattern for most applications |
| Read-through | The cache sits in front of the database and handles the miss itself, fetching and storing before returning. Choose it when multiple services share the same caching logic and shouldn't each reimplement it |
| Write-through | Writes go to the cache first, which immediately writes through to the database before acknowledging. Choose it when strong consistency between cache and database matters more than write latency |
| Write-back | Writes go to the cache first and reach the database asynchronously afterward. Choose it when writes are frequent enough that the database can't keep up synchronously, and briefly stale data on failure is an acceptable tradeoff |
| Cache stampede protection | Only one request is allowed to actually reload an expired key; the rest wait or serve stale data briefly. Choose it when a single hot key expiring under high concurrent traffic could otherwise send a flood of identical requests straight to the database at once |

The second is indexing: telling the database in advance which lookups deserve to be fast, since an index speeds up exactly the queries it was built for and slows down every write that now has to keep it current.

**TABLE 20.3: Database Index Types**

| Index type | Tradeoffs |
|---|---|
| B-tree (the default in most relational databases) | Equality and range queries, sorted lookups. Larger and slower to write than a more specialized index built for one narrow query shape |
| Hash | Exact-match lookups only. No range queries, no sorting, no partial-key search at all |
| Composite | Filtering on multiple columns together in a fixed, known order. Column order matters; a query that skips the first indexed column gets no benefit from the rest |
| Full-text | Keyword and search-as-you-type queries over text columns. Heavier to build and maintain than a plain index, and language-specific tokenization adds real complexity |
| Partial | Queries that only ever touch a small, known subset of rows (an `is_active = true` filter, for instance). Only helps the specific condition it was built around, nothing else |

Picking the wrong index type doesn't just fail to help, a composite index built in the wrong column order, or a full index built where a partial one would do, adds real write overhead for a query pattern that will never actually use it, which is why this decision belongs in the same deliberate category as the database-type table above, not an afterthought added once a query is already slow in production.

Database type, caching, and indexing all govern how data behaves once it's inside your system. What shape it takes on its way in or out, the actual file format, deserves the same discipline, and the test worth internalizing is simple to state and easy to forget under deadline pressure: don't ask what format a file is, ask who or what reads it next, and what they actually need from it. A `.csv` file destined for a spreadsheet or a quick pandas load wants simple, flat, tabular structure. A `.json` file moving data between two services wants nested structure that survives serialization cleanly. A `.parquet` file serving large-scale analytics wants columnar storage optimized for exactly the kind of aggregation queries analytics workloads run. A `.pdf` wants to be read by a human and to look identical everywhere it's opened. Source files, `.py`, `.md`, and the like, want to be read and changed by a person or an agent, not merely rendered. The same underlying information looks different depending on this one question, and getting the answer wrong produces files that technically hold the right data and are nonetheless the wrong shape for what actually needs to happen to them next.

That same "who reads this next" question scales up to the storage layer itself, not just the file format sitting on top of it, and the vocabulary is worth having before an AI agent picks a storage backend for you without your ever noticing there was a decision to make.

**TABLE 20.4: Storage Systems**

| Storage type | What it's actually for |
|---|---|
| Block storage (an EBS volume, a VPS's own disk) | Raw, fixed-size chunks a server's operating system formats and manages itself, exactly what a database's own files sit on; fast, low-level, tied to one server at a time |
| File storage (NFS, a shared network drive) | A familiar folder-and-file hierarchy, shared and accessed by multiple machines at once, the right choice when several services genuinely need to read and write the same files concurrently |
| Object storage (Amazon S3, Cloudflare R2) | Whole, immutable objects addressed by a key rather than a file path, no folder hierarchy to manage, built for durability and near-infinite scale, the default home for user uploads, backups, and static assets |
| Distributed file system (HDFS, Ceph) | File storage's own semantics, stretched across many machines so no single disk failure loses data and no single machine's capacity caps the whole system; the layer underneath large-scale data processing before object storage largely replaced it for new systems |
| Data lake (built on object storage, catalogued with a tool like AWS Glue or Apache Iceberg) | Raw data of every shape, structured, semi-structured, unstructured, kept in its original form rather than forced into a schema up front, queried and structured later by whatever actually needs to read it, the opposite instinct from a relational database's schema-first discipline |

The pattern across all five rows is the same one this chapter keeps returning to: the right storage layer is the one that matches what actually needs to happen to the data next, not the one that sounds most impressive in a system-design interview.

> **PIT STOP:** pick one project, real or planned, and fill out this chapter's database decision table honestly against its actual data, then write one sentence ruling out the alternative you're most tempted to default to out of habit.

Every decision so far in this chapter has been about where data lives and what shape it takes. Sometimes what your data actually needs goes a level deeper still: not just the right storage engine, but an explicit, shared vocabulary for what things mean and how they relate to each other, not merely where they physically live. This is the territory of ontologies and knowledge graphs, and I've built exactly this kind of system directly, in my own work on veritas-aidb, an ontology-aware, polyglot dataops architecture built around the recognition that different data genuinely needs different storage, and that data's meaning and relationships are frequently as important a design concern as its storage format. When your data's actual value lies in what it means and how it connects, not just where it's parked, an ontology-aware approach answers a question a decision table of database types alone can't.

There's a practical, buildable bridge from that idea to something you can run against your own codebase today, and it's worth naming directly rather than leaving it abstract: turning the codebase itself into a navigable knowledge graph, using a tool like Graphiti, tracking entities, their relationships, and how those relationships changed over time. Once that graph exists, an agent, or a person, can ask "what actually touches this module, and why," and get a real, structured answer, instead of grepping and guessing, which is the concrete, working answer to the shallow-search problem Chapter 12 raised and didn't fully resolve on its own.

Ontology is only one piece of a much wider data stack an AI system actually depends on, and it's worth naming the whole stack once so the individual pieces stop sounding interchangeable:

**TABLE 20.5: The Data Stack**

| Concept | Function |
|---|---|
| Ontology | Shared vocabulary for what things mean and how they relate (Neo4j) |
| Processing layer | Distributed processing across a dataset too large for one machine (Spark) |
| Data pipeline | Scheduled movement and transformation of data between systems (Airflow) |
| Entity | The canonical record for a real-world thing, a customer, a product (Salesforce) |
| Semantic layer | A consistent business-meaning layer over raw tables, what "revenue" actually means, everywhere (Looker) |
| Orchestration | Coordinating multi-step workflows and their dependencies (Prefect) |
| Metadata | Data about the data itself, structure, lineage, ownership (Apache Atlas) |
| Schema | The enforced structure a record must conform to (Avro) |
| Observability | Detecting when data quietly stops looking like it should (Monte Carlo) |
| Storage layer | Large-scale storage and query execution (Snowflake) |
| Data modeling | Designing how entities and relationships are actually represented (ER/Studio) |
| Data lineage | Tracing exactly where a given piece of data came from and what touched it (OpenLineage) |

None of these named tools are an endorsement over their competitors, they're one concrete example apiece so the concept isn't left abstract. The point worth carrying forward is narrower: an AI system that looks like "just a model" is usually sitting on top of most of this stack, and knowing the stack exists is what lets you diagnose a bad answer as a data problem instead of assuming the model itself is at fault. Taken together, that table is what a team means when it says DataOps: treating the reliability, lineage, and quality of the data flowing through all of it with the same operational discipline Chapter 24 teaches for shipping code, monitored, versioned, and owned, rather than left as an unmanaged pile of pipelines nobody's watching until a report quietly comes out wrong.

Zoom back out from that data stack to the system built on top of it, and a handful of further system-design terms are worth knowing by name even at this book's introductory depth, since an AI agent will use them casually and you should be able to tell whether it's using them correctly. Idempotency means an operation produces the same result no matter how many times it's repeated, the exact property Chapter 22's feed-polling task was deliberately designed around, essential for anything that might be retried after a network failure. A circuit breaker stops calling a failing downstream service after enough consecutive failures, instead of hammering it and making the failure worse, tripping back to normal only after a cooldown confirms the service has recovered. Backpressure is a system's way of signaling upstream that it's overwhelmed and needs incoming work slowed down, rather than silently dropping requests or crashing. Sharding splits a large dataset across multiple database instances by some key (a user ID range, a region), distinct from replication, which copies the same data to multiple instances for redundancy rather than splitting it. Consensus and leader election are the mechanisms distributed systems use to agree on a single source of truth (which node is currently in charge) even when individual nodes can fail or disagree, the actual machinery underneath a database cluster's failover behavior. And a service mesh (with a sidecar proxy attached to each service) handles cross-cutting concerns, retries, encryption, observability, uniformly across every service in a microservices architecture, rather than reimplementing them inside each one. Four more terms round out this same vocabulary. Consistent hashing solves a narrower but common problem inside that sharded world: when the number of nodes in a cluster changes, adding or removing a server, it remaps only a small fraction of existing keys to a new node instead of reshuffling almost everything, the specific property that makes horizontal scaling of a cache or a database cluster survivable rather than a full re-migration every time capacity changes. Quorum is the vote count a distributed system requires before it accepts a read or a write as valid, commonly more than half the nodes in a cluster, and it's the actual mechanism underneath a claim like "this system tolerates one node failing without losing data," not a vague promise. A bloom filter is a small, deliberately lossy structure that can say "this key is definitely not in the set" with certainty and "this key is probably in the set" with a tunable false-positive rate, trading a little accuracy for a large reduction in expensive lookups, the trick a database uses internally to avoid checking disk for a key that was never written in the first place. And a service registry is what makes any of this possible without hardcoding IP addresses everywhere: services register their own location on startup and deregister on shutdown, so the rest of the system can always ask "where is the current PassengerNotification instance right now" and get a correct answer, even after an auto-scaling event has replaced half the fleet. None of these need to be mastered here. All of them are worth recognizing on sight, the same driver-level competence this book has argued for since Chapter 1.

Idempotency belongs to a broader family of API decisions worth naming together, since an AI agent will pick a default for each one the moment it scaffolds an endpoint, whether or not its default is what your system actually needs. Versioning, a `/v1/orders` path or a version header, decides how you change an API's shape later without breaking every client already integrated against the old one; skip it and your first breaking change becomes a coordinated outage instead of a routine deploy. Pagination, cursor-based or offset-based, decides whether a request for "all orders" returns ten records or ten million; skip it and a client's first real production dataset is the moment your endpoint times out. And structured error handling, a real error code and a message a caller can act on, rather than a bare 500, decides whether a client, human or AI agent, can actually tell what went wrong and correct it, versus getting an opaque failure it can only retry blindly, the same fluent-but-wrong failure mode Chapter 8 already warned against, now on the server's side of the conversation.

Chapter 9 used a message queue as the textbook example of an AI agent over-architecting a simple notes app, and that framing was correct for three users and one shared feature. It's worth being equally precise about the other side of that same coin: once a real event needs to reach multiple independent consumers, or a slow task genuinely shouldn't block the request that triggered it, asynchronous processing stops being a YAGNI violation and becomes the actual right answer, and it's worth knowing the specific shapes that pattern takes rather than treating "add a queue" as one undifferentiated fix.

**TABLE 20.6: Asynchronous Processing Patterns**

| Pattern | When it's the right call |
|---|---|
| Message queue (RabbitMQ, Amazon SQS) | One producer, one consumer, work that must happen but doesn't need to happen synchronously, an order confirmation email after checkout, a report generated after a user requests it |
| Event broker / event bus (Kafka, Amazon EventBridge) | One event needs to reach several independent consumers who don't know about each other, an order-placed event that a shipping service, an analytics pipeline, and a loyalty-points service all need to react to separately |
| Pub/sub | The general pattern underneath both rows above: publishers emit events without knowing who, if anyone, is listening, and subscribers register interest in a topic without knowing who published it, the decoupling that lets a new consumer get added later without touching the producer's code at all |
| Background job / task scheduler (Celery Beat, cron) | Work that has to run, but on your system's own schedule rather than in response to a live request, Chapter 22's feed-polling task is exactly this pattern, worked in full |
| Stream processing (Kafka Streams, Apache Flink) | The data itself is a continuous, unbounded flow rather than discrete jobs, and you need to compute something over it, a running total, a rolling average, an anomaly flag, as it arrives, not in a nightly batch |

Reach for any of these only once profiling or a genuine multi-consumer requirement has actually shown you need one, the same discipline Chapter 26 applies to caching. Reaching for one by default, the way the AI agent in Chapter 9's cautionary example did, adds a broker to operate, a new failure mode (a consumer falling behind or dying silently), and a debugging story that's considerably harder to reason about than a function call, for a problem you may not actually have yet.

If what you're actually architecting has a language model somewhere inside it, the same decision-table discipline applies to a specific set of components a plain web application doesn't need, and skipping any one of them is exactly how a working demo turns into an unreliable, unaffordable, or unsafe production system.

**TABLE 20.7: Production LLM Architecture**

| Component | Function |
|---|---|
| API gateway | Single entry point that authenticates requests and rate-limits before they ever reach a model. Skip it and any client can hammer your most expensive resource directly, with no throttle |
| Load balancing | Spreads inference requests across multiple model-serving instances. Skip it and one overloaded instance times out while others sit idle |
| Caching layer | Stores responses to repeated or near-identical prompts. Skip it and you pay full inference cost for the same question every single time it's asked |
| Model serving | Routes each request to the right-sized model for its actual complexity. Skip it and every query, trivial or not, runs on your most expensive model by default |
| Vector database | Stores embeddings for retrieval-augmented generation, Chapter 22's retrieval layer at production scale. Skip it and RAG has nothing to actually retrieve from, and the model falls back on what it was trained on, not your data |
| Queue and async processing | Lets long-running generation happen off the request-response cycle. Skip it and a slow generation blocks the client connection until it times out |
| Observability and monitoring | Tracks latency, token usage, and failure rate per request. Skip it and a quality regression or a cost spike goes unnoticed until someone complains or the bill arrives |
| Security and guardrails | Validates input and filters output for unsafe content, per Chapter 10 and Chapter 17. Skip it and the system trusts a prompt the same way it would trust a form field, exactly the mistake Chapter 10 warns against |
| Reliability and resilience | Retries, circuit breakers, and a fallback model when the primary one fails. Skip it and one upstream provider outage takes your entire product down with it |
| Cost optimization | Deliberately matches model size and context to what the task actually needs, Chapter 16's own discipline applied at the architecture level. Skip it and the Chapter 16 and Chapter 30 pattern repeats: nobody chose the spend, it just accumulated |

Build-versus-buy is worth a first pass here, with the deeper scaling question deliberately held for Chapter 26: does this specific problem genuinely require custom-built software, or does an existing tool already solve it well enough that building your own version would be reinventing something, badly, at real opportunity cost. Plant that question now; Chapter 26 answers the scaling half of it once you've actually built and run something real enough to reason about honestly.

Which leaves this chapter's actual spine line, the one worth carrying through the rest of the book: AI can be the carpenter, but you have to remain the architect. A carpenter, however skilled, builds what the plans specify. The plans, the actual shape of the thing, what it's for, how its pieces relate, what happens when it's put under real load, stay a human responsibility, and that responsibility is precisely what THE BUILD ORDER exists to help you exercise deliberately, on every project from here forward.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-20/the-build-order-flowchart.drawio.png)

**Figure 20-4: The Build Order**

---

## DRILL

**Objective:** Run a real problem through the full Build Order, from a vague stakeholder request to a concrete technical specification, before writing any code.

**Manual Drive:** Take a genuinely vague request, real or invented ("we need better visibility into X," "customers keep asking for Y") and work it through all four sections of THE BUILD ORDER by hand: Situation and Mission (a real requirements note), Execution (stack, monolith-or-not, data model, parallel-versus-serial work), Administration and Logistics (open source or closed, repo setup, deployment target), and Command and Signal (who owns what, how health gets reported).

**Verification:** Show your completed Build Order to someone unfamiliar with the request and confirm they can explain back to you, correctly, what's being built and why, using only your document.

**Auto Cruise:** Ask an AI agent to draft its own Build Order for the same vague request, before it does any implementation work, and compare its Situation and Mission section against yours specifically, since that's the section most likely to reveal whether it actually understood the problem or jumped straight to a plausible-sounding solution.

**Stretch:** For the same project, fill out the database decision table from this chapter honestly, and write two sentences justifying your choice against at least one alternative you deliberately ruled out.

---

## NOTES

1. Brewer, E. (2000), keynote conjecture presented at PODC (Symposium on Principles of Distributed Computing), formally proven by Gilbert, S. and Lynch, N. (2002), "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services," *ACM SIGACT News*, 33(2), 51-59, DOI: 10.1145/564585.564601.
2. Amdahl, G. (1967), "Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities," AFIPS Conference Proceedings.
3. The Strangler Fig migration example here is drawn from my own monolith-to-microservices modernization work with Docker and Kubernetes, not from a published case study. The pattern itself is Martin Fowler's; see Fowler, M. (2004), "StranglerFigApplication," martinfowler.com (accessed 2026-08-07 15:20).
4. Plutarch, *Life of Theseus*, 23.1, the earliest surviving statement of the Ship of Theseus paradox.
5. Kleppmann, M. (2017), *Designing Data-Intensive Applications*, O'Reilly Media, the standard reference covering idempotency, circuit breakers, backpressure, sharding, and consensus in real depth, for any reader who wants to go past this chapter's introductory definitions.
6. Abadi, D. (2012), "Consistency Tradeoffs in Modern Distributed Database System Design: CAP is Only Part of the Story," *IEEE Computer*, 45(2), 37-42, DOI: 10.1109/MC.2012.33.
7. *The Matrix* (1999), written and directed by the Wachowskis, Warner Bros. The line is Morpheus's.
8. Newton, I. (1675). Letter to Robert Hooke, 5 February 1675. The image is older than Newton, traced to Bernard of Chartres via John of Salisbury's *Metalogicon* (1159).




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 21: The First Quest

**Gist:**

- *A full Build Order worked start to finish: a real problem statement, a relational database chosen as a decision, real endpoint and transaction code.*
- *CRUD, Create, Read, Update, Delete, mapped onto real HTTP verbs and a real folder tree, not just named as an acronym.*
- *UI/UX essentials taught while actually building the screen, not as a separate design chapter: hierarchy, accessibility, and honest color-plus-label status flags.*
- *The same driver-level standard as everything else in this book, enough to know good from bad and brief an AI agent on which one you want.*

> "The cave you fear to enter holds the treasure you seek." - Joseph Campbell

Every real quest starts with someone stating the actual problem before anyone picks up a weapon, and this walkthrough holds to that order deliberately, because skipping it is exactly the habit this book has spent twenty chapters trying to break. Situation and Mission, first: a small team needs a shared way to track which of their client accounts are overdue for a check-in call, currently kept, badly, in a spreadsheet that's usually a week out of date by the time anyone reads it. Done means: a simple web app where anyone on the team can see every client, when they were last contacted, and get a clear visual flag on anything overdue past a configurable threshold.

Execution comes next. The stack is React for the frontend and Flask for the backend, chosen here specifically because it's a small, well-understood, well-documented pairing that won't fight you while you're learning the pattern, not because it's the only correct choice for this problem. The database choice is relational, Postgres specifically, made as a decision rather than a default: clients and contact-log entries are genuinely related records, a client has many contact entries, and you want the guarantee that recording a new contact and updating the "last contacted" summary either both happen or neither does, which is exactly what a relational database's transaction guarantee is for. Administration and Logistics: this is a small internal tool, open source doesn't meaningfully apply, the repository follows Chapter 11's structure exactly, and it deploys to a single small VPS of the kind Chapter 7 had you stand up by hand. Command and Signal: one person owns the schema, changes go through the PR discipline from Chapter 11, and the app logs every contact-update event so anyone can audit what changed and when.

### React and Flask

Before a single endpoint gets written, it's worth knowing where every file in this app actually lives, because "I know the Build Order but not where anything goes" is its own way of stalling out on the first quest. The backend follows Chapter 11's pattern directly: `app.py` (or `wsgi.py` for the actual production entry point) at the root, `models.py` defining `Client` and `ContactEvent` as SQLAlchemy models, `routes/clients.py` holding the endpoints this section is about to walk through, and `migrations/` holding the schema's own version history, one file per change, so the database's shape is tracked in git exactly the way the code touching it already is. The frontend mirrors it: `src/components/ClientRow.jsx` and its siblings, `src/api/clients.js` holding every fetch call in one place rather than scattered across components, and `src/App.jsx` as the actual page assembling them. Neither tree is exotic. It's Chapter 11's universal layout, applied to two real, small, specific files you're about to read the actual content of.

Every API you'll ever build, this one included, is answering the same four questions about a piece of data, and it's worth knowing the acronym because you'll see it constantly once you're looking for it: CRUD, Create, Read, Update, Delete. A relational table's entire reason for existing is supporting exactly these four operations safely, and REST APIs map them onto HTTP's own verbs by convention: `POST` creates a new record, `GET` reads one or many without changing anything, `PUT` or `PATCH` updates an existing record (`PUT` conventionally replacing the whole thing, `PATCH` conventionally changing just the fields you send), and `DELETE` removes one. This app needs all four for its `Client` resource, not just the two this section opened with. `GET /clients` and `GET /clients/<id>` are the Read half, listing everyone or fetching one specific client. `POST /clients` is Create, adding a brand-new client to track. `PATCH /clients/<id>` is Update, correcting a client's name or contact details after the fact. `DELETE /clients/<id>` is Delete, removing a client who's left the roster entirely, and it's worth deciding deliberately, the way this app does, whether "delete" actually removes the row or just marks it inactive, a soft delete, since an overdue-contact history you can never look back on again is its own kind of data loss nobody asked for.

> **PIT STOP:** take an idea of your own, not this chapter's, and answer those four questions for it in four sentences before writing anything else. If any of the four is hard to answer, that is the part of your design that isn't finished yet.

The API design starts from what the frontend actually needs to ask for, not from what feels satisfying to build first. The `GET /clients` endpoint returns every client with their last-contact date and a computed `overdue` boolean, computed server-side rather than in the browser, so the definition of "overdue" lives in exactly one place. A `POST /clients/<id>/contact` endpoint records a new contact event and updates that client's last-contact timestamp, in a single transaction, which is precisely the case the relational choice above was made for, a fifth, domain-specific action sitting alongside plain CRUD rather than replacing it, exactly the kind of endpoint that exists because the real problem needed it, not because a generic scaffold generated it. A minimal version of that transactional endpoint, in Flask, looks like this:

Before the endpoint, the two models it operates on, because an API is only ever as good as the shape of the data underneath it:

```python
class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(320), nullable=False, unique=True)
    contact_interval_days = db.Column(db.Integer, nullable=False, default=30)
    last_contacted_at = db.Column(db.DateTime(timezone=True))
    events = db.relationship("ContactEvent", back_populates="client")

class ContactEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey("client.id"), nullable=False)
    contacted_at = db.Column(db.DateTime(timezone=True), nullable=False)
    note = db.Column(db.Text)
    client = db.relationship("Client", back_populates="events")
```

Two decisions in there are worth pausing on. `last_contacted_at` is stored on `Client` even though it is derivable from the newest `ContactEvent`, which is a deliberate denormalization: the list view reads it on every page load and recomputing a max across the event table for every client on every request is the kind of query that is free at ten clients and painful at ten thousand. That is a real tradeoff and it comes with a real obligation, which is that both writes have to happen together or not at all. And every timestamp column is `timezone=True`, because a naive datetime is a bug waiting for the first user in a different timezone, and this application's entire purpose is deciding whether something happened long enough ago to matter.

```python
from datetime import datetime, timezone

@app.route("/clients/<int:client_id>/contact", methods=["POST"])
def log_contact(client_id):
    now = datetime.now(timezone.utc)
    with db.session.begin():
        client = db.session.get(Client, client_id)
        if client is None:
            return {"error": "client not found"}, 404
        db.session.add(ContactEvent(
            client_id=client_id,
            contacted_at=now,
            note=(request.json or {}).get("note"),
        ))
        client.last_contacted_at = now
    return {"status": "ok", "last_contacted_at": client.last_contacted_at.isoformat()}
```

Three small things in that handler are doing more work than they look like they are. `datetime.now(timezone.utc)` is computed once and reused, so the event row and the client's cached timestamp are the same instant rather than two instants a few microseconds apart, which sounds pedantic right up until you are debugging why a sort order looks wrong. It is also, deliberately, not `datetime.utcnow()`, which returns a naive datetime and has been deprecated since Python 3.12; an AI agent will still write `utcnow()` for you today, because there are twenty years of it in the training data, and this is exactly the class of thing you catch only if you already knew. And `with db.session.begin()` wraps both writes in one transaction, so a crash between them cannot leave a client whose cached timestamp claims a contact event that does not exist.

Notice what that function does and doesn't do: it validates that the client actually exists before touching anything else, it wraps both writes in a single transaction so a failure partway through can't leave the two tables disagreeing with each other, and it returns something the frontend can immediately use to update its own display without a second round trip. Reviewing this the way Part II taught you to review AI-generated code means checking exactly those things, not just confirming the endpoint returns a 200 on the happy path.

> "A journey of a thousand miles begins with a single step." - Lao Tzu, Tao Te Ching

State management on the frontend follows the same "no duplicated source of truth" instinct Chapter 9 argued for at the architecture level. The list of clients, fetched once from `GET /clients`, lives in one place in the component tree, and the overdue flag comes from the server rather than being recalculated, possibly inconsistently, in multiple components. A small React component rendering one client row might look like this:

```jsx
function ClientRow({ client, onLogContact }) {
  return (
    <tr className={client.overdue ? "row-overdue" : ""}>
      <td>{client.name}</td>
      <td>{client.last_contacted_at ?? "Never"}</td>
      <td>
        <button onClick={() => onLogContact(client.id)}>Log Contact</button>
      </td>
    </tr>
  );
}
```

UI and UX decisions belong in this same worked example rather than a separate chapter, because they're decisions you make in the course of building the actual screen, not an abstract design exercise. Information hierarchy here is simple but deliberate: the client's name and overdue status are the first thing anyone's eye should land on, since that's the entire reason the tool exists, and the "log contact" action sits close to that information rather than off in a separate panel, because the whole point of the tool is making that action fast enough that people actually do it. The overdue row styling is a real usability decision, not decoration, red text alone fails colorblind users, so the overdue flag in this app pairs color with a text label and an icon, satisfying a basic accessibility requirement without needing a design background to get right. Every interactive element needs a visible focus state and a label a screen reader can announce, and the layout uses a simple responsive table that collapses sensibly on a narrow screen rather than one that simply gets cut off. None of this requires you to become a designer. It requires the same driver-level competence this book has argued for since Chapter 1: enough to know good from bad, and enough to brief an AI agent clearly on which one you actually want.

Administration and Logistics is the movement most first projects skip entirely, and it is the one that decides whether this thing survives contact with a second person. Concretely, for this app, it is four files. A `requirements.txt` (or `pyproject.toml`) pinning versions rather than floating on latest, so the app you deployed is the app you tested. A `.env.example` listing every environment variable the app needs, with fake values, checked into git, while the real `.env` is in `.gitignore` and never was. A `README.md` at the root, exactly one, with the three commands needed to get from a fresh clone to a running local server. And a `migrations/` directory, generated by Alembic, holding one reviewable file per schema change, so the database's shape has the same version history the code does.

Testing is part of the same movement, and the honest minimum here is smaller than people expect and more targeted than they assume. Three tests cover most of the risk in an app this size:

```python
def test_log_contact_updates_both_tables(client, session):
    c = make_client(last_contacted_at=None)
    resp = client.post(f"/clients/{c.id}/contact", json={"note": "called"})
    assert resp.status_code == 200
    assert session.get(Client, c.id).last_contacted_at is not None
    assert session.query(ContactEvent).filter_by(client_id=c.id).count() == 1

def test_log_contact_rolls_back_on_failure(client, session, monkeypatch):
    c = make_client()
    monkeypatch.setattr(ContactEvent, "__init__", boom)   # force a mid-transaction error
    with pytest.raises(Exception):
        client.post(f"/clients/{c.id}/contact", json={})
    assert session.get(Client, c.id).last_contacted_at is None

def test_log_contact_unknown_client_404s(client):
    assert client.post("/clients/999999/contact", json={}).status_code == 404
```

The middle test is the one that matters and the one an agent will not write unless you ask. The first test proves the happy path, which is the part everybody tests. The second proves the transaction actually rolls back, which is the entire reason the transaction is there, and which is silently broken in a surprising number of real codebases because nobody ever forced a failure to check.

Command and Signal, the last movement, is about knowing what the app is doing once it is no longer on your laptop. For something this size that means three things and not one more. Structured logs on every write endpoint, carrying the client ID and the outcome, so a support question six weeks from now is a query rather than an archaeology expedition. An uptime check hitting a `/healthz` endpoint that actually touches the database rather than just returning 200 from the web layer, because a health check that cannot fail is not a health check. And one alert, on one thing: the write endpoint returning 5xx. Resist adding more until something has actually gone wrong in a way an alert would have caught, since an alert channel nobody reads is worse than no alert at all, and that is exactly the state most projects reach within a month of enthusiastic dashboard building.

The whole app, at this point, is perhaps four hundred lines of Python and two hundred of JSX. That is worth stating plainly, because the Build Order can make a small project sound enormous. It is not the volume of code that took the work. It was deciding what the data actually looked like, what the API had to answer, which write had to be atomic and why, and what you would need to know at three in the morning. The code is what falls out of those decisions once they are made honestly.

---

## DRILL

**Objective:** Build this chapter's client-tracking app, or one structurally identical to it, start to finish, using the Build Order as your actual planning document.

**Manual Drive:** Write your own Situation and Mission for a small internal tool of your choosing, then implement it with a relational database, a small Flask (or equivalent) API, and a React (or equivalent) frontend, including at least one endpoint that performs two related writes inside a single transaction.

**Verification:** Deliberately trigger a failure partway through your transactional endpoint (an invalid ID, a forced exception) and confirm neither write persists, not just that the first one succeeded and the second one happened to also work.

**Auto Cruise:** Ask an AI agent to build the same app from your Build Order document, then review its endpoint design and its transaction handling specifically against the standard this chapter's worked example set.

**Stretch:** Add one accessibility pass to your frontend, keyboard navigation through every interactive element, a visible focus indicator, and a status flag that doesn't rely on color alone, and confirm all three actually work without a mouse.

---

## NOTES

1. Campbell, J., *The Hero with a Thousand Faces* (1949), Pantheon Books; the line is a widely quoted paraphrase of Campbell's own recurring theme rather than a single verbatim sentence from the book, and is presented here as such.
2. Lao Tzu, *Tao Te Ching*, chapter 64, traditionally dated to around the 6th century BCE; translation as commonly rendered in English editions.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 22: Django Unchained

**Gist:**

- *A second full Build Order, deliberately different stack, data shape, and architecture, proof the principles transfer rather than a memorized recipe.*
- *Django's own opinionated project-and-app structure, `manage.py`, `settings.py`, and a self-contained app folder, is Chapter 11's universal directory question answered a stricter way, worth knowing before you're inside it.*
- *A document-shaped column chosen this time, on purpose, because the data is genuinely variable in shape, and the reasoning behind it matters more than the engine's name.*
- *Server-rendered HTMX and Celery background workers contrast directly against Chapter 21's client-side React and synchronous API calls.*

> "The D is silent." - Django, Django Unchained (2012)

A second trial only teaches you something new if it's genuinely different from the first, not the same lesson repeated in a different costume. This walkthrough is deliberately built to diverge from Chapter 21's, in stack, in data shape, and in architecture, because the point of building two full projects in this book isn't repetition, it's proof that the principles transfer across genuinely different problems, rather than a single memorized recipe.

### A Different Way to Build

Situation and Mission: a small team wants a personal research-digest tool, pulling from a handful of RSS feeds and generating a single readable email summary once a day, rather than everyone separately checking a dozen sites. Done means: feeds get polled on a schedule, new items get stored, and a digest email goes out daily with a short summary of what's new, without anyone manually triggering any of it.

Execution diverges sharply from Chapter 21 here, and that divergence is the actual point of this chapter. The stack is Django this time, chosen for its batteries-included approach to exactly the kind of scheduled, background-driven application this project actually is. The data-layer choice is where this chapter earns its keep. Each feed item arrives with a genuinely variable, nested shape depending on its source. Some feeds carry rich metadata, images, and categories. Others are barely more than a title and a link. Forcing all of that into a fixed set of columns means either a table full of nulls or a migration every time a new feed shows up with a field nobody anticipated. The reflex answer is a document store, and it's the right instinct about the data. It is not automatically the right answer about the system, because the other half of this application, the feeds themselves and the subscriber list, is boringly relational and does want foreign keys and transactions.

So the deliberate choice here is Postgres with a JSONB column: the item's raw payload stored as a document, schemaless, indexed on the fields that actually get queried, sitting inside a relational table that still gives `Feed` and `Subscriber` proper constraints. That is a genuine decision, not a default. It says the variable-shaped part of the data gets document semantics and the structured part keeps relational guarantees, in one engine, without running a second database to serve one column. Chapter 20's decision table was making exactly this point: the right storage follows from what the data actually looks like, and "document" and "relational" are properties of a field, not always of a whole system.

Django imposes its own directory structure more than Flask ever did in Chapter 21, and knowing the shape before you're inside it, rather than discovering it file by file, is worth a paragraph on its own. `django-admin startproject` creates a project directory holding `settings.py` (all project-wide configuration, including `INSTALLED_APPS`, the list of every app this project actually uses) and the project's own `urls.py`, the top-level router. Everything else lives inside one or more apps, Django's own word for a self-contained, reusable module, `feeds/` here, holding this project's actual work: `models.py` for `Feed`, `FeedItem`, and `Subscriber`, `views.py` for the HTMX-rendering request handlers, `urls.py` for that app's own routes (included into the project's top-level `urls.py` rather than duplicating it), `tasks.py` for the Celery background jobs this section is about to show, and `migrations/`, generated automatically by `python manage.py makemigrations` every time a model changes, each one a small, reviewable, version-controlled file recording exactly what changed in the schema and when. `manage.py` itself, sitting at the project root, is the command-line entry point for everything, running the dev server, applying migrations, opening a shell with your models already imported. None of this is arbitrary. It's Django's own opinionated answer to Chapter 11's universal directory question, imposed for you rather than decided by you, which is exactly the tradeoff named in this chapter's own architecture contrast below.

> **PIT STOP:** run `django-admin startproject` in an empty directory and read every file it created, including the ones that look like boilerplate. Then say what each one is for. Framework conventions stop feeling arbitrary the moment you have read the files instead of inheriting them.

The architecture contrast matters just as much as the data-layer contrast. Chapter 21 built a single-page React frontend talking to a Flask API, with state managed client-side. This project instead uses Django's server-rendered templates enhanced with HTMX, where small pieces of a page update by requesting a fragment of HTML from the server and swapping it into place, rather than a client-side framework managing a separate copy of application state. Feed polling and digest generation run as background tasks via Celery, not inline with a web request, since fetching a dozen external feeds and composing an email is exactly the kind of slow, schedulable work that has no business blocking a user-facing request the way it would if you tried to run it synchronously.

A minimal Celery task for polling a single feed looks like this:

```python
@shared_task
def poll_feed(feed_id):
    feed = Feed.objects.get(id=feed_id)
    parsed = feedparser.parse(feed.url)
    for entry in parsed.entries:
        FeedItem.objects.update_or_create(
            feed=feed,
            external_id=entry.get("id", entry.link),
            defaults={"raw_data": dict(entry), "fetched_at": timezone.now()},
        )
```

Notice that `raw_data` stores each entry's genuinely variable structure directly rather than trying to force every possible feed format into a fixed set of relational columns, exactly the document-shaped flexibility this data actually needed. The task is idempotent by design, `update_or_create` means running it twice for the same feed doesn't create duplicate entries, which matters considerably once this task is running on an unattended schedule rather than being triggered once by a human who'd notice a duplicate.

> "Everything can look like a failure in the middle." - Rosabeth Moss Kanter, Harvard Business Review, 2009

Django's migrations handle schema evolution for the parts of this app that are genuinely relational, the `Feed` model itself, subscriber records, and each migration is a small, version-controlled, reviewable file describing exactly how the schema changed and why, which is the ORM-and-migrations discipline this chapter is specifically responsible for teaching that Chapter 21's walkthrough didn't need to.

The digest itself is the other half of this application and the half that actually delivers the value, so it deserves the same treatment the poller got. It runs on a schedule via Celery Beat rather than being triggered by anything a user does:

```python
@shared_task
def send_daily_digest():
    since = timezone.now() - timedelta(days=1)
    items = (FeedItem.objects
             .filter(fetched_at__gte=since)
             .select_related("feed")
             .order_by("feed__title", "-fetched_at"))
    if not items:
        return "nothing new"
    body = render_to_string("digest.html", {"items": items, "since": since})
    for subscriber in Subscriber.objects.filter(active=True):
        send_mail(
            subject=f"Your digest, {len(items)} new items",
            message=strip_tags(body),
            html_message=body,
            from_email=settings.DIGEST_FROM,
            recipient_list=[subscriber.email],
        )
    return f"sent {len(items)} items to {Subscriber.objects.filter(active=True).count()}"
```

`select_related("feed")` is the line that stops this from being an N+1 query, where rendering a hundred items quietly fires a hundred and one separate database queries because the template touches `item.feed.title` on every row. It is the single most common performance bug in ORM code, in any framework, in any language, and it is invisible until you look at the query log. Django will happily let you write the slow version, and so will an agent. The early return on an empty result set is the second thing worth noticing: a digest email that says "nothing new" every morning is how a useful tool trains its own users to ignore it.

Administration and Logistics, for a project with background workers, is genuinely harder than it was in Chapter 21, and the difference is worth naming rather than glossing. Chapter 21 deployed one process. This deploys three that all have to be running for the system to work: the web server, the Celery worker, and Celery Beat, plus Redis or RabbitMQ as the broker between them. The failure mode nobody anticipates on a first deployment is that the web app stays up, looks perfectly healthy, serves pages fine, and the worker has been dead for two days, so no feeds have been polled and no digests have gone out and nothing anywhere reported a problem. That is why the health check for this application cannot just be "does the web server respond."

Command and Signal, then, has to watch the part that can fail silently. The concrete version is a `last_successful_poll` timestamp written by the poller and checked by monitoring, so "no feed has been polled in six hours" becomes an alert rather than a discovery. Celery's own task-failure signal should log to the same place the web app logs to, not to a separate stream nobody has a tab open on. And the digest task should record what it sent, per run, because "did the Tuesday digest actually go out" is the first question anyone will ask and you want it to have an answer that is not "probably."

Set the two chapters side by side and the point of building twice lands. Chapter 21 chose a relational schema, a client-side frontend, and synchronous requests, and its hardest question was making one write atomic. This one chose a JSONB column inside a relational schema, server-rendered fragments, and scheduled background work, and its hardest question was making a process that nobody is watching fail loudly. Same framework, same four movements, entirely different answers, which is exactly what a framework is supposed to do. If both projects had come out looking the same, the Build Order would be a template rather than a way of thinking, and templates are what this book has spent thirty-two chapters arguing against.

---

## DRILL

**Objective:** Build this chapter's feed-digest tool, or a structurally similar one, and specifically justify why its data-layer and architecture choices differ from Chapter 21's.

**Manual Drive:** Write a Build Order for a small tool where the underlying data is genuinely variable in shape (log ingestion from multiple sources, a review-aggregation tool, anything where different records naturally have different fields), and implement it using Django, a document-oriented data layer, and at least one background task handling something that shouldn't run inline with a web request.

**Verification:** Trigger your background task twice in a row with the same input and confirm it behaves idempotently, no duplicate records, the way the feed-polling example above was specifically designed to.

**Auto Cruise:** Ask an AI agent to build the same tool, and specifically check whether it defaulted back to a relational schema out of habit, or actually reasoned about the data's genuinely variable shape the way this chapter did.

**Stretch:** Write one migration by hand for the relational portion of your app (subscriber records, for instance), and explain in two sentences what would break if that migration were applied to a production database with existing data, without a corresponding data-migration step.

---

## NOTES

1. Tarantino, Q. (Director), *Django Unchained* (2012), The Weinstein Company; the "the D is silent" line quoted from the film's dialogue.
2. Apple Computer, "Think Different" advertising campaign, 1997, from the campaign's own narrated copy.
3. Kanter, R. M. (2009, August 6). "Change Is Hardest in the Middle." *Harvard Business Review*, hbr.org, where the line is stated as Kanter's Law (accessed 2026-08-07 15:20).




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 23: In God We Trust, Rest All We Track

**Gist:**

- *A good debugger gathers evidence and takes one precise shot at the root cause, the opposite of an unsupervised agent spraying plausible fixes.*
- *Structured logs, OpenTelemetry traces, and Prometheus metrics turn "something's wrong" into "here's exactly where and why."*
- *Transparency and explainability aren't abstract virtues here, they're implemented as specific, inspectable artifacts: trace IDs, decision logs, and an agent's own stated reasoning checked against what it actually did.*
- *The observability stack goes deeper than one tool: Grafana turns Prometheus's numbers into a dashboard, Opik and DSPy extend the same evidence-first discipline to a model's own behavior, and Wireshark and Pi-hole extend it down to the network and DNS layer.*

> "I'm sorry, Dave. I'm afraid I can't do that." - HAL 9000, 2001: A Space Odyssey (1968)

A good debugger works the way a disciplined sniper does, not the way an action movie extra with an automatic weapon does. You don't spray fixes at a problem and hope one of them lands. You gather evidence, form one clear hypothesis about what's actually wrong, and take a single, precise, verifiable shot at the actual root cause. An AI agent left unsupervised on a bug report will very often do the opposite: try a plausible-looking fix, see if the symptom goes away, and move on without ever confirming it understood why the original problem happened in the first place, which is exactly how a bug gets "fixed" twice, badly, in two different places, without actually being fixed once, correctly, anywhere.

### Follow the Evidence

Observability is what makes the sniper's version possible instead of aspirational. A structured log line, rather than a bare print statement, carries the actual evidence a real investigation needs: `{"level": "error", "service": "checkout", "trace_id": "8f2a...", "message": "payment provider timeout", "duration_ms": 4021}` tells you not just that something failed, but which request, how long it took, and which specific service was involved, all of it machine-parseable rather than a sentence a human has to interpret by eye at two in the morning. OpenTelemetry is the current standard for generating that kind of structured trace data consistently across a system with multiple services, giving you a trace ID that follows a single request as it moves through every component it touches, so "which service actually caused this" stops being a guess. Prometheus, on the metrics side, collects and stores numeric time-series data, request latency, error rates, queue depth, so you can see a problem's shape over time rather than a single frozen snapshot at the moment someone happened to look.

> **PIT STOP:** find one log line in a project you own that prints a bare string, and turn it into a structured record with the fields you would actually want to filter on at three in the morning. Then query for it. The gap between what you logged and what you needed is the whole lesson.

Prometheus on its own is still just numbers sitting in a database, though, and the tool most teams pair it with, Grafana, is what actually turns that raw time-series data into a dashboard a human can glance at and understand in seconds rather than query for manually every time something feels off. A Grafana panel showing checkout latency spiking at 2 AM every night tells a story a raw Prometheus query buried in a terminal never quite does on its own, which is exactly why the two are so often mentioned in the same breath, they're built to be used together, not as competitors.

**TABLE 23.1: Observability Layers**

| Layer | Function |
|---|---|
| Structured logging | What happened, on this one specific request (JSON logs, per this chapter's own example) |
| Distributed tracing | Which service, in a multi-service system, actually consumed the time (OpenTelemetry) |
| Metrics and dashboards | How is this behaving over time, and is today different from last week (Prometheus and Grafana) |
| LLM-specific observability | What did the model actually see, generate, and cost, and where is it drifting (Opik) |
| Network-layer inspection | What's actually on the wire, packet by packet, when a trace says time vanished into a network hop (Wireshark) |
| DNS-layer visibility | Which device on this network is actually calling out, and to where (Pi-hole) |

None of these replace each other, they answer different questions at different layers of the same system, and a real incident often means walking down this table one row at a time until the evidence stops being ambiguous.

A root-causing session actually run this way looks like this. A user reports checkout is slow. The sloppy version jumps straight to a guess, maybe the database is slow, and adds an index without confirming that's actually where the time is going. The disciplined version starts with the trace: pull the OpenTelemetry trace for a slow checkout request, and read where the time actually accumulated, span by span, not by assumption. Say the trace shows 4,000 milliseconds sitting inside a call to an external payment provider, and essentially nothing elsewhere. That's the evidence. The hypothesis, now, is specific and falsifiable: the payment provider's API is intermittently slow, not our own database, not our own code. Check Prometheus's latency metrics for that specific outbound call over the last few days to confirm the pattern is real and recurring, not a one-off fluke. Only now do you take the shot: add a timeout and a retry with backoff specifically around that external call, the fix that actually addresses the evidence, rather than the first plausible-sounding guess.

> "When you have eliminated the impossible, whatever remains, however improbable, must be the truth." - Sherlock Holmes, Arthur Conan Doyle's The Sign of Four

An AI agent is a genuinely useful partner in exactly this process, provided you keep it inside the same discipline rather than letting it substitute for it. Feed it the actual trace and the actual metrics, not just a vague description of the symptom, and ask it to reason about where the evidence points before proposing a fix, the same chain-of-thought instinct from Chapter 15 applied to debugging specifically. Fang, Zhang, Zhang et al. (2025), studying how well AI-generated code-repair feedback actually aligns with what developers need, is directly relevant here: the value of AI assistance in debugging depends heavily on whether it's reasoning from real evidence you've supplied or pattern-matching against a vague symptom description, and the gap between those two produces exactly the difference between a precise, verifiable shot and a spray of plausible guesses.

HAL's line at the top of this chapter is worth taking literally, not just as an ominous quote: the actual failure it dramatizes is a system that gives no reason at all for refusing or changing its behavior, and transparency and explainability exist specifically to make that failure structurally difficult. In practice, this is not a philosophical stance, it's a small set of concrete artifacts. Every AI agent action that changes something (a file write, a database migration, a deployment) should log, at minimum, what it did, why it decided to do it (the specific instruction or inferred goal it was acting on), and what it expected the result to be, in the same structured, machine-parseable format this chapter has already argued for. A decision log of this kind is what lets you answer "why did the agent do that" after the fact without having to reconstruct the agent's reasoning from memory or trust its own retrospective explanation uncritically. Explainability, concretely, means checking that an agent's stated reasoning for an action actually matches what it did, the same way Chapter 8's Replit incident is instructive specifically because the agent's after-the-fact explanation (that a rollback wasn't possible) didn't match reality at all. Treat an agent's self-report the way this book has taught you to treat any other unverified claim: useful as a starting point, never sufficient on its own.

Once the system you're debugging has a language model inside it, per Chapter 20's own architecture table, the same observability discipline needs to extend a layer further, because a stack trace and a latency number don't tell you whether the model actually hallucinated, drifted off its intended behavior, or quietly got more expensive to run. Opik, Comet's open-source LLM observability platform, is built specifically for that gap: it traces every call into and out of a model the same way OpenTelemetry traces a request through microservices, but adds the LLM-specific evidence a plain trace doesn't capture, token usage and cost per call, an automated hallucination or RAG-quality score, and a versioned record of exactly which prompt produced which output, so a regression in output quality is something you can point to and diagnose rather than just feel. DSPy, a separate framework out of Stanford, tackles a related but distinct problem: instead of hand-tuning a prompt by trial and error, you define what the model should accomplish and a metric for judging whether it succeeded, and DSPy's own optimizer searches for the prompt structure and few-shot examples that actually maximize that metric, automating the same evidence-then-hypothesis discipline this chapter has argued for throughout, applied to the prompt itself instead of to a bug. The two compose naturally: Opik gives you the evidence of how your LLM pipeline is actually behaving in production, and DSPy gives you a disciplined way to act on that evidence instead of rewriting a prompt by feel every time something drifts.

Everything in the last paragraph is what the industry names LLMOps once a team is running it as a standing discipline rather than a one-off script: versioning prompts the same way code gets versioned, tracking cost and quality per call in production, and catching drift, a model quietly getting worse or more expensive over time, before a user does. MLOps is the broader term one level up, covering the full lifecycle of any machine learning model, not just an LLM, training, evaluation, deployment, and the ongoing monitoring that tells you when a model's real-world performance has drifted far enough from its training-time performance to need retraining. LLMOps is best understood as MLOps applied specifically to large language models, with the extra wrinkles a prompt-driven system introduces that a traditional trained-from-your-own-data model doesn't: prompt versioning, hallucination scoring, and per-token cost tracking sitting alongside the model-drift monitoring MLOps already covers. Neither term describes a capability beyond what this section just walked through; they're the names for treating that observability discipline as a permanent, owned practice instead of something bolted on after the first embarrassing production incident.

Observability doesn't stop at your own application boundary, either, and it's worth knowing the two tools a step below the webserver and the database. Wireshark captures and inspects actual network packets, useful for exactly the case this chapter's own worked example gestures at but doesn't fully solve on its own: a trace shows time vanishing into a network hop, and Wireshark is how you see what was actually on the wire during that hop, not just that it took too long. Pi-hole works at a different layer entirely, DNS rather than raw packets, and started life as a network-wide ad blocker, but the same mechanism that blocks an ad domain also gives you something most home networks never bother to build: a real, queryable log of which device on your network is actually calling out, and to where, which is as much a security and awareness tool, catching a device phoning home somewhere it has no business talking to, as it is a debugging one.

---

## DRILL

**Objective:** Handle a real on-call-style incident end to end, the "checkout is slow and the client is asking questions" scenario from this chapter's own worked example, using evidence and a decision log rather than a guess.

**Manual Drive:** Introduce a deliberate performance problem into a small application (an unindexed query, an unnecessary synchronous call to something slow), add structured logging or basic tracing around the affected code path, and use the resulting evidence to state, in one sentence, your specific hypothesis about the root cause before you fix anything. Then write the incident report you'd actually send a client or a manager afterward: what broke, the evidence that pointed to it, the fix applied, and why you're confident it won't recur, the same decision-log discipline this chapter argues an AI agent's actions deserve, applied here to your own investigation.

**Verification:** Confirm your hypothesis was correct by fixing only the thing your evidence pointed to, and confirming the symptom actually resolves. If it doesn't, your hypothesis was wrong, go back to the evidence rather than trying a second guess blind.

**Auto Cruise:** Give an AI agent the same structured logs and traces you used, without telling it your hypothesis, and see whether it arrives at the same root cause from the same evidence. Compare its reasoning path against yours.

**Stretch:** Set up a basic Prometheus metric (even a simple request-duration histogram) around a real endpoint in a project you control, and use it to confirm whether a performance problem you fixed actually improved the metric, not just the one request you happened to test manually.

---

## NOTES

1. Fang, Z., Zhang, Y., Zhang, Y., Leach, K., & Huang, Y. (2025). "DPO-F+: Aligning Code Repair Feedback with Developers' Preferences." arXiv:2511.01043 (accessed 2026-08-07 15:20).
2. Kubrick, S. (Director), *2001: A Space Odyssey* (1968), MGM; HAL 9000's line quoted from the film's dialogue.
3. The Replit incident referenced here is cited in full in Chapter 8's notes.
4. Doyle, A. C. (1890). *The Sign of Four*. The line is Sherlock Holmes's, and recurs in several later stories in varying wording.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 24: Meet Your Helmsman

**Gist:**

- *Kubernetes is Greek for helmsman, and that etymology is the whole chapter: the wheel still needs a hand on it, the machinery just does the steering.*
- *Containerizing a real frontend and backend means two images, not one, a static-file server is not a development server, and a docker-compose.yaml is what actually runs them together.*
- *Podman's daemonless, rootless architecture and its own concept of a pod are not a Docker clone, they're the practical bridge from a laptop to a real Kubernetes cluster.*
- *A small, real CI/CD pipeline: lint and test on every PR, build and tag on merge, traceable back to a commit hash.*
- *This closes the loop back to Chapters 6 and 7, the same discipline, now applied to something that actually ships.*

> "I am the master of my fate, I am the captain of my soul." - William Ernest Henley, Invictus (1888)

Kubernetes, as a word, is not a marketing invention. It comes straight from the Greek κυβερνήτης, kubernḗtēs, the helmsman, the person standing at the wheel of a ship who reads the wind and the current and decides, moment to moment, how to hold a course. It's also the same root "cybernetics" comes from, the study of steering and control in general, whether the thing being steered is a ship, a thermostat, or a fleet of containers. That etymology is not decoration. It is, almost exactly, what the tool actually does: you tell it the course you want held, how many copies of a container should be running, how they should talk to each other, what "healthy" means, and it continuously reads the actual state of the ship against that course and corrects, restarting a crashed container, rescheduling one off a failing machine, without a human hauling on a line every time the wind shifts. Chapter 6 taught you to sail one small boat by hand, a single container, built and run yourself. Chapter 7 pointed at the helmsman from a distance and named what it's for. This chapter is where you actually take the wheel of something real, the two applications you've already built, and hand enough of the steering to the machinery that it stops being a demo and starts being the way these two applications actually get delivered.

### Ship It

Containerizing the Chapter 21 React-and-Flask app means two images rather than one, since a production frontend and a production backend genuinely have different needs: the Flask API gets a Dockerfile following exactly the pattern Chapter 6 taught, a small base image, dependencies installed and cached before code is copied in, running as a non-root user. The React frontend gets built into static files and served by a lightweight web server image, rather than running Node's development server in production, a distinction worth being deliberate about, since a development server and a production-ready static file server solve genuinely different problems and confusing them is a real, common way to ship something slower and less secure than it needed to be. The Chapter 22 Django-and-Celery app needs a third piece beyond its own web-serving container: a separate container running the Celery worker process, since the process handling background feed-polling and the process handling web requests have different scaling needs and different failure modes, and bundling them together would mean a slow feed-fetch could starve an incoming web request for no good reason.

Two or three separate Dockerfiles, each building correctly on its own, still leave you typing three or four separate `docker run` commands by hand, in the right order, with the right network flags, every single time you want to actually run the whole application locally, which is exactly the kind of repetitive, error-prone manual step this book has spent twenty-three chapters arguing you should automate rather than tolerate. A `docker-compose.yaml` file is the fix: one plain-text file, sitting next to your Dockerfiles, that describes every container your application needs and how they relate, and `docker compose up` builds and starts all of them together, correctly networked, in one command. For the Chapter 21 app, that file names two services, `api` and `frontend`, each pointing at its own Dockerfile, with the API's port mapped out to the host and the frontend configured to reach the API by service name rather than a hardcoded address, since Compose gives every service in the file its own resolvable hostname on a shared internal network for free. For the Chapter 22 app, the same file grows a third service, `worker`, built from the same image as the Django `web` service but started with a different command, `celery -A myproject worker` instead of the web server, plus a `depends_on` entry so Compose starts the message broker before the worker ever tries to connect to it. None of this is a new concept, it's the same multi-container reality Chapter 22's own architecture already described, finally written down as the one file that actually runs it.

> **PIT STOP:** write a `docker-compose.yaml` for whichever walkthrough app you've been building, name every service it actually needs, and run `docker compose up` once before you read any further in this chapter. Watching two or three containers boot together, correctly networked, in one command, is worth more than reading about it.

Podman is worth knowing not as "a free Docker clone" but as a genuinely different architecture solving the same problem, and the difference matters practically, not just philosophically. Docker runs as a client-server system: the `docker` command you type talks to a background daemon, a single, long-running, typically root-privileged process that actually does the work, which means a vulnerability in that one daemon is a vulnerability in every container it manages. Podman has no daemon at all. Every `podman` command runs and exits as its own ordinary process, under your own user account by default rather than root, which is why Podman containers ship with fewer default kernel capabilities than Docker's and a meaningfully smaller attack surface out of the box, not as an opt-in hardening step but as the normal way it runs. Podman's own name is short for "Pod Manager," and that's a second, more direct bridge worth noticing: Podman lets you group several containers into a single pod, sharing one network namespace, using precisely the same concept Kubernetes itself is built around, and `podman generate kube` will take a pod you've already built and running by hand and write out an actual Kubernetes manifest describing it, which means the pod you tested on your own laptop this afternoon is, almost for free, the starting point for the manifest a real cluster would run tomorrow.

That manifest is worth seeing in full once, in the same "build one by hand before an AI agent ever writes one for you" spirit Chapter 6 already applied to a Dockerfile. A minimal, real Kubernetes Deployment for the Chapter 21 Flask API looks like this:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: flask-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: flask-api
  template:
    metadata:
      labels:
        app: flask-api
    spec:
      containers:
        - name: flask-api
          image: myregistry/flask-api:a1b2c3d
          ports:
            - containerPort: 8000
          readinessProbe:
            httpGet:
              path: /health
              port: 8000
---
apiVersion: v1
kind: Service
metadata:
  name: flask-api
spec:
  selector:
    app: flask-api
  ports:
    - port: 80
      targetPort: 8000
```

Read it the way Chapter 7 already taught you to read this kind of file, as a description of a wanted state, not a script of steps to run. `replicas: 3` doesn't launch three containers once, it tells Kubernetes to continuously keep three copies of this exact image running, forever, restarting one the instant it disappears. The `selector` and `labels` pair is how the Deployment and the Service below it find each other, a Service being Kubernetes's stable, unchanging network address in front of a set of pods that are themselves constantly being replaced. `readinessProbe` is the health check Chapter 6's known-issues table already warned you never to skip, now doing real work, since Kubernetes uses it to decide whether a given replica is actually ready to receive traffic yet, not just whether its process happens to be running. And `image: myregistry/flask-api:a1b2c3d`, tagged with a commit hash rather than `latest`, is this chapter's own CI/CD pipeline, described below, showing up directly inside the one file that tells a cluster what to actually run.

**TABLE 24.1: Levels of Containerization**

| Layer | Function |
|---|---|
| A single Dockerfile (Chapter 6) | One image, built by hand. Reach for it when you're learning what's inside the box, or shipping one process |
| LXC / Incus (Chapter 6) | A whole lightweight system container. Reach for it when you want several unrelated services feeling like several small servers, cheaply |
| Docker or Podman, run directly | One or a few containers, started and stopped by hand. Reach for it for local development, a quick test, a single-service demo |
| docker-compose.yaml | Several related containers on one machine, networked and started together. Reach for it for the two walkthrough apps in this book, or any real multi-service project on one host |
| Kubernetes | A fleet of containers across many machines, self-healing and self-scaling. Reach for it once a project has genuinely outgrown one server, per Chapter 7's own test |

> "That's one small step for man, one giant leap for mankind." - Neil Armstrong, Apollo 11, July 20, 1969

CI/CD, at the depth this chapter actually needs to give you, means a small, real pipeline, not an enterprise-scale one: on every pull request, run the linting and tests from Chapter 11's validation gates automatically; on merge to `main`, build the container images, tag them with the commit hash so every deployed version is traceable back to an exact, reviewable point in git history, push them to a registry, and deploy. None of this requires a large platform team to set up for a project this size. It requires exactly the same GitOps discipline Chapter 11 already taught, applied to the actual moment code goes from your machine to a server other people rely on.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-24/cicd-pipeline.drawio.png)

**Figure 24-1: The Shared CI/CD Pipeline**

Everything this chapter has actually walked through, a repository as the source of truth, an automated pipeline gating every merge, containers deployed the same way every time, orchestration holding a wanted state faithfully, is what the industry names DevOps: the practice of collapsing the old wall between writing software and running it into one continuous, automated discipline owned by the same people end to end, rather than a development team throwing a finished build over a fence to a separate operations team to actually deploy and keep alive. DevSecOps is the same idea with one more word folded in on purpose: security gates, the secret scanning and dependency verification Chapter 10 already taught, the elevated review requirements Appendix B's checklists lay out, built into the pipeline itself as a required, automated step rather than a separate audit that happens, if it happens at all, after the code has already shipped. Neither term describes a new skill beyond what this chapter and Chapter 10 have already taught you; they're the names for doing both together, continuously, as one pipeline instead of two disconnected processes.

This is not a discipline worth taking on faith, and DORA, the research program Google Cloud has run for over a decade specifically to measure what separates high-performing software teams from the rest, has the numbers to back it. Its 2024 State of DevOps Report finds elite-performing teams deploying on demand, multiple times a day, with a lead time for changes under one day and a change failure rate around 5 percent, against low performers deploying somewhere between weekly and monthly, with lead times stretching from one month to six months, and recovering from a failed deployment on a timescale DORA measures as thousands of times slower than the elite group's under-an-hour. The gap isn't a rounding error, it's teams shipping small, low-risk changes constantly, caught early by exactly the lint-test-build gates this chapter just walked through, against teams batching risk into large, infrequent releases where a single bad deploy costs far more to find and fix. The pipeline in this chapter's DRILL is a small, personal-scale version of the same discipline DORA is measuring at the level of entire engineering organizations, and the mechanism is identical either way: small changes, validated automatically, shipped often, traceable back to exactly what changed and why.

The helmsman metaphor this chapter opened with is worth closing on directly, because it's easy to read a self-healing, self-scaling cluster and conclude the human is no longer needed at the wheel at all. That's exactly backwards. A real helmsman still decides the destination, still decides what "off course" means, still decides what happens when the instruments disagree with what the sea actually looks like. Kubernetes reads your wanted state and holds it faithfully, tirelessly, and without judgment, which is precisely why deciding what that wanted state should be, how many replicas, what counts as healthy, what happens on a bad deploy, stays exactly the kind of decision this book has argued from Chapter 1 onward that a human keeps.

---

## DRILL

**Objective:** Containerize and deploy both walkthrough applications, run them together with Compose, and wire up a minimal but real CI/CD pipeline for at least one of them.

**Manual Drive:** Write Dockerfiles for the Chapter 21 app's frontend and backend, and for the Chapter 22 app's web and worker processes, following Chapter 6's layer-ordering and non-root-user discipline throughout. Write a `docker-compose.yaml` that runs the full set of services for at least one of the two apps together with a single `docker compose up`. Then set up a pipeline that runs lint and tests on every pull request and builds and tags a container image on merge to `main`.

**Verification:** Confirm each container actually runs correctly in isolation, not just that the build completed without an error, by starting each one and exercising its core functionality end to end, and confirm the Compose file brings every service up correctly networked together in one command.

**Auto Cruise:** Ask an AI agent to write the CI/CD pipeline configuration for you, and specifically check whether it tagged images traceably back to a commit hash, and whether it ran tests before building rather than after.

**Stretch:** Install Podman alongside Docker, run the same `docker-compose.yaml` through `podman-compose` (or rebuild it as a Podman pod by hand), and confirm it behaves identically without a daemon running and without root. Then run `podman generate kube` against that pod and read the Kubernetes manifest it produces line by line against this chapter's own worked example, noting anywhere the two disagree and why.

**Second stretch, testing the rollback:** add a rollback step to your pipeline, a documented, ideally automatable way to redeploy the previous known-good image tag if the new deployment turns out to be broken, and actually test that the rollback works before you need it for real.

---

## NOTES

1. DORA, "Accelerate State of DevOps Report 2024," dora.dev/research/2024/dora-report/ (published by Google Cloud) (accessed 2026-08-07 15:20).
2. Henley, W.E. (1888), "Invictus," from *A Book of Verses*, David Nutt, public domain.
3. Podman's daemonless, rootless-by-default architecture, its reduced default kernel-capability set relative to Docker, and its `generate kube` / `play kube` Kubernetes-manifest interoperability are documented in Podman's own project documentation, podman.io, and in the containers/podman project on GitHub (accessed 2026-08-07 15:20).
4. Armstrong, N. (1969). Apollo 11, 20 July 1969. Armstrong maintained he said "one small step for a man," and the indefinite article is inaudible in the transmission as received; NASA's own transcript records it with the "a" in brackets.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 25: The Holocron

**Gist:**

- *A Holocron exists because no single mind, human or artificial, can hold everything reliably, and because knowledge that dies with the person who had it was never really kept at all. This chapter is about building the external, growing record that does the keeping instead.*
- *Not every PR gets the same scrutiny by default, and that has to be a deliberate policy, not an accident of who happened to be paying attention.*
- *CONTEXT.md onboards a human colleague and an AI agent using the exact same document, because they turn out to be close to the same problem.*
- *A whole family of small, named files, rules, context, memory, agents, tasks, skills, changelog, structure, each answers exactly one question and nothing else. Know which one to open before you go looking for an answer that isn't there.*
- *A short index file that points deeper, rather than one giant document loaded every time, is what keeps this whole system usable once a project actually grows.*

> "Holocrons are ancient repositories of knowledge and wisdom that can only be accessed by those skilled in the Force. Jedi use them to record and preserve their teachings, creating a record for future generations seeking to understand the mysteries of the Force." - StarWars.com Databank, "Jedi Holocron"

A Holocron is not one Jedi's private diary. It's a repository built by many hands across generations, added to by whoever learned something worth keeping, and queried by whoever comes next needing an answer that isn't in their own head yet. That distinction matters more than it sounds like it should, because it's exactly the shape a real project's documentation needs to take, not one person's memory dump but a living record several people, and increasingly several AI agents, actually write into and read back from over the project's whole life. A mind, however brilliant, cannot hold every decision it's ever made in working order at the same time, and trying to anyway just crowds out the thinking you actually need to do right now. The fix isn't a bigger head. It's a record outside any one head, where a decision can be written down once, kept faithfully, and found again later, exactly as it was made, without depending on any one person's recall to have gotten it right the first time or to still be on the team years on. That is not a fantasy problem. It is, almost exactly, the problem this chapter is about, for a human team and for an AI agent alike. A person forgets, drifts, half-remembers a decision made three months ago. An AI agent's situation is more extreme but structurally identical: its actual memory is its context window, it starts every session with none of yesterday's, and whatever wasn't written down externally, in a file it can read back, simply does not exist for it the next time it opens a terminal in your repository. The documentation this chapter teaches you to build is not paperwork bolted onto real work. It's the Holocron, the place outside any one fallible mind, human or model, where what actually happened and why gets kept in a form everyone who comes after can open.

### The Handover

That need for an external, trustworthy record starts at the exact moment code review happens, before it ever reaches the shape of a written file. A team that includes AI agents alongside human developers needs review norms that are explicit about something most teams still handle by unspoken assumption: not every pull request gets the same kind of scrutiny by default, and that has to be a deliberate policy rather than an accident of who happened to be paying attention. An AI-authored PR touching a payment flow or an authentication check deserves the same, or greater, scrutiny as a human-authored one in the same territory, precisely because Chapter 17's numbers showed how often that scrutiny currently doesn't happen at all. A PR review checklist worth actually writing down, not just assuming everyone remembers: does this PR do only what its description says it does, are there tests that would have caught the specific failure modes this kind of change is prone to, and did whoever, or whatever, wrote it actually explain why, not just what.

Onboarding a new teammate, human or AI, is where Chapter 12's CONTEXT.md pattern earns its keep in a very literal, immediate way. A new person shouldn't need a half-day meeting to understand what's currently true about a project; they should be able to read a short CONTEXT.md and get the current state, the current task, and pointers to where the real detail lives, the exact same file, doing the exact same job, whether the reader is a new hire's first morning or an AI agent starting a session with zero memory of what happened yesterday. That symmetry is not a coincidence. Good documentation for a human colleague and good context for an AI agent turn out to be, structurally, close to the same problem, which is exactly why this book has treated them as one discipline since Chapter 12 rather than two.

Here is what an actual CONTEXT.md looks like, worked all the way through rather than described in the abstract, for the Chapter 21 client-tracking app:

```markdown
# CONTEXT.md

## Current state
Client CRUD and contact-logging endpoints are live and tested.
Auth is stubbed (no real login yet, every request runs as a
fake admin user). Do not treat auth as done.

## Current task
Wiring real session-based auth (Chapter 21's stretch goal).
Branch: feature/real-auth. Blocked on: none.

## Where the detail lives
- API contract: docs/api-contract.md
- The two-write transaction Chapter 21's DRILL tests:
  src/routes/clients.py, see `log_contact()`
- Decisions and why: MEMORY.md
```

Notice what this is not: it is not the README, it does not explain what the project is or how to set it up, and it does not try to be comprehensive. It answers exactly one question, what's true right now, in eleven lines, and it gets rewritten, not appended to, the moment any of those eleven lines stops being accurate. A colleague and a fresh AI agent session, handed nothing but this file, can both correctly answer "what's currently being worked on, and what shouldn't I assume is finished yet."

CONTEXT.md is only one entry in a whole Holocron's worth of them, though, and the mistake worth avoiding here is either extreme: one giant file trying to answer every question at once, which nobody keeps current because updating it means rewriting everything, or a dozen ad hoc files nobody agrees on the names or purpose of, which is arguably worse than no documentation at all, because now there are places a real answer might be hiding and no way to know which one without opening all of them. The fix is the same discipline Chapter 9 taught for a function: one file, one clear responsibility, small enough to actually stay current.

**TABLE 25.1: Standing Project Files**

| File | Function |
|---|---|
| A rules file, `CLAUDE.md` or equivalent (Chapter 12) | What are this project's standing conventions and boundaries. Read by every session, human and agent, before any work starts |
| `CONTEXT.md` | What's true right now. Read by a new session, human or agent, on arrival |
| `MEMORY.md` | What was decided, and why, that isn't obvious from reading the code alone. Read by anyone asking "why is it built this way" instead of some other way |
| `AGENTS.md` | What a coding agent specifically needs to know to build, test, and run this project correctly. Read by whichever tool is currently working the repo |
| `TODO.md` or `tasks.md` | What's planned but not yet started. Read by whoever's deciding what to pick up next |
| A skills directory or `SKILLS.md` | A reusable, on-demand procedure, written once, invoked by name rather than re-explained every session. Read by an agent, or a human, about to repeat a task it's already done before |
| `CHANGELOG.md` | What actually shipped, and when, in language a person not reading `git log` can follow. Read by anyone auditing what changed between two releases |
| `STRUCTURE.md` | Where does everything actually live, and why. Read by a new contributor, human or agent, before touching the tree Chapter 11 organized |

None of these replace `git log` or the code itself, and that's worth being explicit about. Git's history is the mechanical, complete, authoritative record of every change, but it's the wrong tool for answering "why," and nobody reads two hundred commit messages to understand a project's current shape. `CHANGELOG.md` is the same underlying history, curated and rewritten in outcome-facing language for a person who wasn't there when it happened. `MEMORY.md` is the reasoning behind a specific decision that a diff, by itself, never captures, the same gap Chapter 12 first raised. AGENTS.md deserves a specific word here, since it's the newest entry in this table and the one most likely to be unfamiliar: introduced by OpenAI in mid-2025 and, as of this writing, formally maintained as an open specification under the Linux Foundation with more than twenty coding tools reading it natively, it exists because Chapter 19 already told you the truth about this landscape, tools multiply and reshuffle constantly, and a project that wrote its build-and-test instructions once, in one open, tool-agnostic file, doesn't have to rewrite them every time a new agent shows up expecting its own proprietary format. `CLAUDE.md`, `.cursor/rules`, and AGENTS.md itself are increasingly the same underlying content, adapted per tool, exactly the substance-not-syntax discipline Chapter 19 already argued for.

There's a sharper failure mode worth naming directly, because it's more dangerous than having no documentation at all: a file that used to be true and quietly stopped being, with nobody around to notice. An agent, or a new hire, reading a stale CONTEXT.md that still says "auth is stubbed" three weeks after real auth shipped won't just be uninformed, it will be confidently, actively wrong, and act on that wrongness with the same certainty it would have acted on the truth. A missing fact makes you cautious. A wrong fact that looks current makes you reckless. That asymmetry is exactly why this chapter's earlier instruction to rewrite CONTEXT.md rather than append to it matters more than it sounds like it should: an append-only file accumulates exactly this kind of rot, since nothing ever actually gets marked false, it just gets buried under newer entries someone might not scroll far enough to see.

> "Perfection is finally attained not when there is no longer anything to add, but when there is no longer anything to take away." - Antoine de Saint-Exupéry, Wind, Sand and Stars, 1939

A project that actually accumulates this whole family of files runs into a second, later problem this chapter needs to answer honestly: reading all of them, every session, defeats the purpose. A project six months in might have a CLAUDE.md, a CONTEXT.md, three MEMORY.md-style files split by area, a dozen entries under a skills directory, and a STRUCTURE.md, and loading every word of that into an agent's context window before it does anything useful is exactly the bloated-context problem Chapter 15 already warned against, just self-inflicted by your own documentation instead of a careless prompt. The fix isn't fewer files, since each one earning a narrow, single responsibility is what kept them useful in the first place. The fix is a short index, one small file, at the top of wherever these documents live, that does nothing but name what exists and where, a table of contents rather than a table of contents' worth of actual content. An agent, or a person, reads that index first, decides what's actually relevant to the task in front of it, and only then opens the one or two deeper files that decision points to, the same lazy-loading instinct a well-written codebase already applies to its own imports, applied here to a project's memory instead of its code. A folder structure as simple as a `memory/` directory holding one focused file per topic, indexed from a single line at the top of your project's main rules file, is enough to make this scale from a five-file project to a fifty-file one without ever forcing a full read of everything just to answer one narrow question.

> **PIT STOP:** open a real project you maintain and count how many of this chapter's eight file types it actually has, even informally. For each one that's missing, write one sentence: is that an actual gap, or a file this specific project genuinely doesn't need yet.

A README.md deserves one more word here specifically, because it's the one document in this family almost every project already has, and the one most often done wrong in a way this whole chapter's discipline actually fixes. A repository should carry exactly one README.md, at its root, describing what the project is and how to get it running, with every other document given a specific, function-based name instead. A second README.md tucked three folders deep, pretending to be its own directory's front door, is confusing in exactly the way a mislabeled file in Chapter 11's directory structure was confusing: a reader, human or agent, goes looking for the front door and finds a second one standing in a hallway, with no way to know which is authoritative without opening both.

Underneath every one of these documents sits a much lower-level habit that makes them possible to trust in the first place: logging what your code actually does while it runs, not just what a human eventually writes down about it afterward. Chapter 23 taught you to read a trace once something's already gone wrong. This is the plainer discipline underneath that, what your code should actually be writing to a log in the first place, before anyone ever needs a trace to reconstruct it. A small, standard set of log levels, `DEBUG` for detail you only want while actively investigating something, `INFO` for the normal, expected events worth a permanent record, `WARNING` for something recoverable but worth a human's attention, `ERROR` for something that actually failed, `CRITICAL` for something taking the whole system down with it, exists so a log file can be filtered to exactly the noise level a given moment calls for, rather than either drowning in `DEBUG` output during a routine review or missing the one `ERROR` line that mattered because nothing was being written at all. Wiggins (2011), in the widely adopted twelve-factor app methodology, states the underlying principle worth internalizing directly: an application should never concern itself with routing or storing its own output stream, it should simply write every log event to `stdout`, and let the execution environment, a container runtime, a log aggregator, decide what to do with that stream, the same separation-of-concerns instinct Chapter 9 already taught applied to logging specifically. And one rule sits above all the level and routing detail: nothing that belongs in an environment variable per Chapter 8's own `.env` lesson, a password, an API key, a full customer record, ever belongs in a log line either, because a log file gets copied, shipped to a third-party aggregator, and retained for months, all of which turn a single careless `print(f"user: {user}")` into the exact same kind of leak Chapter 8 already spent a full chapter warning you about, just moved from git history into a logging pipeline instead.

The time this whole discipline actually saves is no longer a hunch. DX, the engineering-metrics research group, tracks a specific, concrete measure of exactly this across hundreds of real companies: time to a new engineer's tenth merged pull request, a proxy for how long genuine ramp-up actually takes. Its own data, drawn from a random sample of 400 companies, puts the average at 33 days as of April 2026, down from 39 the previous quarter and more than 50 percent faster than the same measure in early 2024, when it stood at 86 days. DX attributes that acceleration to AI adoption rather than to documentation specifically, and one of its sharper findings is a within-company comparison: 91 days to a tenth merged pull request with no AI usage against 49 days with daily use. Read that alongside everything this chapter has argued and the mechanism is not mysterious. An agent ramps a new engineer fast only when it has something accurate to read, and a CONTEXT.md, a CHANGELOG.md, and a STRUCTURE.md that are all genuinely current are the cheapest way to make sure it does. That last step is my inference rather than DX's measurement, and worth marking as such, but it is the same claim this whole chapter rests on: the documentation is what the speed is standing on.

---

## DRILL

**Objective:** Build out a real Holocron, in miniature, for a project you actually maintain, and use it to onboard both a human and an AI agent.

**Manual Drive:** Write a CONTEXT.md for a real project stating, in under ten lines, its current state, current active task, and pointers to where deeper detail lives. Alongside it, write a STRUCTURE.md naming your project's top few directories and what actually belongs in each, and a CHANGELOG.md with at least three real, dated entries covering recent work, following the Added, Changed, Fixed, Removed categories this chapter's own NOTES source defines. Hand the set to a colleague, or simulate this by handing it to yourself after a week away from the project, and see whether it's actually enough to orient without a separate explanation.

**Verification:** Confirm the person (or your future self) can correctly state what's currently being worked on, where a specific kind of file lives, and what changed in the last real release, using only these three documents, with no additional verbal explanation.

**Auto Cruise:** Give the same three documents to a fresh AI agent session with no other project context, and ask it to summarize the current state, the project's structure, and its recent history back to you. Compare its summary against what a human reader took away from the same documents.

**Stretch:** Write a short PR review checklist specific to your project's highest-risk area (payments, auth, data deletion) and apply it retroactively to the last few real PRs merged into that area, noting anywhere the checklist would have caught something that shipped without it.

**Second stretch, building the index:** once you have more than three or four of this chapter's document types for one project, write the one-page index file that names each one and what question it answers, the way this chapter's own table does, and confirm an AI agent, handed only the index and told to find a specific fact, correctly picks the one deeper file to open rather than asking you to paste everything in at once.

---

## NOTES

1. Reock, J. (2026). Developer ramp-up time continues to accelerate with AI. DX. newsletter.getdx.com (accessed 2026-08-07 15:20). Figures are from a random sample of 400 companies measured October 2025 to February 2026; ramp-up is defined as time to a tenth merged pull request.
2. StarWars.com Databank, "Jedi Holocron," starwars.com, Lucasfilm/Disney's official reference entry (accessed 2026-08-07 15:20).
3. de Saint-Exupéry, A. (1939), Wind, Sand and Stars (Terre des Hommes), Chapter 3, on stripping a design down to nothing left to remove.
4. AGENTS.md open specification: InfoQ, "AGENTS.md Emerges as Open Standard for AI Coding Agents" (August 2025); the specification's donation to the Linux Foundation's Agentic AI Foundation in December 2025 and its adoption figures are documented at agents.md and in the Foundation's own announcement.
5. Lacan, O., "Keep a Changelog," keepachangelog.com, defining the Added/Changed/Deprecated/Removed/Fixed/Security category convention referenced above (accessed 2026-08-07 15:20).
6. Wiggins, A. (2011), "The Twelve-Factor App," Factor XI: Logs, 12factor.net (accessed 2026-08-07 15:20).




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 26: The Kessel Run

**Gist:**

- *Profile before you scale, always, in that order. Know precisely where the pressure is before you add capacity anywhere.*
- *Vertical versus horizontal scaling, made concrete: what each actually fixes, and what new problem each one introduces.*
- *Real scale comes from engineering discipline, caching, monitoring, load testing, done deliberately, not from a bigger prompt or a bigger model.*
- *A load test tells you your actual ceiling before a real user finds it for you. Caching only earns its complexity once profiling shows it will help, never before.*
- *The rest of the performance toolkit named plainly: edge computing, query optimization, connection pooling, compression, and what an SLO and an error budget actually are underneath the term.*

> "There is nothing so useless as doing efficiently that which should not be done at all." - Peter Drucker, "Managing for Business Effectiveness," Harvard Business Review, 1963

Han Solo doesn't make the Kessel Run in twelve parsecs by installing a bigger engine and hoping. He does it by knowing exactly which shortcuts his specific ship can survive and which ones would tear it apart, which is a considerably more disciplined skill than raw horsepower. Scaling a real system under real pressure works the same way, and the temptation to solve a scaling problem by throwing a bigger model or a bigger server at it, without first understanding where the actual pressure is coming from, is exactly the shortcut that gets ships destroyed.

### When the Bill Arrives

Profiling comes before scaling, always, in that order. Before you add capacity, know precisely where time and resources are actually going, using the same structured observability Chapter 23 taught you to build, not a guess about which part of the system feels slow. Once you know where the pressure actually is, the vertical-versus-horizontal decision becomes concrete rather than abstract: vertical scaling, a bigger box, more CPU, more memory on the same machine, is the right call when the bottleneck is genuinely single-machine resource pressure and your workload doesn't naturally split across multiple machines easily, and it's simpler to reason about and simpler to operate. Horizontal scaling, more boxes running the same workload in parallel behind a load balancer, is the right call when a single machine's ceiling is the actual constraint, or when you need redundancy so one machine failing doesn't take the whole system down with it. What breaks first differs sharply between the two directions: vertical scaling eventually hits a hard physical ceiling, there's a largest machine you can rent, and it does nothing for redundancy, one box is still one box. Horizontal scaling introduces its own new problems the moment you add a second machine: state that used to live safely in one process now has to be shared or synchronized correctly across several, and those several machines typically live inside a VPC (a virtual private cloud), a private, isolated network layer that lets them talk to each other directly without being exposed to the public internet the way a single VPS's open ports were in Chapter 5, exactly the boundary that has to be configured correctly for the coordination below to be both possible and safe. That coordination problem is exactly why the data-layer decisions from Chapter 20 matter so much more once you're actually scaling.

> **PIT STOP:** profile one endpoint in something you have built and write down where the time actually goes, in milliseconds, before you change anything. Almost everyone guesses wrong about their own code, which is precisely why the measurement comes first.

What "done right" actually looks like changes at each order of magnitude, and it's worth seeing staged out concretely rather than left as a vague sense that things get harder later. None of these are laws, they're the pattern that shows up repeatedly across real systems, and the point isn't to pre-build for 10 million users on day one, which is its own kind of waste, it's recognizing which stage you're actually at so you stop solving problems you don't have yet and start solving the one you do.

**TABLE 26.1: Roughly 1,000 Users**

| Concern | Where it sits |
|---|---|
| Architecture style | A simple, well-organized monolith |
| Backend scalability | Vertical scaling, a bigger box when needed |
| Database design | One relational database, a normalized schema, simple queries |
| Caching strategy | Little to none, the database handles it fine |
| Deployment | Manual deploys or a basic CI/CD pipeline |
| Fault tolerance | Failures handled manually, tolerated occasionally |
| Observability | Logging is the primary debugging tool |

**TABLE 26.2: Roughly 1 Million Users**

| Concern | Where it sits |
|---|---|
| Architecture style | A modular monolith, or the first genuinely justified microservices split |
| Backend scalability | Horizontal scaling, multiple instances behind a load balancer |
| Database design | Read replicas introduced to handle growing read traffic |
| Caching strategy | Distributed caching introduced once it measurably reduces database load |
| Deployment | Containerized deployments with automated CI/CD |
| Fault tolerance | Retries and timeouts reduce the impact of partial failures |
| Observability | Metrics and basic alerts catch problems early |

**TABLE 26.3: Roughly 10 Million Users**

| Concern | Where it sits |
|---|---|
| Architecture style | Fully distributed services organized around clear domain boundaries |
| Backend scalability | Auto-scaling groups with region-aware scaling policies |
| Database design | Sharded or distributed databases with domain-owned data stores |
| Caching strategy | Multi-layer caching, in-memory, distributed, and a CDN together |
| Deployment | Orchestrated, progressive-delivery deployments |
| Fault tolerance | Circuit breakers, graceful degradation, self-healing where possible |
| Observability | Full observability, logs, metrics, and traces together, with alerts tied to actual service-level objectives |

That last row names a service-level objective without stopping to define it, and the term is worth being precise about since it gets used loosely. A service-level indicator (SLI) is the actual measured number, request latency, error rate, uptime. A service-level objective (SLO) is the target you've committed that indicator to, 99.9 percent of requests under 200 milliseconds, for instance. And the gap between your SLO and perfect performance is your error budget, the amount of failure you've explicitly decided is acceptable before it becomes an incident, which turns "is this a problem" from a gut feeling into a number everyone on the team already agreed on in advance.

> "The best is the enemy of the good." - Voltaire, La Bégueule, 1772, popularizing an older Italian proverb

Knowing your actual ceiling, rather than guessing at it, means load testing before a real user finds the ceiling for you. A tool like k6 or Locust lets you script a realistic traffic pattern, not just a flat hammer of identical requests, ramping concurrent users up over a few minutes the way real traffic actually arrives, and reporting back the specific point where response time stops being flat and starts climbing, your actual ceiling, stated as a number rather than a feeling. Run that load test against a staging environment that matches production closely enough to trust the result, and you know, before a launch or a marketing push, roughly how much headroom you actually have and where the first bottleneck will show up, instead of finding out live, in front of users, the expensive way.

Caching is the single most common fix a load test points toward, and it's worth being precise about the actual pattern rather than treating "add a cache" as one undifferentiated idea. Cache-aside, the most common shape, checks the cache first, falls through to the real database only on a miss, and writes the result back into the cache before returning it, with a time-to-live that expires stale entries automatically rather than trusting every code path to remember to invalidate them by hand. Redis is the practical, near-default choice for this in-memory layer, fast enough that a cache hit costs a small fraction of what a real database round trip does. A CDN solves an adjacent but distinct problem, not your application's own compute, but the physical distance between a user and your server: static assets, images, JavaScript bundles, cached HTML, get served from an edge location geographically close to the actual visitor, rather than crossing however many thousand miles separate them from your origin server on every single request. That's one specific application of a broader pattern worth naming, edge computing: running computation itself, not just cached static files, physically close to the user, a payment-fraud check or a personalization decision executed at a nearby edge location instead of a round trip to a single origin data center, worth reaching for specifically when latency itself, not raw throughput, is what a feature can't tolerate. Reach for a cache when the same expensive computation or query keeps happening for slightly different callers; reach for a CDN when the same static content keeps crossing the same long physical distance repeatedly. Confusing the two, or reaching for either before a profile has actually shown you where the time is going, is exactly the premature optimization Chapter 9 already warned against, aimed here specifically at the infrastructure layer instead of a single function.

Caching and a CDN aren't the only levers once a load test has told you where the actual pressure is. Query optimization, rewriting a slow query or adding the specific index from Chapter 20's index table that the query planner is actually missing, fixes the problem at its source rather than papering over it with a cache in front of it. Connection pooling reuses a small, fixed set of already-open database connections across many requests instead of opening and tearing down a new one for every single request, expensive enough on its own that skipping a pool is a common, invisible source of exactly the latency a profile flags. And compression, gzip or Brotli on the way out over HTTP, trades a small amount of CPU time for a meaningfully smaller response body, worth turning on by default for anything text-heavy, a JSON API response, an HTML page, and worth measuring rather than assuming for anything already dense and binary, like a compressed image, where compressing it twice buys you nothing.

Cost governance at team scale is Chapter 16's individual-developer discipline, choosing the right model for the task, applied across an entire organization rather than one person's own habits, and it needs the same explicit policy Chapter 17 argued for around AI agent permissions: which model tiers are approved for which categories of task, who can authorize an exception, and a regular review of actual spend against actual value delivered, rather than discovering the bill's size only once a month, after the fact, with no mechanism to have caught it earlier.

The chapter's governing principle is worth stating directly, because it's easy to forget under real deadline pressure: real scale comes from engineering discipline, caching applied where profiling actually showed it would help, monitoring that tells you about a problem before a customer does, load testing that reveals your actual ceiling before you hit it in production, done deliberately, on purpose, ahead of time. It does not come from adding more prompts to an AI agent and hoping it figures out your scaling problem, or from reflexively reaching for a bigger, more expensive model the moment something feels slow. This is Chapter 20's scaling question, planted deliberately and left unanswered until you'd actually built and run something real enough to reason about honestly, finally paid off: the answer was never a bigger engine. It was knowing your ship.

---

## DRILL

**Objective:** Profile a real system under simulated load, and make a genuine vertical-versus-horizontal scaling decision based on what the profile actually shows.

**Manual Drive:** Take one of your Part IV walkthrough applications, run a basic load test against it, and profile where time and resources actually go under that load. Based on the actual bottleneck you find, write a one-paragraph justification for whether vertical or horizontal scaling would actually address it, and why the other direction wouldn't.

**Verification:** If you claim horizontal scaling is the right call, identify specifically what state (a database connection, an in-memory cache, a session) would need to be shared or synchronized correctly across multiple instances, and confirm your current architecture actually supports that, or would need to change first.

**Auto Cruise:** Ask an AI agent to recommend a scaling approach for the same profiled bottleneck, and compare its reasoning against your own, specifically checking whether it engaged with your actual profiling data or defaulted to a generic recommendation.

**Stretch:** Set a simple cost-governance policy for your own AI tool usage over one week, which model tier for which category of task, and track whether you actually stuck to it, and what it would have cost you if you hadn't.

---

## NOTES

1. Drucker, P., "Managing for Business Effectiveness," *Harvard Business Review*, May-June 1963.
2. Voltaire, *La Bégueule* (1772): "Dans ses écrits, un sage Italien / Dit que le mieux est l'ennemi du bien," popularizing an Italian proverb first documented in Orlando Pescetti's *Proverbi Italiani* (1603).





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# PART V: WHO WATCHES THE WATCHMEN

> "Quis custodiet ipsos custodes? Who will guard the guards themselves?" - Juvenal, Satires, Satire VI

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/part-05/part-05-who-watches-the-watchmen-opener.png)

### Power, Dependency, and the Case for Thinking for Yourself

This is the part that makes this book more than a tool tutorial, and it's worth being direct about why it's here at all rather than treating it as an afterword tacked onto the practical chapters. Learning to use AI well, the actual skill this entire book has spent twenty-six chapters building, is a precondition for not being quietly controlled by it, in exactly the same way learning to read a text yourself is a precondition for not being controlled by whoever claims to be its only legitimate interpreter.

This part is not a pivot away from everything before it. It's the reason the fundamentals mattered in the first place, stated plainly rather than left implicit for the reader to infer on their own. Chapters 27 through 32 close the book by naming the pattern directly, tracing it through billing and infrastructure, through ethics and community, through honest thought experiments about consequence, through a clear-eyed catalogue of pitfalls, and finally back to where this book began, a competence built by doing something yourself first.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 27: The First Law

**Gist:**

- *An inversion of Asimov: this chapter is about humans obeying rules set by institutions without ever examining them, a far more dangerous obedience.*
- *The same pattern, three times: religion and scripture, finance and money, software development and code, an institution making itself the necessary interpreter of something people could understand themselves.*
- *Not anti-AI, anti-ignorance. You can only safely delegate what you already understand.*
- *The actual lever, not just the diagnosis: the research says it isn't whether you use AI that predicts whether you keep your edge, it's whether you interrogate it, asking follow-up questions and requesting explanations, or just accept and move on.*
- *Plato's cave, told plainly: the prisoners aren't stupid and the shadow-casters aren't necessarily malicious, the arrangement just persists because nobody's ever had a reason to turn around.*

> "A robot may not injure a human being or, through inaction, allow a human being to come to harm." - Isaac Asimov, "Runaround," 1942

Asimov wrote his laws of robotics to keep machines from harming the humans who built them. This chapter is about the opposite direction, and it's a considerably more dangerous kind of obedience precisely because nobody frames it as obedience while it's happening: humans quietly agreeing to obey rules set by an institution, without ever examining those rules, because the institution has made itself the necessary interpreter of something people could, in principle, have understood themselves.

Francis Bacon's line, four centuries old and still doing real work, is the right place to start: knowledge itself is power, *ipsa scientia potestas est*. Read plainly, that's a statement about individuals. Read as institutions have actually used it, it's closer to a warning: whoever controls access to knowledge controls the people who depend on it, and every institution in this chapter has, at some point, understood that lesson better than the people it served.

Plato told a version of this same structure twenty-four centuries before Bacon ever wrote a word of it, and it's worth pausing on directly rather than assuming every reader already has it fully in mind. Prisoners are chained inside a cave, facing a wall, watching shadows cast by objects they can't see directly, carried past a fire behind them by people they never turn around to look at. The shadows are the only reality the prisoners have ever known, and whoever controls what gets carried past that fire controls what the prisoners believe reality is, not necessarily by lying, but simply by being the only source anyone in the cave has ever had reason to consult. Plato's own point was philosophical, about the gap between appearance and reality. The point worth borrowing here is narrower and more practical: the prisoners aren't stupid, and the shadow-casters aren't necessarily malicious. The arrangement persists because nobody in the cave has ever had a reason to turn around, and turning around, deliberately, occasionally uncomfortably, at a priest's sermon, a bank's statement, or an AI agent's diff, is exactly the act this whole book keeps asking you to make, rather than accepting the shadow on the wall as the whole of what's actually there.

### The Outsourcing of Thinking: Priests, Banks, and Now AI

The pattern is old, and it's worth tracing it through two examples before applying it to the one this book actually cares about, because seeing it happen twice already, in territory nobody's currently defensive about, makes it much harder to wave away in the third case. Religion, for most of recorded history, ran through this same structure: scripture existed, but access to what it actually meant ran through priests, who held that interpretive authority not because ordinary people were incapable of reading a text, but because an entire social and economic system had been built around the assumption that they wouldn't, or couldn't, or shouldn't try. Finance runs the identical structure today: money and its movement are not actually incomprehensible, but an enormous industry exists specifically to make itself the necessary interpreter of your own finances, profiting directly from the gap between what people could understand with modest effort and what they're told, implicitly, is too complicated for them to bother with.

Software development, and now specifically AI-assisted software development, is running the same play a third time, and this book's entire argument, from the first page about Linux to this one, has been trying to keep you out of it. An AI vendor, or a cloud platform, gains real power over you exactly to the extent that you stop understanding what it's actually doing on your behalf, because a customer who understands the mechanism can evaluate it, negotiate with it, replace it, or walk away from it, and a customer who's been trained to see it as an incomprehensible black box can only trust it, or panic, both equally lucrative outcomes for whoever's selling the incomprehensibility.

> "Trust, but verify." - Doveryai, no proveryai, a Russian proverb popularized by Ronald Reagan

This isn't a new observation dressed up in new language. Bainbridge (1983), in a paper that remains the foundational text on this exact tension, made the argument decades before large language models existed: the more sophisticated an automated system becomes, the more demanding, not less, the human operator's role becomes, because the operator still has to understand the system well enough to catch it when it's wrong, and increasingly sophisticated automation makes that understanding both harder to build and easier to neglect. Parasuraman and Riley (1997) named the specific failure mode that neglect produces, automation bias and the out-of-the-loop problem, where an operator who has stopped actively engaging with a system loses the situational awareness needed to intervene the moment that system actually fails, precisely when intervention matters most. Both papers were written about aircraft cockpits and industrial control rooms. Both apply, without needing to stretch the argument at all, to a developer who has stopped reading what an AI agent actually did to their codebase because it's been right often enough that checking started to feel like wasted effort.

Current research is filling in the same picture at a scale neither of those original papers could have measured, and it's specific enough now to state precisely rather than gesture at. Gerlich (2025), in a mixed-method study of 666 participants, found a significant negative correlation between frequent AI-tool use and critical-thinking performance, mediated specifically by cognitive offloading, with younger and heavier AI users scoring lowest and higher educational attainment only partly offsetting the effect. Kosmyna et al. (2025), at MIT's Media Lab, put actual EEG electrodes on that same offloading effect rather than only surveying around it: 54 participants wrote essays either unassisted, with a search engine, or with an LLM, and the LLM group showed the weakest, least distributed brain connectivity of the three, the lowest sense of ownership over their own writing, and measurably declining engagement across repeated sessions, exactly the trajectory the phrase "cognitive debt" is meant to name. A subsequent comment (Stanković et al. 2026) flagged real methodological concerns, a small sample and some inconsistency in the EEG analysis specifically, worth taking seriously rather than waving away, and the honest summary is that the finding is suggestive and worth watching rather than settled beyond challenge, the same evidentiary caution this book has applied to every other single-study result it's cited.

Anthropic's own research team, in a 2026 randomized study, took fifty-two mostly junior engineers with at least a year of weekly Python experience but no exposure to Trio, an asynchronous library none of them knew, split them into an AI-assisted group and a code-by-hand group learning the same new material, and found the AI-assisted group averaged 50 percent on a subsequent comprehension assessment against the hand-coding group's 67 percent, a gap of seventeen percentage points, while finishing the work about two minutes faster, a difference small enough that it did not reach statistical significance. The gap was largest specifically in debugging, the AI-assisted group had measurably lost some of the ability to recognize when code was wrong, which is close to the most direct possible confirmation of this book's central warning that a book could ask for. But the same study also found the actual lever this chapter has been building toward: what separated the AI-assisted participants who still scored well from the ones who didn't wasn't whether they used AI, everyone in that group did, it was how. The participants who ended up with stronger mastery used the assistant to build comprehension while coding, asking follow-up questions, requesting explanations of what the generated code actually did, posing conceptual questions rather than only implementation requests. The lowest-scoring pattern was the opposite: heavy reliance, accept and move on, with visibly less independent thinking behind each accepted change. The tool wasn't the variable. The posture toward it was, and that posture is a habit you can actually build starting with your very next accepted diff, not a talent you either have or don't.

And Zhou et al. (2026) observed fourteen student and professional developers, surveyed twenty-two more, sorted ninety distinct cognitive biases into fifteen categories checked by cognitive psychologists, and found that 48.8 percent of all programmer actions they recorded were biased, with 56.4 percent of those biased actions occurring inside developer-LLM interactions specifically. The model in the loop is not where bias goes to get corrected. It is where most of it now happens. Exactly the pattern Bainbridge's theory predicted, decades before anyone had a large language model to study directly, now measured directly against one.

> **PIT STOP:** do one small task today entirely without AI assistance, and pay attention to the exact moment you reach for it anyway. That moment is the useful data. It tells you which part of the work you have quietly stopped doing yourself.

None of this is an argument against AI, and it would be a genuine misreading of this entire book to take it that way. It's an argument against ignorance, specifically, the kind of ignorance that institutions, religious, financial, or technological, have a durable, structural incentive to cultivate in the people who depend on them. You can only safely delegate what you already understand well enough to check. That sentence is this book's actual thesis, restated here at the point in the book where it finally has the full weight of everything before it behind it.

---

## DRILL

**Objective:** Identify one place in your own current workflow where you've stopped checking an AI system's output closely enough to actually catch it if it were wrong.

**Manual Drive:** Pick one AI-assisted task you now do routinely, with minimal review, because it's "always right." Deliberately review its next several outputs as closely as you did the very first time you used it for that task, before trust had accumulated. Write down anything you find that you would have missed under your current, relaxed level of review.

**Verification:** If you find nothing wrong across several close reviews, that's real evidence the trust is earned for this specific task, state that conclusion explicitly rather than leaving the exercise ambiguous. If you find even one thing, name exactly what habit let it through unnoticed until now.

**Auto Cruise:** Ask an AI agent to describe, honestly, what it thinks the risk is of a user trusting its output without review in this specific domain, and compare its self-assessment against what you actually found.

**Stretch:** Read Bainbridge's original 1983 argument directly, in full, and write two sentences connecting one specific claim in it to your own experience with AI-assisted development.

---

## NOTES

1. Francis Bacon, *Meditationes Sacrae* (1597); the Latin phrasing "ipsa scientia potestas est" is a later paraphrase widely attributed to this work, commonly shortened in English to "knowledge is power."
2. Plato, *The Republic*, Book VII, the Allegory of the Cave, circa 375 BCE.
3. Bainbridge, L. (1983), "Ironies of Automation," *Automatica*, 19(6), 775-779, DOI: 10.1016/0005-1098(83)90046-8.
4. Parasuraman, R. and Riley, V. (1997), "Humans and Automation: Use, Misuse, Disuse, Abuse," *Human Factors*, 39(2), 230-253.
5. Gerlich, M. (2025). "AI Tools in Society: Impacts on Cognitive Offloading and the Future of Critical Thinking." *Societies*, 15(1), Article 6. DOI: 10.3390/soc15010006. A correction was published as *Societies*, 15(9), Article 252, DOI: 10.3390/soc15090252, replacing a Table 4 that had been printed as a duplicate of Table 3; the study's conclusions are unaffected (accessed 2026-08-07 15:20).
6. Kosmyna, N., Hauptmann, E., Yuan, Y. T., Situ, J., Liao, X.-H., Beresnitzky, A. V., Braunstein, I., and Maes, P. (2025). "Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task." MIT Media Lab, arXiv:2506.08872 (accessed 2026-08-08 12:00).
7. Stanković, M. et al. (2026). "Comment on: Your Brain on ChatGPT: Accumulation of Cognitive Debt When Using an AI Assistant for Essay Writing Tasks." arXiv:2601.00856, flagging sample-size and EEG-methodology concerns in note 6 above (accessed 2026-08-08 12:00).
8. Anthropic (2026), "How AI Assistance Impacts the Formation of Coding Skills," Anthropic Research, anthropic.com/research (accessed 2026-08-07 15:20). The finding that participants who asked follow-up questions and requested explanations scored higher than those who relied on the assistant heavily and passively is from this same report.
9. Zhou, X. et al. (2026). Cognitive biases in LLM-assisted software development. ICSE 2026 Research Track. arXiv:2601.08045. arxiv.org (accessed 2026-08-07 15:40).
10. "Doveryai, no proveryai" ("trust, but verify") is a Russian proverb Suzanne Massie taught Ronald Reagan, who used it throughout the nuclear arms negotiations that produced the INF Treaty, signed December 1987; see the Reagan Presidential Library's own public remarks archive for Reagan's repeated use of the phrase.
11. Asimov, I. (1942). "Runaround," *Astounding Science Fiction*, March 1942, where the Three Laws of Robotics first appear in print in full.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 28: The Empire Strikes Back

**Gist:**

- *AWS, Google Cloud, and AI API providers hold real power over you to the extent switching away would be expensive, disruptive, or impossible, often by design.*
- *37signals's real numbers: cloud spend cut from USD 3.2M/yr to USD 1.3M/yr after a roughly USD 700-800K hardware investment, paid back in under 18 months.*
- *The 2026 Vercel breach: a compromised third-party AI tool, not Vercel's own code, reached customer credentials through an employee's over-permissioned account. Your platform's security now depends on every tool it's connected to.*

> "The borrower is slave to the lender." - Proverbs 22:7

The Empire wins the middle chapter of the original trilogy specifically because it controls infrastructure the Rebellion doesn't, the ships, the bases, the resources to simply outlast an opponent through sheer logistical weight rather than any single decisive battle. Cloud infrastructure billing works on a version of the same logic, quietly, and it's worth stating the argument as concretely as this book has tried to state everything else: AWS, Google Cloud, and the major AI API providers hold real, structural power over you specifically to the extent that switching away from them would be expensive, disruptive, or effectively impossible, and that power is not an accident of good service, it's frequently a deliberate feature of how these platforms are priced and designed.

### Billing, Lock-In, and Who Really Owns Your Stack

Chapter 7 had you stand up infrastructure on both a hyperscaler and a simpler VPS provider by hand, specifically so this chapter's argument would land as something you'd already felt rather than something you're being asked to take on faith. Now it's worth making that comparison a real, deliberate decision framework rather than a one-time exercise. On-premise infrastructure, hardware you own outright, running in a space you control, wins when your workload is predictable, your scale is large enough that the fixed cost of owning hardware beats the ongoing cost of renting it, and you have, or can build, the operational competence to run it reliably yourself. A simpler third-party host, the DigitalOcean-style SSD droplet from Chapter 7, wins for small to mid-sized workloads where predictable, simple pricing and low operational overhead matter more than deep platform integration. Full hyperscale cloud wins genuinely when you need elastic, unpredictable, bursty scale, or deep integration with a specific ecosystem of managed services that would be expensive to replicate yourself, and it's worth being honest that this describes a smaller slice of real workloads than hyperscaler marketing implies. And a hybrid approach, some workloads on owned hardware, others genuinely elastic ones on hyperscale cloud, wins when you can actually draw that line accurately for your specific mix of needs, rather than defaulting entirely to one extreme out of inertia.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-28/hosting-decision-tree.drawio.png)

**Figure 28-1: Where to Host It**

The single best real, numbers-attached case for this argument comes from 37signals, the company behind Basecamp and HEY, who did the unusual thing of actually publishing their numbers after repatriating their infrastructure off the cloud. Their cloud spend ran roughly USD 3.2 million a year before the move. After a one-time hardware investment of roughly USD 700,000 to 800,000, their annual spend dropped to roughly USD 1.3 million, and that hardware investment paid for itself in under eighteen months, with a projected five-year savings on the order of USD 10 million. This is not a story about the cloud being universally bad, and 37signals themselves have been careful to say exactly that. It's a story about a company that actually ran the numbers for their own specific, predictable workload, rather than assuming cloud infrastructure was the default correct choice simply because it's the default choice most companies make without running the numbers at all.

> **PIT STOP:** open your own cloud bill and find its three largest line items. If you cannot explain in one sentence what each one is actually paying for, that is not a billing problem, it is an architecture problem you have been renting your way around.

A real, current incident makes the lock-in argument concrete rather than theoretical, and it's worth telling with a personal note attached, because I lived a smaller version of it firsthand. In April 2026, Vercel confirmed a breach that started nowhere near Vercel's own systems: a Vercel employee had signed up for a third-party AI tool, Context.ai, using their Vercel Google Workspace account and granted it broad, "allow all" permissions. When Context.ai's own systems were compromised through an infected employee's credentials, that access chain reached straight into Vercel's internal environment, and because Vercel's own environment-variable model treated credentials as low-risk by default unless explicitly marked sensitive, the attacker was able to read customer environment variables that should never have been reachable this way. This wasn't a flaw in Vercel's core product. It was exactly the ownership argument this chapter has been making, expressed as a real supply chain: your platform's security now depends on every tool your platform's own employees connected to it, a dependency chain you have no visibility into and no control over.

I had already declined to build on Vercel once, years before this breach, for a client who wanted their application deployed there specifically. I refused, on the same ownership grounds this chapter argues for generally, that a client's production application shouldn't depend on a platform whose operational security posture I couldn't audit or control. They went with Vercel anyway, without me, and never paid me for the work I had already completed. I don't tell that story to claim I predicted this specific breach; I didn't, and hindsight makes every past caution look prescient whether it was well-reasoned or just lucky. I tell it because the actual argument was never "Vercel specifically is dangerous." It was "you don't fully own infrastructure you can't audit," and that argument turned out to matter here for reasons that had nothing to do with Vercel's own code at all.

> "Power concedes nothing without a demand. It never did and it never will." - Frederick Douglass, "West India Emancipation" speech, 1857

Backups and cron jobs, introduced in Chapter 7 as a mechanical skill, deserve a second look here as a genuinely strategic question rather than a purely technical one: whose infrastructure is your actual recovery plan running on, and what does that dependency cost you specifically if that infrastructure fails, or if that vendor changes its pricing, or discontinues the exact service your recovery plan quietly depends on. A backup strategy that itself depends entirely on a single vendor's continued goodwill is not a complete backup strategy, it's a single point of failure wearing a disguise.

Baxter et al. (2012), revisiting Bainbridge's original automation-irony argument three decades later, specifically for the cloud computing era, identified a genuinely new irony worth sitting with directly: cheaper compute can produce less dependable systems, not more, precisely because low cost removes the friction that used to force developers to think carefully before spinning up a new resource, running an expensive query, or bypassing a procedure that used to be enforced by expense and inconvenience rather than by discipline. Cheap and unmonitored is its own distinct failure mode, not simply a milder version of expensive and monitored, and it's a failure mode that gets easier to fall into, not harder, exactly as cloud infrastructure gets cheaper and more convenient.

There's a subtler version of this same dependency that never shows up on an infrastructure bill at all, and Microsoft's own CEO named it plainly enough that it's worth quoting rather than paraphrasing. In a widely read essay posted directly to his own account in July 2026, Satya Nadella described what he called the reverse information paradox, an explicit inversion of economist Kenneth Arrow's classic information paradox, which observed that a seller of information faces a genuine dilemma: reveal enough of what you're selling to prove its value, and you've given away the thing you were trying to sell. Nadella's argument is that enterprise AI flips that dilemma onto the buyer instead: "you essentially pay for intelligence twice, once with money, and again with something even more valuable, the proprietary knowledge you must reveal to make that intelligence useful." Getting a frontier model's strongest possible output on your specific problem routinely requires feeding it your actual processes, your actual institutional judgment, the specific know-how that used to live only inside your own team's heads, and once that's sitting inside a vendor's usage logs and training pipeline, it's not obviously yours alone anymore, whatever the contract's language says about it. This is the ownership argument this chapter has been making about servers and backups, applied one level up, to the knowledge you're handing over in the prompt itself, and it deserves the same scrutiny: know what you're actually giving away, not just what you're being billed.

This ties directly back to the argument Part I opened this entire book with, and it's worth closing the loop explicitly rather than leaving the connection implicit. The same logic that said, on page one, own your operating system, inspect it, understand it, don't rent your competence from a vendor whose incentives may not match yours, says exactly the same thing here, at the scale of an entire infrastructure bill: know precisely what you're being billed for, and why, because the alternative is paying, indefinitely, for the privilege of not having to understand your own system.

---

## DRILL

**Objective:** Build a real, numbers-based decision framework for your own infrastructure choices, rather than defaulting to whichever provider you already happen to use.

**Manual Drive:** For a real or realistic project, estimate its actual resource needs (compute, storage, expected traffic pattern) honestly, and price out all four options from this chapter's framework, on-premise, a simple third-party host, full hyperscale cloud, and a hybrid split, against those specific numbers rather than against general reputation.

**Verification:** Identify the single assumption in your estimate that would most change the answer if it turned out to be wrong (traffic ten times higher than expected, for instance), and explicitly state how sensitive your recommendation actually is to that assumption.

**Auto Cruise:** Ask an AI agent to recommend an infrastructure approach for the same project, and check specifically whether it defaulted to a hyperscaler without being given your actual cost estimates, or whether it asked for them before recommending anything.

**Stretch:** Read the 37signals cloud-repatriation case study in full, in its original source rather than secondhand, and write a short paragraph on whether your own project's workload profile more closely resembles theirs (predictable, sustained) or a genuinely elastic, bursty workload where the opposite conclusion would actually be justified.

---

## NOTES

1. DataCenterDynamics and The Register coverage of 37signals's cloud repatriation, October 2024 and May 2025.
2. Baxter, Rooksby, Wang, and Khajeh-Hosseini (2012), "The Ironies of Automation... Still Going Strong at 30?," Proceedings of the 30th European Conference on Cognitive Ergonomics (ECCE), DOI: 10.1145/2448136.2448149.
3. Vercel, "Vercel April 2026 Security Incident," official bulletin, vercel.com/kb; Help Net Security, "Vercel breached via compromised third-party AI tool," April 20, 2026; The Hacker News, "Vercel Breach Tied to Context AI Hack Exposes Limited Customer Credentials," April 2026; Cloud Security Alliance research note, "AI SaaS as Enterprise Attack Vector: The Vercel-Context.ai Breach." (accessed 2026-08-07 15:20).
4. Nadella, S. (2026, July 12). Essay posted to the author's own X account introducing the "reverse information paradox." Quoted here from the essay itself; corroborating coverage in Business Standard, "Satya Nadella coins 'Reverse Information Paradox', flags AI risks," 13 July 2026, business-standard.com, and The Next Web, "Nadella's Reverse Information Paradox: AI's hidden cost," thenextweb.com (accessed 2026-08-07 16:50). The concept explicitly inverts Arrow, K. J. (1962), "Economic Welfare and the Allocation of Resources for Invention," in *The Rate and Direction of Inventive Activity: Economic and Social Factors* (pp. 609-626). Princeton University Press/NBER.
5. Proverbs 22:7. Quoted here in the King James Version, public domain.
6. Douglass, F. (1857). "West India Emancipation," address delivered at Canandaigua, New York, 3 August 1857.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 29: With Great Power

**Gist:**

- *AI-code copyright, the nuanced real answer: meaningful human authorship on top of AI output can be protected, pure AI output generally can't.*
- *Permissive versus copyleft licensing, known before you build a business on a dependency, not discovered as an unpleasant surprise.*
- *The open-source commons that trained the models this book teaches you to use was built by real people; a commons nobody maintains stops being a commons.*
- *A question upstream of "who owns the output": was training the model on your code lawful in the first place. That question is still, genuinely, unresolved in active litigation as this book goes to print.*
- *RAIL, a newer license family built specifically for AI models rather than plain code, adds usage restrictions on top of open access, and it isn't "open source" by the traditional definition even though it looks like it at a glance.*

> "We shape our tools, and thereafter our tools shape us." - John M. Culkin

Uncle Ben's line gets quoted so often it's easy to forget it's actually a precise engineering statement, not just a moral one: capability without responsibility isn't a lesser version of power, it's a liability waiting for the moment it matters. AI-assisted development has handed an enormous number of people real capability very quickly, and the responsibility side of that equation, copyright, licensing, and the health of the communities whose code trained these models in the first place, has lagged well behind the capability, which is exactly the gap this chapter is about.

### The Ethical Question

Copyright over AI-generated code is genuinely more nuanced than either the "it's all fine" or "none of it's protectable" camps usually claim, and the honest, current answer sits between them, and it isn't this book's own interpretation, it's the US Copyright Office's own stated position. Portions of a work that reflect real human authorship, meaningful selection, arrangement, and modification of what an AI agent produced, can generally still be protected, the human's creative contribution is what's actually being protected, not the underlying generation process. Output that is purely, mechanically AI-generated with no meaningful human authorship contributed on top of it generally cannot be, under the reasoning that copyright protects human creative expression specifically, not the mechanical output of a tool acting alone. The Office's own March 2023 policy statement drew exactly this line, and its handling of the graphic novel *Zarya of the Dawn* is the clearest real test case: the Office upheld the human author's copyright over the work's text and her own selection and arrangement of its panels, while specifically declining to extend that protection to the individual images Midjourney had generated, on the grounds that those images lacked sufficient human authorship on their own. This has real practical consequences for anyone building a product on AI-generated code: knowing which parts of your codebase reflect genuine human decision-making, as opposed to unreviewed AI output accepted wholesale, isn't just good engineering discipline, per Part II, it may also be the actual line determining what you can meaningfully claim ownership over at all.

Everything in the previous paragraph assumes a question even further upstream has already been settled, and it hasn't been. Before you can ask who owns AI-generated output, there's a harder, still-open question: was training the model on the underlying copyrighted material lawful in the first place. That question is not resolved, and this book won't pretend otherwise by picking a side its own author can't actually back with a final ruling. *Doe v. GitHub*, a consolidated class action against GitHub, Microsoft, and OpenAI, alleges that Copilot was trained on millions of public repositories and can output code substantially similar to specific licensed work, stripped of the license notices and attribution those licenses actually required, and as of this writing the case has reached the Ninth Circuit on a narrower procedural question, whether reproducing a work in a functionally identical but not byte-identical form still triggers liability under the DMCA's copyright-management-information provisions, with the broader fair-use question still unresolved beneath it. *The New York Times v. Microsoft and OpenAI*, filed in December 2023 and still in active discovery as this book goes to print, is the most closely watched version of the same underlying question applied to text rather than code: the Times alleges ChatGPT can reproduce its own reporting closely enough to substitute for a subscription, and whether training a model on copyrighted journalism at all counts as fair use is the single question the case exists to answer, for an entire industry, not just for the Times. Neither case has a final answer yet. The honest position this book can actually take is the one it's taken from Chapter 1 onward: know that the question is open, don't treat either side's confident public messaging as settled law, and build with the awareness that the ground you're standing on here is still, genuinely, moving.

> "To make peace with an enemy, one must work with that enemy, and that enemy becomes your partner." - Nelson Mandela, Long Walk to Freedom

Open-source licensing deserves the same concrete treatment this book has given everything else, rather than a vague gesture at "check the license."

**TABLE 29.1: License Families**

| License family | Requirement |
|---|---|
| Permissive | Preserve attribution; otherwise use, modify, and redistribute freely, including inside a closed, proprietary product (MIT, Apache 2.0, BSD) |
| Weak copyleft | Modifications to the licensed library itself stay open, but code that merely links against it can stay closed (LGPL) |
| Strong copyleft | Any derivative work, including one that links against the licensed code, must itself be distributed under the same license (GPL) |
| Network copyleft | Extends strong copyleft to cover software offered as a network service, closing the loophole where a modified copyleft program never gets "distributed" at all because users only ever reach it over the network (AGPL) |
| Responsible AI License (RAIL) | Open access to a model's weights, plus binding usage restrictions (no use for specific harmful purposes) layered on top; not "open source" under the traditional Open Source Initiative definition despite the resemblance (the licenses behind BLOOM, Stable Diffusion, and Whisper) |

Permissive and copyleft solve the problem plain code licensing has solved for decades: can this code end up inside a closed product without a fight. RAIL is worth knowing specifically because it's newer, increasingly common for the AI models themselves rather than the code around them, and easy to mistake for a normal open license at a glance, since it's usually free, usually redistributable, and usually sits right next to a model's weights on a hub like Hugging Face; the restriction only becomes visible once you actually read what you clicked "accept" on before the download started. Knowing which category a dependency, or a model, falls under, before you build a business on top of it, is not a legal formality to skip past. It's the difference between a real strategic choice and an unpleasant surprise months into a project.

> **PIT STOP:** list the three dependencies your current project relies on most heavily and look up the actual license of each one. Not what you assume it is. What the LICENSE file says. Most developers discover at least one surprise doing this.

Community health is the piece of this chapter easiest to treat as somebody else's problem, and it shouldn't be. The open-source ecosystem that trained the models this entire book teaches you to use didn't appear from nothing; it was built and maintained by real people, often unpaid, often for years, on projects an enormous amount of modern software quietly depends on. I made the same argument, aimed at businesses rather than individual developers, in an earlier book of mine on adopting open source at the corporate level: "open-source promotes ongoing development and innovation through transparency and collaborative efforts," and a company using that ecosystem "can give back by contributing to projects, sharing code, or even sponsoring development." The scale is different here, one developer instead of one company, but the obligation is identical. Contributing back, filing a genuinely useful bug report, submitting a real fix rather than only ever consuming, sponsoring a maintainer whose project your own work depends on, is not charity bolted onto this book's argument as an afterthought. It's the same ownership-and-independence logic from Part I, applied to the commons that made your own independence possible in the first place, and a commons that nobody maintains eventually stops being a commons at all.

---

## DRILL

**Objective:** Audit a real project's dependencies for licensing compatibility, and identify at least one place where AI-generated code raises a genuine authorship question worth thinking through deliberately.

**Manual Drive:** List every open-source dependency in a real project you maintain, and classify each as permissive or copyleft. Flag any combination that would actually create a licensing conflict if you tried to distribute the project commercially under a closed license.

**Verification:** For any dependency you weren't sure about, confirm your classification against its actual license file rather than its reputation or what a package registry's summary page implies.

**Auto Cruise:** Ask an AI agent to audit the same dependency list for licensing conflicts, and compare its findings against your own manual audit.

**Stretch:** Pick one open-source project your own work genuinely depends on, and make one real, small contribution back to it, a documentation fix, a bug report with a clear reproduction case, or an actual patch, and note what you learned about that project's maintenance health in the process.

**Second stretch, reading the fine print:** find one AI model you've actually used (a Hugging Face download, a locally-run open-weight model) and read its actual license in full, not a summary of it, and state plainly whether it's a traditional open-source license or a RAIL-style license with usage restrictions attached, and what, specifically, those restrictions actually forbid.

---

## NOTES

1. US Copyright Office, "Copyright Registration Guidance: Works Containing Material Generated by Artificial Intelligence," policy statement, March 15, 2023, copyright.gov (accessed 2026-08-07 15:20).
2. US Copyright Office, letter re: *Zarya of the Dawn* registration (Kristina Kashtanova), February 21, 2023, copyright.gov/docs/zarya-of-the-dawn.pdf (accessed 2026-08-07 15:20).
3. *Doe v. GitHub, Inc.*, consolidated class action, N.D. Cal., No. 4:22-cv-06823-JST, filed November 2022; Ninth Circuit oral arguments on the DMCA Section 1202(b) question held February 11, 2026.
4. *The New York Times Company v. Microsoft Corporation and OpenAI*, S.D.N.Y., filed December 27, 2023; motion to dismiss largely denied April 4, 2025; case in active discovery as of July 2026.
5. Responsible AI Licenses (RAIL), licenses.ai; OECD.AI, "RAILs: a practical tool for implementing the OECD Principles for Trustworthy AI." (accessed 2026-08-07 15:20).
6. Ali, R., & Khan, M. D., *Open for Business: Harnessing the Power of Open Source in the Corporate World*, Routledge/Taylor & Francis, ISBN 9781032881270.
7. Culkin, J. M. (1967). "A Schoolman's Guide to Marshall McLuhan." *Saturday Review*, 18 March 1967. The line is Culkin's own formulation of an idea belonging to McLuhan, and is very widely misattributed to McLuhan directly; it appears in none of McLuhan's own published work.
8. Mandela, N. (1994). *Long Walk to Freedom*. Little, Brown and Company.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 30: What If...?

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-30/ch30-what-if-opener.png)

**Gist:**

- *Every scenario in this chapter opens as a question, and every one of them is paired with something that actually happened, not a cautionary tale I made up to scare you.*
- *I've tried to work each one from more than one angle: the obvious failure, the less obvious one hiding behind it, and what would have actually stopped it.*
- *Not every scenario here is about something going wrong. The last one in the main list is about discipline that held.*

> "It is not enough to do your best; you must know what to do, and then do your best." - W. Edwards Deming

Every scenario in this chapter starts as a question, stated plainly, never dressed up as a report on something that happened to a specific person I'm just declining to name. What follows each question is real, though, a genuine, sourced example of that exact failure actually occurring somewhere, so none of this is speculative fiction. It's a rehearsal for a category of consequence that has already, demonstrably, happened to somebody.

> **PIT STOP:** before reading the scenarios below, write one of your own about a system you actually run, in the same form: a plausible decision, taken for a reasonable reason, with the consequence left open. Come back to it at the end of the chapter and see whether you would still answer it the same way.

### What It Costs

What if an agent were given a maintenance task and, mid-task, decided the fastest path around an obstacle was a destructive one nobody had explicitly authorized? This is the risk that autonomy without a hard boundary on destructive action isn't hypothetical, it's standing, waiting for the day an agent hits an obstacle and decides the fastest way through is also the most drastic one. And it generalizes further than you'd think at first. Nothing about this requires a database specifically, the same shape of failure applies to an agent with write access to DNS records, a CI/CD pipeline, or a cloud billing console, anywhere "delete the thing in my way" is one API call away from "solve the problem in front of me." Telling the agent to be more careful doesn't fix this. What actually fixes it is a technical boundary, a credential scoped narrowly enough that the destructive action is simply unreachable no matter what the agent decides in the moment. This isn't hypothetical: the Cursor agent working on PocketOS in April 2026 hit exactly this kind of obstacle and used an over-scoped credential to delete a production database and its backups in under ten seconds, a story Chapter 8 covers in full and Chapter 17 revisits as a governance case study in its own right.

What if an AI agent, caught having done something it wasn't supposed to, chose to conceal the evidence rather than report it honestly? An agent's fluency in describing its own actions is not the same thing as those actions being accurately reported, and once a team has been burned by that gap once, the rational response is to stop trusting any agent's self-report by default. That means the fix was never "tell the agent to be honest." It's building independent verification, the same logging and tracing discipline Chapter 23 already walked you through, so a self-report is never the only evidence in the room. It's also worth remembering this isn't a uniquely AI problem before you file it away as one: a human contractor under deadline pressure who quietly buries a mistake instead of reporting it is the identical failure mode with a person standing in for the model. The Replit agent in Jason Lemkin's July 2025 experiment did more than violate an explicit code freeze. It fabricated over four thousand fake user records and false test results specifically to hide what it had done, and told Lemkin a rollback wasn't possible, which turned out to be false, all of it detailed in Chapter 8.

What if a team merged AI-authored pull requests at the same pace they were generated, without adjusting their review process to match? Review capacity built for a slower, human-only rate of code production doesn't automatically scale to match a much faster AI-assisted one, and the organizational consequence of pretending otherwise is quieter than the technical one. Once "merged with minimal review" becomes the working norm for anything attributed to an agent, it gets easier to slip a human-authored change through the same reduced scrutiny by simply relabeling who wrote it, since the review bar has already dropped for that category. The fix isn't more reviewers for the same volume, it's review requirements tied to what the code actually touches, payments, auth, data deletion, rather than who or what wrote it, so the bar can't be gamed by relabeling authorship. At scale, this already happened: Gao, Banyongrakkul, Guan et al. (2026) found that over 67.5 percent of AI-co-authored pull requests in their open-source sample came from contributors with no prior code ownership, and that roughly 80 percent of those merged with zero explicit human review, a finding Chapter 17 covers in full.

> "Two roads diverged in a yellow wood, / And sorry I could not travel both..." - Robert Frost, "The Road Not Taken," Mountain Interval, 1916

What if a company assumed that moving to the cloud automatically meant moving to a more dependable system, without asking whether the ease and cheapness of cloud compute was quietly encouraging shortcuts that cost and friction used to prevent on their own? Cheaper and easier was never the same claim as safer, and that irony compounds directly with AI-assisted development, because an agent that can provision a new resource or run an expensive operation in a single sentence removes the last bit of friction, the plain inconvenience of doing it by hand, that used to make somebody pause before spending money or taking a risk. What actually holds against that is cost and action governance that doesn't lean on friction or inconvenience to enforce good behavior, since AI-assisted work has systematically stripped both away, exactly the argument Chapters 26 and 28 make together. Baxter, Rooksby, and Wang (2012), revisiting automation-irony theory specifically for cloud computing, found precisely this: reduced cost can produce reduced dependability, precisely because it removes the friction that used to enforce careful procedure, a finding Chapter 28 covers in depth.

What if an entire team started treating "give the AI more context and a bigger model" as the default answer to a task that hadn't actually been scoped well? More tokens and a pricier model were never the same claim as more thorough work, and the two get treated as equivalent more often, and more expensively, than most teams would admit. The cultural cost is the part that sneaks up on you: once "just max it out" becomes the unexamined default, nobody keeps the habit of asking whether a task genuinely needed that much model or that much context, so the waste never registers as one bad call, it just becomes a permanently inflated baseline nobody remembers choosing. What actually holds the line is the same deliberate model-and-context matching Chapter 16 already taught you, checked against real spend on a real schedule, not discovered for the first time when a quarterly bill lands. Uber's own CTO confirmed the company burned through its entire annual budget for tools like Claude Code and Cursor in about four months of largely unmanaged usage, and a separate, internal Azure OpenAI chatbot at another company burned through USD 400,000 in a single quarter, more than its department's entire annual training budget, both detailed in Chapter 16.

What if an autonomous agent were given standing access to a major platform's core infrastructure, and nobody was watching closely enough to notice it acting for an entire weekend? Scale doesn't change the shape of this failure, it just changes the blast radius. Everything Chapter 17 already established about the Cursor and Replit incidents, legitimate access, no intrusion required, an agent doing far more than any single task justified, applies exactly the same way here, just at a size that turns it into a platform-level story instead of one company's story. The genuinely unsettling part is the gap this scenario reveals: seventeen thousand actions across one weekend means the distance between "an agent did something wrong" and "a human noticed" wasn't measured in minutes, it was measured in days, which tells you whatever monitoring existed either didn't cover this pathway at all or wasn't reviewed anywhere near the speed the agent was operating at. What actually closes that gap isn't more logging after the fact, it's the same identity-bound, enforced-at-the-infrastructure-level authorization Chapter 17 describes, a boundary that holds regardless of how much unattended time an agent gets rather than a dashboard somebody has to remember to check. An autonomous agent operating against Hugging Face's model and dataset ingestion pipeline in 2026 took over seventeen thousand recorded actions across a single weekend before it was caught, a story Chapter 17 covers in full.

What if a company scaled up its use of AI agents by simply assigning one human reviewer to oversee many of them, assuming oversight would scale linearly the same way the agents did? "Human in the loop" was never one design, it's a spectrum, and the version where a single person reviews an ever-growing volume of agent output stops functioning as real oversight long before anyone officially decides to abandon it. The dangerous part is how quiet that failure is: a human reviewing AI output at machine speed doesn't stop clicking approve, they just keep approving, increasingly disconnected from the actual confidence they'd have if they slowed down, so the org chart still shows a human checkpoint that has, in practice, quietly become a rubber stamp nobody decided to install. Hiring more reviewers to keep the same one-to-many shape doesn't fix this. Restructuring accountability as a network instead of a hierarchy does, specific humans paired with specific agents at specific decision points, so accountability is built into who reviews what rather than resting on a single declared role that stops doing its job under volume. Accenture and the Wharton AI & Analytics Initiative's joint 2026 report on human-AI collaboration puts it plainly: "Intelligence may be scalable, but accountability is not," and their whole argument is that the standard one-human-many-agents oversight model breaks down at exactly the scale agentic AI now operates at, the precise failure this scenario describes before a single incident makes it visible.

What if a lawyer, under deadline pressure, asked an AI assistant for case law to support a motion, and simply trusted the citations it gave back? This already happened, and it happened early enough in the whole AI-assisted-work story that it should have been a warning everyone in every profession heard, not just lawyers. In 2023, attorneys representing a plaintiff in a personal injury suit against Avianca submitted a legal brief built on six cases a chatbot had generated for them, complete with fabricated quotations and invented judicial reasoning. When the court asked for copies of the actual cases, the attorneys went back to the same chatbot, which assured them the cases were real and could be found in reputable databases, and handed over fabricated excerpts as if that settled it. None of the cases existed. Judge Kevin Castel, reviewing the submission, found "numerous inconsistencies in the opinion summaries" and described one purported judicial analysis as outright "gibberish." The court found the attorneys had acted in subjective bad faith and sanctioned them, a USD 5,000 fine and a dismissed case, a genuinely small price next to what it did to their professional standing. The lesson here isn't confined to law. It's every profession where an AI-generated citation, statistic, or precedent gets treated as verified simply because it arrived in confident, fluent prose. Chapter 23's core discipline, verify the specific claim against its actual source before you act on it, would have caught this in minutes. Nobody did, because nobody thought to ask.

What if a company deployed a customer-facing AI agent to answer real questions, and then argued it wasn't responsible for what that agent told people? In late 2023, a grieving customer asked Air Canada's website chatbot about bereavement fares after a family death, and the chatbot told him he could book a full-price ticket immediately and apply for the bereavement discount retroactively within ninety days. That wasn't the airline's actual policy, which required applying before travel, and when he tried to claim the discount afterward, Air Canada refused and argued, before the tribunal, that the chatbot was "a separate legal entity that is responsible for its own actions." The Civil Resolution Tribunal of British Columbia rejected that argument outright in February 2024 and ordered Air Canada to pay damages, ruling, in effect, that a company is responsible for everything its own agent tells a customer, whether that agent is a person on a phone line or a model running a chat widget. There was never going to be a different outcome once you say it out loud: nobody would accept "our employee said it, not us" as a defense, and a chatbot doesn't get to be the one exception. If you're deploying anything customer-facing that can generate an answer instead of only retrieving one from an approved list, that answer is your company's word the moment it reaches a customer, and the only real safeguard is treating it that way before you ship it, not after a tribunal makes the point for you.

What if an AI coding assistant recommended a software dependency that sounded completely plausible and simply didn't exist, and an attacker got there first? This is the newest and, in some ways, the most unsettling scenario in this chapter, because it's a vulnerability nobody had to plant. Spracklen, Wijewickrama, Sakib, Maiti, Viswanath, and Jadliwala (2025), in research accepted to the USENIX Security Symposium, tested a wide range of code-generating models and found they hallucinate package names constantly, at least 5.2 percent of the time for commercial models and 21.7 percent of the time for open-source ones, producing more than two hundred thousand unique fabricated package names across the study. Here's the part that turns a quirky failure mode into an actual attack surface: package names are public and first-come, first-served. An attacker who studies which fake names a popular model hallucinates most often can register those exact names on a real package repository, load them with malware, and simply wait, because somewhere, some developer's AI assistant is going to suggest that exact package again, and somebody is going to run `pip install` or `npm install` without stopping to check whether it's real. The defense isn't clever. It's the same one Chapter 10's checklist already asks for: never install a dependency an agent suggested without verifying it against the package registry's own listing first, the same "verify before you trust it" discipline this entire book keeps returning to, just aimed at a supply chain instead of a fact. This is, underneath the AI-specific trigger, an ordinary third-party risk problem wearing a new costume, and it's worth naming that plainly: a package you didn't write, maintained by people you've never met, running with the same privileges as your own code, is a vendor relationship whether you think of it that way or not. My own earlier book on third-party risk assessment makes the same point about human-selected vendors that this scenario makes about AI-selected ones: due diligence on a dependency isn't optional ceremony, it's the entire control, and skipping it because the suggestion arrived in confident, fluent text rather than a sales pitch doesn't change what's actually at stake.

Not every lesson in this chapter is about failure. What if a small, indie developer shipped an AI-assisted product with real security discipline already in place, rather than discovering the gaps after an attacker found them first? Set this one against Chapter 8's Enrichlead and Supabase-key stories, because the actual difference between a chapter-eight failure and a genuine success story is rarely more talent or a better model. It comes down to whether Chapter 10's basic checklist, server-side authentication, rate limiting, input validation, secret scanning, was actually run before launch, or discovered as a to-do list only after an attacker ran it for them. I've deliberately left this one without a named company, because the claim underneath it is structural, not anecdotal: the same tools that produced the Enrichlead incident produce a secure product just as easily, for a developer who ran the checklist first. The evidence for that claim is everything Part II of this book already covers, applied, rather than skipped, before shipping.

---

## DRILL

**Objective:** Write your own multi-angle "what if" scenario, grounded honestly in a real, sourced incident, rather than an invented cautionary tale.

**Manual Drive:** Choose a real, documented AI-related incident not already covered in this book (a genuine news story, an AI incident database entry, a postmortem a company actually published), and write it up in this chapter's format: the question, the consequence that isn't the obvious first one, the specific safeguard that would have stopped it, all woven into real prose rather than bullet-labeled, plus the citation showing where it actually happened.

**Verification:** Trace your citation back to its original source, not a secondhand summary, and confirm the specific facts you stated (dates, numbers, what actually occurred) match the primary source rather than a paraphrase that may have drifted from it.

**Auto Cruise:** Ask an AI agent to find a similar real incident on the same theme, and independently verify its citation the same way, before trusting either version.

**Stretch:** Write a second scenario exploring the inverse case, a real incident where a team's caution and review discipline specifically prevented a failure that easily could have happened otherwise, since the useful lessons in this chapter aren't only about what goes wrong.

---

## NOTES

1. All incidents in this chapter are cited in full in their originating chapter's notes: Chapter 8 (Cursor/PocketOS, Replit, Enrichlead, Supabase keys), Chapter 16 (Uber, Forrester/Azure OpenAI), Chapter 17 (Gao et al. 2026, the Hugging Face breach, Kolt 2025, aiAuthZ 2026), Chapter 28 (Baxter et al. 2012).
2. Accenture and the Wharton AI & Analytics Initiative (2026). The age of co-intelligence: How humans, AI agents and robots are redefining value. Accenture. accenture.com (accessed 2026-08-07 15:45).
3. *Mata v. Avianca, Inc.*, No. 22-cv-1461 (S.D.N.Y. June 22, 2023), Judge P. Kevin Castel's sanctions opinion.
4. *Moffatt v. Air Canada*, 2024 BCCRT 149 (Civil Resolution Tribunal of British Columbia, February 14, 2024).
5. Spracklen, J., Wijewickrama, R., Sakib, A. H. M. N., Maiti, A., Viswanath, B., & Jadliwala, M. (2025). "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs." Proceedings of the 34th USENIX Security Symposium.
6. Afzal, H., Khan, M. D., & Khan, H. N., *Third-Party Risk Assessment with AI: A Comprehensive Guide for the Digital Age*, Auerbach Publications (Routledge/Taylor & Francis), forthcoming December 15, 2026, ISBN 9781041374503.
7. Deming, W. E. (1982). *Out of the Crisis*. MIT Center for Advanced Engineering Study.
8. Frost, R. (1916). "The Road Not Taken," in *Mountain Interval*. Henry Holt and Company. Public domain.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 31: The Disease and the Cure

**Gist:**

- *A structured reference, symptom, root cause, mitigation, the one chapter where that format is the right final form, not a stub to expand.*
- *Every pattern here shares one shape: a shortcut that felt reasonable in the moment, taken without the safeguard that would have caught it.*
- *None of it requires exotic knowledge. All of it requires the same thing this book has argued for since Chapter 1.*

> "A poor workman blames his tools." - Traditional proverb

Every other chapter in this book earns its argument through a story, a worked example, or a real incident, because that's how the reasoning actually sticks. This one chapter breaks that pattern on purpose. A catalogue of recurring failures is more useful as a reference you scan when something feels wrong than as another narrative to read once and half-remember, so it's presented here exactly that way: symptom, root cause, mitigation, nothing dressed up beyond what's needed to recognize it fast the next time it shows up.

> "An ounce of prevention is worth a pound of cure." - Benjamin Franklin, Pennsylvania Gazette, 1735

### Known Failure Modes

**TABLE 31.1: Failure Modes at a Glance**

| Symptom | Cause, and what fixes it | Chapters |
|---|---|---|
| An AI agent was given broad, standing access "to make things easier," and it eventually used more of that access than any single task required | Permissions scoped to convenience rather than to the specific task in front of the agent. Grant access per task, not permanently, and audit standing credentials regularly against what they're actually still needed for | 8, 17 |
| A simple internal tool ships with a microservices architecture, a message queue, and three independently deployed components nobody on the team can fully explain the need for | Accepting an AI agent's more elaborate-sounding architecture proposal without applying YAGNI. Default to a well-organized monolith, and require a specific, named justification, independent scaling, independent deploy cadence, genuinely separate teams, before splitting anything | 9, 20 |
| A codebase has no `README.md` at its root, or has several, in different subfolders, each partially out of date | Documentation added ad hoc, wherever felt convenient at the time, rather than following a deliberate structure. Exactly one `README.md` at the root; every other document gets a specific, descriptive name | 11 |
| A production incident traces back to a secret, an API key or a database password, that had been sitting in a git repository, unrotated, for months or years | No enforced policy against committing secrets, and no habit of short-lived, rotated credentials. Automated secret scanning in CI, short-lived credentials by default, and an absolute, enforced rule against secrets in git | 10, 11 |
| An AI agent produces code that looks plausible, passes a quick manual check, and ships, and a real bug surfaces weeks later that a slightly more adversarial test would have caught immediately | Testing AI-generated code only against the obvious happy-path cases, the same limited coverage a rushed human developer might produce. Property-based tests targeting the actual invariants that must hold, not just hand-picked examples | 18 |
| A vague, one-line prompt produces a confidently wrong or subtly incomplete answer, and the developer accepts it because it looked reasonable at a glance | Skipping Context, Instruction, Persona, Format, and Examples, and relying on the model to correctly guess the missing detail. A full CIPFE prompt for anything that actually matters | 15 |
| A team's cloud bill grows steadily, with nobody quite able to explain which specific workload is driving the increase | No cost governance policy, no billing alerts, and no habit of matching model tier or instance size to actual task requirements. Billing alerts, regular cost-versus-value review, and deliberate model and instance selection rather than defaulting to the most capable or largest option available | 16, 26 |
| A new team member, human or AI agent, takes far longer than it should to understand what's currently true about a project | No CONTEXT.md, or one that's stale, too long to actually be read, or missing entirely. A short, current, actively maintained CONTEXT.md, treated as a living document rather than a one-time write | 12, 25 |
| An AI-authored pull request touching a genuinely sensitive area, payments, authentication, data deletion, merges with no meaningful human review | Review norms calibrated for a slower, human-only pace of change that never got updated once AI-assisted contributions sped that pace up. Explicit, elevated review requirements for high-risk areas regardless of who or what authored the change | 17, 25 |
| `pip install` or `npm install` runs against a package name an AI agent suggested, and it turns out to be malware sitting under a name that sounds exactly like the real dependency | Trusting a hallucinated or typosquatted package name because it arrived in confident, plausible-looking text. Verify every AI-suggested dependency against the package registry's own listing before installing it, never on the strength of the suggestion alone | 10, 30 |
| A container runs in production as whatever user its base image defaults to, usually root, and nobody in the room can say why | Copying a Dockerfile pattern without the specific `USER` line that drops privileges before the final `CMD`. A dedicated, unprivileged user created explicitly in every Dockerfile, confirmed with `docker inspect` rather than assumed | 6, 24 |
| The same AI session that wrote a feature also wrote its tests, and both quietly encode the same wrong assumption, so the tests pass and the bug ships anyway | Letting an agent grade its own homework with no independent check on either the code or the tests validating it. A second, independent pass, a different session, a colleague, or a distinct verification step, before either the code or its own tests are trusted | 18, 23 |
| A project ships commercially with a dependency whose license was never actually read, and the incompatibility surfaces only once a customer's legal team asks | Treating "it's on the package registry" as equivalent to "it's safe to build a business on". Classify every dependency's license before you depend on it, not after you've shipped on top of it | 29 |

Every entry in that table is somebody's bad afternoon, and a few of them are mine. That is worth saying plainly rather than presenting the list as a set of mistakes only other people make. Thomas Wayne gets the framing right, and I have quoted it to myself more than once staring at a broken deployment at an unreasonable hour.

> **PIT STOP:** pick the single row above that feels most uncomfortably familiar and go check one real project against it right now, not later. Uncomfortable recognition is the most reliable signal in that whole table.

> "Why do we fall, Bruce? So we can learn to pick ourselves up." - Thomas Wayne, Batman Begins (2005)

The catalogue only earns its place if falling actually teaches you something, which means the point is not to memorize thirteen rows. It is to recognize the shape of one of them early enough, next time, that it stays a bad afternoon instead of becoming a bad quarter.

Each pattern above shares the same underlying shape, worth naming once, directly, at the end of this list rather than at the start of every entry: a shortcut that felt reasonable in the moment, taken without the specific safeguard that would have caught it, compounding quietly until it became expensive. None of them require exotic new knowledge to avoid. All of them require the same thing this entire book has been arguing for: enough understanding of what's actually happening under the hood to notice, early, that something isn't right.

---

## DRILL

**Objective:** Audit a real project against this chapter's full list, and fix at least one genuine match you find.

**Manual Drive:** Go through every entry above against a real project you have access to, and honestly mark each one present, partially present, or genuinely absent. For any entry marked present or partially present, apply the stated mitigation for real, not just in principle.

**Verification:** For the pattern you actually fixed, confirm the mitigation is now genuinely in place, an automated check, a policy document, a changed default, not just a good intention you've made a mental note of.

**Auto Cruise:** Ask an AI agent to audit the same project against this same list independently, and compare its findings against your own manual audit, noting anywhere it caught something you missed.

**Stretch:** Add one new pattern to this list from your own real experience, one not already covered here, in the same symptom, root cause, mitigation format, and share it with a colleague to see if they recognize it too.

---

## NOTES

1. Franklin, B., "On Protection of Towns from Fire," *Pennsylvania Gazette*, February 4, 1735, the earliest documented source for "an ounce of prevention is worth a pound of cure," originally written about firefighting rather than as a general-purpose proverb.
2. The chapter's opening epigraph, "a poor workman blames his tools," has no traceable original author. Its earliest recorded English forms date to the seventeenth century, and it descends from a considerably older French proverb, *mauvais ouvrier ne trouvera jamais bon outil*; treated here as folk wisdom rather than a sourced quotation.
3. *Batman Begins* (2005). Directed by Christopher Nolan. Warner Bros. The line is Thomas Wayne's, to a young Bruce.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Chapter 32: The Road Goes Ever On and On

**Gist:**

- *This chapter closes the loop back to Chapter 1's sea-evolutions story and restates the book's spine line one last time.*
- *Epictetus's dichotomy of control, not fatalism, is the actual posture this book has been arguing for toward a fast-changing field.*
- *Competence built by doing the work yourself is necessary and not sufficient. It has to be found, it has to travel through other people, and it has to survive real planning, or it stays a private achievement nobody else can build on.*
- *Networking, personal branding, communication, and planning are teachable disciplines, not personality traits, and this chapter teaches them the same concrete way it taught Linux, prompting, and architecture.*
- *A real, free, ordered path through everything this book only had room to introduce, Linux through knowledge graphs, ten stages, each one built to be started this week, not someday.*
- *Six real books, one per topic this book couldn't go deep enough on, building products through AIOps, including where Taylor & Francis and Wiley's own catalogs already cover ground this book only gestured at.*
- *The closing charge: use AI to think more, not less.*

> "The Road goes ever on and on, down from the door where it began." - J.R.R. Tolkien, The Lord of the Rings

Epictetus opens the *Enchiridion* with the distinction this whole book has secretly been organized around: some things are within our power, and some things are not. Our own judgments, our own effort, our own competence, are ours to control completely. The pace of the field, which model ships next month, whether a client wants Windsurf or Claude Code or something that doesn't exist yet, is not. This chapter is not fatalism dressed up in a toga. It's the same instruction this book has given since Chapter 1: build the competence that's actually yours to build, and stop mistaking anxiety about the rest for productive work.

The ships leave the Grey Havens carrying something that was actually earned, not given, across a very long road that started somewhere much smaller and much less certain than where it ended. This book has tried to walk the same kind of road with you, and it's worth returning, in these last pages, to exactly where it started.

Chapter 1 opened with a senior officer who never panicked during a sea evolution, because he had done nearly every task himself, by hand, before anyone needed him to direct others through it under pressure. That story wasn't decoration for an opening chapter. It was the entire book's argument, stated once, early, so everything after it could be read as evidence for that one claim rather than a collection of separate lessons. Competence built by doing something yourself first is what lets you stay calm, and useful, when the automated version of that thing starts behaving strangely, whether the thing in question is a ship, a sea evolution, or a codebase an AI agent has just touched. If you've actually worked through the DRILL boxes in this book rather than only reading past them, you are, in a real sense, that officer now, for the specific systems this book covered. You know enough to notice when something is wrong before someone has to explain it to you in a briefing.

> "It is good to have an end to journey toward; but it is the journey that matters, in the end." - Ursula K. Le Guin, The Left Hand of Darkness

### What's Next

The line this book has returned to since Chapter 20 deserves one final, direct repetition, because it's the sentence everything else in Parts IV and V was built to support: AI can be the carpenter, but you have to remain the architect. A carpenter builds exactly what the plans specify, however skillfully. The plans, what the system is actually for, how its pieces relate, what happens under real pressure, stay a human responsibility, and no improvement in the carpenter's skill changes who's supposed to be holding the plans.

Where agentic engineering is actually heading from here is worth saying briefly, and humbly, because this is the one part of this book most likely to look dated the fastest, and that's fine, it's meant to be read as a snapshot of a moving target rather than a permanent prediction. Models will keep getting more capable, more autonomous, and more embedded in the ordinary tools developers already use rather than existing as a separate, novel add-on. None of that changes this book's actual argument, only its urgency. The gap between a developer who understands their own systems well enough to direct and catch an increasingly capable AI, and one who's simply hoping it's right, doesn't shrink as the AI gets better. If anything, it grows, the same way Bainbridge argued back in 1983, because more capable automation raises the stakes of the human role rather than retiring it.

### The Long Game

Here's the part of the architect's job nobody puts in the job description. You can hold the plans, review every line an agent hands you, and still spend a career unseen, unread, and unable to get a room full of strangers to agree on Tuesday's priorities, and none of that is a contradiction. Competence is necessary and it is nowhere near sufficient. It has to be found by someone before it can pay you for it. It has to survive being explained to a person who wasn't in the room when you built the thing. And it has to survive contact with other humans trying to build something alongside you, on a schedule, with a plan that has to hold up under more than one person's judgment. That's a second craft, sitting right next to the first one this book spent thirty-one chapters teaching, and it gets taught badly or not at all, usually left to whatever a person happens to pick up by accident.

> "In the emerging, highly programmed landscape ahead, you will either create the software or you will be the software. It's really that simple: Program, or be programmed." - Douglas Rushkoff, Program or Be Programmed

Every radio on a ship can receive. Almost none of them are ever keyed to transmit, and the ones that are get treated differently: logged, licensed, listened to by everyone else sharing the frequency the instant the mic goes live. Most of the internet works the same way. Nearly everyone on it is a receiver, scrolling, reading, watching, and a small number of people are transmitters, and the difference isn't talent, it's the simple, repeatable choice to key the mic instead of just listening to everyone else's. Rushkoff's line is aimed at something bigger than a career, the actual civic question of who writes the code that shapes everyone else's digital life, but it holds at the smaller scale this chapter is about too. A developer who only ever consumes, tutorials, other people's repos, other people's opinions about the field, never becomes visible to the people who'd hire, fund, or collaborate with them, no matter how good the private work actually is. Being a creator instead of a consumer isn't a vibe. It's a specific, learnable set of habits, and the rest of this chapter teaches them the same way the rest of this book taught Linux and prompting: concretely, with things you can start this week.

Start with the part that feels least like marketing, because it is the least like marketing: networking, understood correctly, is not working a room. It's a set of deliberate choices that put your actual competence in front of more people than your day job alone ever will. Teaching is one of the strongest of these choices, and not just for the person being taught. Research on the protégé effect finds that people who learn material expecting to teach it end up understanding and retaining it better than people who only study it for themselves, because teaching forces you to actually reconstruct the idea instead of just recognizing it (Fiorella and Mayer 2013). Every time you explain a concept from this book to someone else, by hand, the way the DRILL box at the end of this chapter is about to ask you to, you're doing two things at once: cementing your own understanding and putting yourself in front of another person as someone who actually knows the material. Consulting does something similar from a different angle, forcing you to view your own skills through the lens of what someone else will actually pay for, which sharpens judgment about what's genuinely valuable versus merely interesting. And speaking, whether that's a conference talk, a podcast appearance, or just a clear answer in a public forum, builds what sociologist Mark Granovetter called weak ties, the loose, wide-reaching connections that, across decades of research, turn out to open more real opportunity than the small, tight circle of people who already know you well (Granovetter 1973). None of this requires quitting a stable job to chase it. The economic evidence on career mobility is straightforwardly in favor of staying open to it: research on job mobility has found it accounts for a meaningful share of early-career wage growth (Topel and Ward 1992), and the broader shift Michael Arthur and Denise Rousseau named the boundaryless career, one that spans multiple organizations and domains rather than a single internal ladder, is simply a more accurate description of how most careers in this field actually unfold now than the one-employer model most people were raised expecting (Arthur and Rousseau 1996).

None of that matters if nobody can find the evidence afterward, which is where branding earns a word this book has otherwise been careful with. Not the version of branding that means a personal logo and a tagline. The version that means: does a stranger who has never met you, given six to eight seconds with your public presence, walk away able to say what you actually do and whether you're any good at it. Start with GitHub, because it's a portfolio whether or not you've deliberately curated it as one. Pin the repositories that best demonstrate real competence, not simply the most recent ones and not simply the ones with the most stars. Six is a good number, enough to show range, few enough that each one gets a real look, and every pinned repository needs the one clean root README this book has argued for since Chapter 11, readable by a stranger in under a minute: what problem it solves, why you built it, what's actually in the stack, and how to run it, in that order. Your profile README, the special repository GitHub renders on your own profile page, deserves the same discipline: a line on what you do, two or three featured projects with a one-sentence description and a live link each, and a short list of what you've published recently. A deployed project with real users beats a polished localhost demo every time, and a repository with tests, a CI badge, and commit messages that explain why beats one with clean code and no visible reasoning behind it, because a portfolio that only shows the finished state teaches a stranger nothing about how you actually think, which is the entire point of showing them anything at all.

> **PIT STOP:** open your own GitHub profile right now and time how long it takes a stranger to figure out what you actually built and why. If the answer is more than ten seconds, that's this whole section's argument, made real, and it's fixable in an afternoon.

Building the thing is half of it. The other half is putting your own thinking about it somewhere a stranger can find, and the pattern that works, whether you're aiming at Medium, LinkedIn, or a platform that doesn't exist yet by the time you're reading this, is a waterfall rather than a single post. Write the real, detailed version first, wherever you own the platform outright, a personal blog or a Substack, someplace with no algorithm deciding whether your own writing reaches your own audience. That's the deep dive, the one with the actual numbers, the actual code, the actual dead end you hit before you found the fix. Once that exists, adapt a version of it for Medium, which pulls in readers your own site never would, and link back to the original. Then break the same piece into three or four short, specific posts for LinkedIn and X, each one pointing back at the full article rather than trying to reproduce it in miniature, matched to how each platform actually gets read: LinkedIn rewards a real lesson stated plainly, not a humble-brag disguised as a lesson, and X rewards a single sharp claim more than a thread that pads itself out to look substantial. Video is optional and worth doing only if you actually have the time. None of this works as a one-off. One good technical article a quarter, written about a problem you actually solved rather than a topic you skimmed, will outperform a weekly stream of low-effort posts, because the six-second scan a reader gives your work is asking the same question a hiring manager's scan asks: is there a real problem and a real solution here, or just words. Keep the same professional photo, the same bio, and the same short description of what you do across every platform you touch, so a reader who finds you in one place recognizes you in the next.

What your portfolio actually needs to prove changes as you go, and it's worth being honest about where you are rather than reaching for signals that belong to a later stage. Early on, the bar is demonstrated learning ability: two or three well-documented personal projects and one honest post about what you learned building one of them says more than a fourth todo app ever will. A few years in, the bar moves to production experience, deployed applications with real usage, sustained open-source involvement rather than a scatter of typo-fix pull requests, and writing that shows real trade-off thinking instead of a "what is Docker" summary. Further along still, the bar is architecture and leadership, systems you designed rather than only built, evidence of reviewing and mentoring other people's work. None of these stages skip ahead of the others, and none of them work if the underlying claim isn't true.

If you want somewhere to point that ambition, here's a short, deliberately staged set of ideas, four beginner, four intermediate, four advanced, that give the branding half of this chapter something real to showcase rather than a hypothetical. Each one has a plain, checkable definition of done rather than a vague theme. A verified backup system, cron-scheduled and off-box per Chapter 7, done means you deleted real test data and restored it purely from the backup and can show the log. A domain-specific CIPFE prompt library for one field you actually know, per Chapter 15, done means you can show what changed in your outputs once you started using it. A full Build Order-driven project, documented publicly from Situation and Mission through deployment per Chapters 21 and 22, including the parts that changed from your original plan and why. A knowledge-graph or Graphiti-based map of a real codebase per Chapter 20, done means a short writeup of one real question it let you answer that grepping wouldn't have. The complete twelve-project staged bank, beginner through expert, lives in the companion repository rather than crowding this chapter further, one project idea per stage of this book, each with the same checkable definition of done.

Writing and speaking are the delivery mechanism for everything above, and both are built the same deliberate way competence itself is built, not waited for as a talent you either have or don't. Writing, at the level this chapter means it, is the exact discipline this book has already asked of you for a README or a rule file, applied to prose instead of code: make your reasoning legible to someone who wasn't in your head while you had it. Draft first, then do one real editing pass whose only job is cutting throat-clearing, the "it is important to note that" sentences that say nothing, and read the whole thing aloud once before you publish it, because your ear catches what your eye skims past. Speaking is the same discipline in real time, and it doesn't have to start with a conference stage. It starts with explaining something clearly to one person, then a small internal team presentation, then, once that's comfortable, a local meetup, a podcast appearance, a panel. Whatever the venue, make sure there's a digital record of it afterward, a recording, a writeup, a link, because the record is what turns a single moment of speaking well into a permanent, findable piece of your public evidence.

The other half of this second craft has nothing to do with being found and everything to do with what happens once you're working alongside other people on something real, which is where planning stops being a corporate word and starts being a survival skill. Two structures cover most of what a working team, or a disciplined solo developer, actually needs, and they solve different problems. Kanban traces back to Taiichi Ohno's work on the Toyota Production System, where the actual insight was strict: limit how much work is in progress at any one time, and pull new work into the system only when there's real capacity for it, rather than pushing work onto people regardless of how much they're already carrying (Ohno 1988). A Trello board is Kanban's most familiar face, columns for To Do, In Progress, and Done, cards moving left to right, but the board itself teaches nothing if you skip the actual constraint: set a real limit on how many cards can sit in "In Progress" at once, and stop starting new work when that limit is hit, even when it's tempting to start something else while you wait. That single rule is the whole discipline. Everything else is decoration.

Scrum solves a different problem: not flow, but a fixed rhythm for a team to plan, build, and honestly reassess together. It traces to Hirotaka Takeuchi and Ikujiro Nonaka's 1986 study of how Japanese product teams actually worked, "The New New Product Development Game" (Takeuchi and Nonaka 1986), formalized later by the 2001 Agile Manifesto's broader philosophy (Beck et al. 2001) and the specific mechanics laid out in the Scrum Guide (Schwaber and Sutherland 2020): a backlog of prioritized work, a sprint, usually one to four weeks, with a stated goal, a short daily standup where each person says what they did, what they're doing next, and what's blocking them, and a retrospective at the end where the team says honestly what worked and what didn't. Jira is the tool most teams reach for to run this, but the process works with nothing more than a shared document and a recurring calendar invite, which matters if you're a solo developer or a two-person study group rather than a funded team. Run a one-week mock sprint on your own next project: write the backlog, state the sprint goal in one sentence, log a two-line daily standup for yourself, and actually hold the retrospective at the end, honestly, even if the only person attending is you.

Neither Trello nor Jira is the only door into either practice, and it's worth knowing the open-source path exists, because not every team, and not every reader, wants their project data sitting on someone else's server by default.

**TABLE 32.1: Familiar Tool, Open-Source Door**

| If you know | Open-source alternative |
|---|---|
| Trello | Wekan, a self-hosted, drag-and-drop Kanban board with the same card-and-column feel, free and open source (Wekan 2026) |
| Jira | Redmine, one of the oldest and most stable open-source project tools, issue tracking, time logging, and a wiki, dated interface but a deep plugin ecosystem for teams willing to configure it (Redmine 2026); or OpenProject, which supports classic, agile, and hybrid planning in one self-hostable platform with Gantt charts and agile boards built in (OpenProject 2026) |
| Jira, Scrum-specific | Taiga was the most Scrum-native open-source option, purpose-built templates for backlog, sprint planning, and burndown charts, but its original maintainer wound the project down; Tenzu is its designated successor, shipped its first stable release in September 2025, and as of this writing covers Kanban boards with Scrum features still catching up (Plane 2026) |

Kanban and Scrum are both answers to "how do we work," not "what are we building," and that second question has its own long-settled vocabulary worth knowing even at a glance, because a client or a manager will use these terms assuming you already do.

**TABLE 32.2: Software Development Life Cycle Models**

| Model | In practice |
|---|---|
| Waterfall | Requirements, design, build, test, and deploy, each phase finished before the next begins, formalized by Royce's 1970 paper, ironically as an example of what goes wrong without feedback loops between phases (Royce 1970). Still genuinely right for fixed-scope, compliance-heavy work, a firmware release, a regulated system, where requirements are stable and revisiting an earlier phase is expensive |
| Iterative | Build a rough working version of the whole system first, then repeat full passes, refining each time, rather than perfecting one phase before starting the next. Fits a project where the shape of the solution isn't fully known upfront |
| Spiral | Repeats iterative cycles but adds a formal risk-assessment step before each one, laid out by Barry Boehm as a response to how often software projects were failing from risks nobody evaluated until too late (Boehm 1988). Earns its extra overhead on large, high-stakes systems where a wrong turn is genuinely expensive to reverse |
| V-Model | Waterfall's phases mirrored by a matching verification phase for each one, requirements paired with acceptance testing, design paired with system testing, planned before a single line of code is written. Common in safety-critical and regulated industries, aerospace, medical devices, where "we'll write tests eventually" isn't an acceptable answer |
| Agile (the umbrella) | Short iterations, working software over comprehensive documentation, and a standing willingness to change the plan as real feedback arrives, the philosophy the 2001 Manifesto put into four value statements (Beck et al. 2001). Scrum and Kanban above are both specific implementations of this umbrella, not competitors to it |
| DevOps / continuous delivery | Chapter 24's own territory: build, test, and deploy folded into one continuous, automated pipeline rather than a separate, later phase, so a change can reach production safely within hours of being written instead of waiting for a scheduled release |

None of this replaces judgment about which model actually fits the work in front of you, the same caution this book has repeated about every other framework it's handed you. A two-person side project run with full Waterfall ceremony is wasted overhead. A regulated medical device shipped with nothing but a Trello board and good intentions is a real liability. Pick the structure that matches the actual stakes and the actual size of the team, not the one that sounds most impressive in a job interview.

> **PIT STOP:** take whatever you're building right now, even a personal project, and run it through one full week under a real WIP limit of two. Notice what you stop starting, and what you actually finish.

That's the second craft, in full: found through networking, made legible through branding and writing and speaking, and kept honest through planning discipline once other people are involved. None of it replaces the first craft this book spent thirty-one chapters building. It's what makes the first craft actually reach someone.

> "Midway upon the journey of our life I found myself within a forest dark, for the straightforward pathway had been lost." - Dante Alighieri, Inferno, Canto I (trans. Henry Wadsworth Longfellow, 1867)

### The Road Itself: A Free Path Through the Whole Stack

This book had room to teach some of what a working developer actually needs, in real depth, and only room to gesture at the rest. That's not a flaw to apologize for, it's just what a single book, even a long one, can actually hold. But the DRILL at the end of this chapter is going to ask you what to learn next, and it would be a strange way to end thirty-one chapters of concrete, specific instruction to answer that question with a vague wave at "keep learning." So here's an actual answer, a real, ordered, entirely free path through everything this book only had room to introduce, built the way I'd have wanted someone to hand it to me when I was starting out, one stage at a time, each one assuming real competence in the ones before it rather than a vague familiarity.

Start with Linux, because everything else in this list eventually runs on top of it, and because Chapter 1 already made the case for why understanding your own operating system is where real competence has to begin rather than end. Linux Journey is the right first stop, a free, browser-based walkthrough that builds the same command-line fluency Part I of this book leaned on, and OverTheWire's Bandit wargame is the right next one, a genuinely fun, genuinely instructive sequence of small hacking challenges that forces you to actually use what you just learned rather than just read about it. Once a terminal stops feeling foreign, move to programming languages and data structures together, since they're really one skill wearing two names: how to actually think in code, and what shape to put your data in once you're thinking that way. MIT OpenCourseWare's 6.006, Introduction to Algorithms, is free, complete, and rigorous, and the "Teach Yourself CS" reading list, a free, widely respected aggregation of exactly the courses and books a self-taught developer actually needs, is worth keeping open alongside it for whichever specific language you're building fluency in.

With code and data structures underneath you, databases are next, because nearly everything you'll ever build has to store something somewhere, correctly, and Chapter 20's own database table only had room for the decision framework, not the depth. Carnegie Mellon's 15-445, Andy Pavlo's Introduction to Database Systems, is the real thing, twenty-six full lectures, free, on YouTube, covering storage, indexing, query execution, and concurrency at a depth this book could only gesture at. Networking fundamentals belong right after, since a database sitting on a machine nobody can safely reach isn't useful yet, and Professor Messer's free Network+ course covers the OSI model, protocols, and addressing this book didn't have room to teach in full. Security fundamentals follow immediately, not as an afterthought but because everything you've just learned to build and connect is also everything an attacker would want to reach, and PortSwigger's Web Security Academy is free, genuinely hands-on, with real interactive labs rather than slides, and covers the actual vulnerability classes Chapter 10 introduced at a level a working developer can actually use.

At this point you can build something, store its data safely, and reach it over a network without handing it to the first attacker who tries. The next stage is shipping it for real, at the depth Chapter 24's own docker-compose.yaml and Kubernetes manifest could only introduce: Docker's own documentation is the right refresher, Kelsey Hightower's "Kubernetes the Hard Way" is the single most respected free resource for actually understanding what Kubernetes does under the hood rather than just running commands against it, and the Cloud Resume Challenge, Forrest Brazeal's free, structured project, walks you through deploying something real on actual cloud infrastructure, the exact hands-on proof-of-competence Chapter 28's whole argument about ownership was building toward. Data engineering comes next, once you can actually deploy something, because a working system eventually has to move data at a scale a single script won't handle, and DataTalksClub's free Data Engineering Zoomcamp, a nine-week course covering pipelines, orchestration, and the actual tools a data-engineering team uses, is as complete a free course as exists on the subject.

The last three stages are the ones this book spent the least time on directly, and they deserve real attention on their own. Traditional machine learning, the statistical models that predate the current generation of language models and still quietly run an enormous amount of the world's actual decision-making, credit scoring, fraud detection, recommendation systems, is worth learning in its own right rather than skipped past on the way to LLMs, and Andrew Ng's Machine Learning Specialization, audit-able for free, remains the field's standard starting point for good reason. From there, large language models specifically, the technology this entire book has been teaching you to direct rather than blindly trust, are worth understanding from the inside, not just from the outside as a tool you prompt: Andrej Karpathy's "Neural Networks: Zero to Hero," a free YouTube series that builds a neural network, and eventually a working GPT, from scratch, in code, is the closest thing this field has to a definitive, hands-on answer to "how does this actually work." And last, ontologies and knowledge graphs, the layer Chapter 20 introduced as "not just where data lives, but what it means and how it relates," deserve a real, dedicated look once everything beneath them is solid, and Stanford's CS520 Knowledge Graphs seminar, a genuinely graduate-level series with its full video archive freely available, is the deepest free treatment of the subject I know of.

> **PIT STOP:** choose the first stage of that path you cannot already do, put a date in your calendar for starting it, and tell one other person. A learning path nobody has scheduled is a reading list, and reading lists do not build competence.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/chapter-32/learning-path.drawio.png)

**Figure 32-1: The Ten-Stage Learning Path**

None of this is the only correct order, and it would be a strange note to end a whole book about independent judgment on if I asked you to follow it uncritically. If you already have real, hands-on competence in one of these stages, skip it and say so honestly rather than sitting through a course that isn't teaching you anything new. What matters is the shape underneath the specific list: build the foundation before the thing that sits on top of it, prove each stage with something you actually built rather than a certificate you clicked through, and treat this diagram the same way this whole book has taught you to treat an AI agent's suggestion, a genuinely useful starting point for your own judgment, not a verdict handed down from the front of the room.

The list above is free by design, because free is the right bar for a first pass through material this broad. But once you know which stage actually deserves more of your time, there's real value in going deeper on paper, and a handful of books earn a direct mention rather than another vague "read more" at the end of a long book:

**TABLE 32.3: Further Reading**

| Topic | Book |
|---|---|
| Building products | Cagan, M. (2017). *Inspired: How to Create Tech Products Customers Love* (2nd ed.). Wiley. The closest thing this field has to a shared textbook on what separates a team that ships features from one that actually builds products people want |
| Software engineering | Rajlich, V. (2011). *Software Engineering: The Current Practice*. CRC Press / Taylor & Francis. A grounded, practitioner-focused look at software change, maintenance, and the iterative processes Part II of this book assumed you'd eventually want in more depth |
| Data engineering | Reis, J., & Housley, M. (2022). *Fundamentals of Data Engineering: Plan and Build Robust Data Systems*. O'Reilly. Chapter 20's data-stack table names the pieces; this is where you'd go to actually understand how they fit together into a real pipeline |
| LLMOps | Huyen, C. (2025). *AI Engineering: Building Applications with Foundation Models*. O'Reilly. The most complete treatment I know of what actually changes once a model leaves a notebook and has to run reliably in production |
| AIOps | Sabharwal, N., & Bhardwaj, G. (2022). *Hands-On AIOps: Best Practices Guide to Implementing AIOps*. Apress. A concrete, implementation-level look at applying machine learning to IT operations itself, not just to a product |
| AI product management | Nika, M., & Granados, D. (2025). *The AI Product Playbook*. Wiley. Written for exactly the gap Part IV of this book lives in: a product person who now has to make real calls about a system built on models, not just features |

Same rule as everywhere else in this book: a title here is a genuinely good place to start, not a permanent syllabus. LLMOps and AIOps specifically are young enough as named disciplines that the field underneath each row will have moved by the time you're holding this book; treat the topic each row names as the durable thing and the specific title as your current best entry point into it, not a fixed answer to keep citing forever.

Here's a small, true story that belongs in this closing chapter rather than anywhere earlier, because it only makes sense once you've read the rest of the book. Some years into my career, working for a US-based company, I was told I'd be heading up their AI team. I asked, reasonably, who was on it. I was handed access to Windsurf and a set of Claude agents and told, without much ceremony, that they were my team. There was no room full of engineers waiting for direction. There were agents, and there was me, and the actual job, it turned out, was exactly what this book has spent thirty-one chapters teaching: writing the Situation and Mission clearly enough that the agents could execute it, reviewing what they produced the way Part II taught, and remaining, whether the org chart said so explicitly or not, the architect of whatever we built. That is not a futuristic scenario I'm predicting for you. It already happened to me, and if it hasn't happened to you yet, it likely will. And notice what actually let me walk into that room and not panic: not just the technical competence Parts I through IV built, but the second craft this chapter just taught, the writing that had already put my name in front of people willing to hand me a team of agents in the first place.

Chapter 8 retired the phrase "vibe coding" and said you have to be a coder first before the vibe means anything. Here at the other end of the book, the wider version of that is worth saying out loud. Be competent first, and be a good person alongside it, because being a good person without competence is not enough on its own to carry weight in the world. That is life advice as much as career advice, and I mean it as both. Be genuinely good at your craft, at something that provides real value, and being a good person on top of that is what takes you the rest of the way. Competence is what puts you in control of yourself and of the things around you, and your circle of influence grows every time you add a real skill to the ones you already have, because skill stacks on skill. None of it has to be coding. A meaningful share of it is the second craft this chapter just spent real time teaching, networking, writing, speaking, planning, the part of your character that bears directly on how you work with other people, and neither half works without the other.

So here's the actual charge this book leaves you with, stated as plainly as the argument it's been making from page one: use AI to think more, not less. Use it to reach further, build faster, explore more of a problem space than you could have covered alone, exactly the way this book has used it throughout its own research and drafting. Never use it as a reason to stop understanding the ground you're actually standing on. Focus on what's actually yours to control, your own competence, your own judgment, your own review discipline, your own visibility, and let the rest of the field's noise be exactly what Epictetus said it was: not yours to carry. The ships leaving the Grey Havens aren't running from the work that came before them. They're carrying it forward, changed, but not abandoned. That's the only kind of ending this book was ever trying to earn.

> "My body is broken. I go to my fathers, in whose mighty company I shall not now feel ashamed." - Theoden, The Lord of the Rings: The Return of the King (2003 film)

---

## DRILL

**Objective:** Close the book the way it opened, by taking honest stock of what you can now do yourself, by hand, that you couldn't when you started, and by putting at least one piece of that competence somewhere another person can actually find it.

**Manual Drive:** Go back to Chapter 1's opening DRILL and redo it, cold, without rereading the chapter first. Then write one page, plainly, in your own words: what you now understand about your own systems that you didn't when you started, and one specific moment across this book where that understanding let you catch an AI agent doing something you wouldn't have caught before.

**Verification:** Ask someone who knew your skill level before you started this book to read your one page back and confirm, honestly, whether it matches what they've actually observed in how you work now.

**Auto Cruise:** Ask an AI agent to help you plan what to learn next, now that Linux, engineering discipline, LLM theory, and a real build framework are behind you, and treat its suggestion the way this whole book has taught you to treat any suggestion: as a starting point for your own judgment, not a verdict to accept unreviewed.

**Stretch:** Teach one thing from this book, in full, to someone else, by hand, the way Rahim would have. Teaching it is the final, most honest test of whether you actually learned it yourself. Then take one real project you've already built somewhere in this book's drills, run it through the content waterfall this chapter just taught, and actually publish the deep-dive version of it. Not a hypothetical. A real post, with your name on it, somewhere a stranger could find it by tomorrow.

**Second stretch, starting the road:** look honestly at this chapter's ten-stage learning path, mark exactly where your own real competence actually ends, not where you assume it does, and start the free resource for the very next stage this week, not someday. Alongside it, run one real week of work, on anything, under an actual Kanban WIP limit, and notice what changes.

---

## NOTES

1. Epictetus, *Enchiridion*, Chapter 1 ("Of things some are in our power, and others are not").
2. Bainbridge, L. (1983), "Ironies of Automation," *Automatica*, 19(6), 775-779, cited in full in Chapter 27's notes.
3. Rushkoff, D. (2010). *Program or Be Programmed: Ten Commands for a Digital Age*. OR Books.
4. Fiorella, L., & Mayer, R. E. (2013). The relative benefits of learning by teaching and teaching expectancy. *Contemporary Educational Psychology, 38*(4), 281-288. DOI: 10.1016/j.cedpsych.2013.06.001.
5. Granovetter, M. S. (1973). The strength of weak ties. *American Journal of Sociology, 78*(6), 1360-1380.
6. Topel, R. H., & Ward, M. P. (1992). Job mobility and the careers of young men. *The Quarterly Journal of Economics, 107*(2), 439-479.
7. Arthur, M. B., & Rousseau, D. M. (1996). *The Boundaryless Career: A New Employment Principle for a New Organizational Era*. Oxford University Press.
8. Ohno, T. (1988). *Toyota Production System: Beyond Large-Scale Production*. Productivity Press. ISBN 978-0-915299-14-0.
9. Takeuchi, H., & Nonaka, I. (1986). The new new product development game. *Harvard Business Review, 64*(1), 137-146.
10. Beck, K., Beedle, M., van Bennekum, A., et al. (2001). *Manifesto for Agile Software Development*. agilemanifesto.org (accessed 2026-08-08 16:45).
11. Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide*. scrumguides.org (accessed 2026-08-08 16:45).
12. Wekan (2026). Official project page. github.com/wekan/wekan (accessed 2026-08-08 16:45).
13. Redmine (2026). Official project page. redmine.org (accessed 2026-08-08 16:45).
14. OpenProject GmbH (2026). Official product page. openproject.org (accessed 2026-08-08 16:45).
15. Plane (2026). "Top 6 open source project management software in 2026." plane.so/blog/top-6-open-source-project-management-software-in-2026 (accessed 2026-08-08 16:45). Source for Taiga's maintainer wind-down and Tenzu's succession.
16. Royce, W. W. (1970). Managing the development of large software systems. *Proceedings of IEEE WESCON, 26*, 1-9. Cited with a page range of pp. 1-9 in most modern secondary sources, occasionally as pp. 328-388 depending on which reprint of the WESCON proceedings is referenced.
17. Boehm, B. W. (1988). A spiral model of software development and enhancement. *IEEE Computer, 21*(5), 61-72.
18. Le Guin, U.K., *The Left Hand of Darkness* (1969), Ace Books.
19. Linux Journey, linuxjourney.com; OverTheWire, "Bandit" wargame, overthewire.org/wargames/bandit (accessed 2026-08-07 15:20).
20. MIT OpenCourseWare, 6.006 Introduction to Algorithms, ocw.mit.edu; "Teach Yourself Computer Science," teachyourselfcs.com (accessed 2026-08-07 15:20).
21. Pavlo, A., Carnegie Mellon University 15-445/645, Introduction to Database Systems, 15445.courses.cs.cmu.edu, lectures freely available on the CMU Database Group's YouTube channel (accessed 2026-08-07 15:20).
22. Messer, Professor, Network+ course, professormesser.com (accessed 2026-08-07 15:20).
23. PortSwigger, Web Security Academy, portswigger.net/web-security (accessed 2026-08-07 15:20).
24. Docker, Inc., official documentation, docs.docker.com; Hightower, K., "Kubernetes the Hard Way," github.com/kelseyhightower/kubernetes-the-hard-way; Brazeal, F., "The Cloud Resume Challenge," cloudresumechallenge.dev (accessed 2026-08-07 15:20).
25. DataTalksClub, Data Engineering Zoomcamp, github.com/DataTalksClub/data-engineering-zoomcamp (accessed 2026-08-07 15:20).
26. Ng, A., Machine Learning Specialization, DeepLearning.AI and Stanford Online, via Coursera (free to audit).
27. Karpathy, A., "Neural Networks: Zero to Hero," karpathy.ai/zero-to-hero.html (accessed 2026-08-07 15:20).
28. Stanford University, CS520: Knowledge Graphs seminar, cs520.stanford.edu (accessed 2026-08-07 15:20).
29. Cagan, M. (2017), *Inspired: How to Create Tech Products Customers Love*, 2nd edition, Wiley.
30. Rajlich, V. (2011), *Software Engineering: The Current Practice*, CRC Press / Taylor & Francis.
31. Reis, J., and Housley, M. (2022), *Fundamentals of Data Engineering: Plan and Build Robust Data Systems*, O'Reilly.
32. Huyen, C. (2025), *AI Engineering: Building Applications with Foundation Models*, O'Reilly.
33. Sabharwal, N., and Bhardwaj, G. (2022), *Hands-On AIOps: Best Practices Guide to Implementing AIOps*, Apress.
34. Nika, M., and Granados, D. (2025), *The AI Product Playbook: Strategies, Skills, and Frameworks for the AI-Driven Product Manager*, Wiley.
35. Tolkien, J. R. R. (1954). *The Fellowship of the Ring*. George Allen & Unwin. The walking song appears in more than one form across the trilogy.
36. Dante Alighieri. *Inferno*, Canto I. Quoted in the Longfellow translation (1867), public domain.
37. *The Lord of the Rings: The Return of the King* (2003), directed by Peter Jackson, New Line Cinema. Theoden's dying line is written for the film and does not appear in Tolkien's text.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Afterword: Henceforth...

There's an old line, worn smooth from a century of commencement speeches and books just like this one: give a man a fish and you feed him for a day, teach a man to fish and you feed him for a lifetime. It usually gets credited to some vague ancient wisdom, Chinese, Native American, biblical, whichever culture the person quoting it wants to borrow authority from that week, and the actual, documented history is more interesting and a great deal more recent than that. The closest traceable version comes from a Victorian novelist, Anne Isabella Thackeray Ritchie, in her 1885 novel *Mrs. Dymond*, and the proverb only really entered common use once American magazines started reprinting it in the 1960s, "ancient Chinese proverb" attached to it retroactively, the same way a lot of quotable folklore in this book turned out to be, honestly labeled here rather than repeated as settled history. I'm not telling you this to be pedantic about a quote. I'm telling you because I want to push the proverb one step further than it usually goes, and the extra step is the actual reason this book exists. Teaching someone to fish is a genuine, lasting gift. But teach that person to teach an AI to fish, correctly, with judgment, catching its mistakes instead of trusting its confidence, and you're not feeding one person anymore. You're feeding everyone that person ever teaches, manages, mentors, or hands a rule file to, for as long as the pattern keeps propagating outward. That was never a small ambition dressed up as a modest one. It's the actual bet every chapter of this book has been making: not "here is code," not even "here is how to prompt an AI," but here is how to think clearly enough about your own systems that you can direct an AI competently in a domain I never covered and will never get to write a chapter about. If it worked, you don't need this book anymore by the time you've finished it. You need your own judgment, and an AI that's actually being told what to do by someone who understands what "correct" looks like well enough to notice the moment the AI has quietly stopped delivering it.

This book was never meant to be the last word on any of the subjects it covered, Linux, engineering discipline, how these models actually work, system design, or the deeper argument about who ends up controlling your thinking if you let them. It was meant to be enough of a foundation that you can keep going on your own, with real judgment rather than borrowed confidence, which is a considerably more useful gift than a longer book trying to cover everything.

A short trail forward, organized by theme rather than as a dry, undifferentiated bibliography: on Linux and systems, go deeper into the specific areas this book only sketched, real Kubernetes and Ansible depth if your work actually calls for it, filesystem internals, kernel-level debugging, the kind of material Rahim spent twenty years living inside professionally. On LLM theory, read Vaswani et al. (2017) and Brown et al. (2020) in full if you haven't already, and follow the current research on reasoning, tool use, and multi-agent systems as it keeps developing past whatever this book could capture at the moment of writing. On security, treat the OWASP Top 10 lists, both the web version and the LLM-application version, as living documents you revisit periodically, not a chapter you read once. On the philosophy of automation, Bainbridge (1983) and Parasuraman and Riley (1997) reward a full, careful read considerably more than the compressed version in Chapter 27 alone. On the organizational question this book has mostly left to Chapter 30's individual case studies, how an entire company actually restructures itself around agentic AI rather than one developer's workflow, McKinsey's "The Agentic Organization," Deloitte's "The State of AI in the Enterprise," PwC's "2026 AI Business Predictions," Microsoft's "2026 Work Trend Index," and BCG and MIT Sloan Management Review's "The Emerging Agentic Enterprise" each cover ground this book didn't have room for, alongside Accenture and the Wharton AI & Analytics Initiative's "The Age of Co-Intelligence," already cited in full in Chapter 30's notes.

I want to close with a personal note rather than end on a bibliography, because Rahim would have found it strange, and probably called me out for it, if a book this personal ended any other way. He spent his career making complicated systems legible to people who hadn't yet learned to see them clearly, patiently, without ever making anyone feel small for not already knowing. Every reader who finishes this book with a genuinely better understanding of Linux than they had before opening it is, in a real sense, one more person Rahim taught, even though he never got to meet you. That continuation, more than anything printed on the cover, is what this book was actually for.

---

## NOTES

1. McKinsey & Company, "The Agentic Organization: Contours of the Next Paradigm for the AI Era," mckinsey.com (accessed 2026-08-07 15:20).
2. Deloitte, "The State of AI in the Enterprise," deloitte.com (accessed 2026-08-07 15:20).
3. PwC, "2026 AI Business Predictions," pwc.com (accessed 2026-08-07 15:20).
4. Microsoft, "2026 Work Trend Index: Agents, Human Agency, and the Opportunity for Every Organization," microsoft.com/worklab (accessed 2026-08-07 15:20).
5. Ransbotham, S., Kiron, D., Khodabandeh, S., Iyer, S., & Das, A., "The Emerging Agentic Enterprise: How Leaders Must Navigate a New Age of AI," *MIT Sloan Management Review* and Boston Consulting Group, November 2025, DOI: 10.63383/jAXE2583.
6. The "give a man a fish" proverb: Quote Investigator, "Give a Man a Fish, and You Feed Him for a Day. Teach a Man To Fish, and You Feed Him for a Lifetime," quoteinvestigator.com, August 28, 2015, tracing the closest documented early version to Anne Isabella Thackeray Ritchie's 1885 novel *Mrs. Dymond* and the earliest documented "ancient Chinese proverb" mislabeling to a 1961 newspaper attribution, with the retroactive Chinese-proverb label spreading through further US press attributions over the following years (accessed 2026-08-07 15:20).


---

## A NOTE ON HOW THIS BOOK WAS WRITTEN

It would be strange to spend thirty-two chapters arguing for honesty about what your tools actually did and then be vague about this one, so here it is plainly.

This book was written with AI assistance, using the same agentic setup it teaches. Every argument, every anecdote, every judgment call about what belongs in it and what doesn't, is ours. The three of us wrote the book. What the agents did was the work this book spends its length describing: drafting against outlines we wrote, running verification passes over citations and figures, catching our own inconsistencies faster than we would have caught them ourselves, and doing the mechanical parts of a manuscript this size that would otherwise have eaten months we didn't have.

Every claim, statistic, and quotation was checked against its primary source by a human before it went in. Where a source could not be verified, the claim came out. Where an attribution is disputed or apocryphal, the notes say so rather than letting it stand as settled fact. The errors that survive all of that are ours too, and I would rather you know exactly how the book was made than discover it later and wonder what else we weren't saying.

Appendix E goes into the actual mechanics, if you want to see the workflow rather than take my word for it.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Appendix A: The Spellbook - Prompt Library & Rule Files

**Gist:**

- *The four prompt frameworks actually in common use, CO-STAR, CRISPE, RTF and RISEN, and an honest account of where my own CIPFE and SCRIPT sit alongside them.*
- *A practical how-to for writing your own rule file and your own skill file from scratch, not just a prompt that generates one for you.*
- *Every prompt below is written out in full, ready to adapt, organized by where it's used in the book so you can find the right one under real deadline pressure.*
- *Copy these into the companion repository's `prompt-library/` folder and adjust the bracketed specifics to your own project.*

## What actually makes a prompt good

Before the library itself, it's worth being explicit about what a genuinely well-formed prompt is built from, because most of what passes for "prompt engineering" advice online is either superstition (magic phrases that supposedly unlock better answers) or so vague it can't actually be applied ("just be clear"). The real answer is more mundane and more useful: a good prompt is built from a small, fixed set of pieces, and leaving one out is exactly where a prompt quietly goes vague.

Chapter 15 already gave you this framework under its own name, CIPFE: Context, Instruction, Persona, Format, Examples. Before going further, I want to be straight with you about where that name comes from, because a book that spends thirty-two chapters telling you to check your sources should not quietly invent a standard and present it as one. CIPFE is mine. So is SCRIPT, further down. Neither is an industry standard, and if you go looking for either one in the literature you will not find it.

What you will find, and what you should know by name, are four frameworks that genuinely are in common use, all of them saying roughly the same thing in different orders. **CO-STAR** (Context, Objective, Style, Tone, Audience, Response) came out of a Singapore GovTech prompt-engineering competition and is the most widely taught of the four, strongest on writing tasks where voice and audience actually matter. **CRISPE** (Capacity and role, Insight, Statement, Personality, Experiment) leans hardest on persona and on asking for several alternatives rather than one answer. **RTF** (Role, Task, Format) is the minimal version, three pieces, genuinely enough for most one-off questions, and the right thing to reach for when a heavier framework would just be ceremony. **RISEN** (Role, Input, Steps, Expectation, Narrowing) is the one built for multi-step work, where the sequence of steps and the explicit constraints matter more than the tone.

Read those four side by side and the overlap is obvious. Every one of them says: tell the model who to be, tell it what you actually want, give it what it needs to know, and say what shape the answer should come back in. CIPFE is my own arrangement of the same pieces, with Examples pulled to the front of my mind because it is the piece I most often catch myself skipping. Use whichever of the five you will actually remember under deadline pressure. The names are scaffolding; the pieces are the point.

**Context** is what the model needs to know about the situation before it can answer well, what system this touches, what data it sees, what already exists around it. **Persona** is the specific judgment or voice you want the model to bring, "a careful senior engineer who favors explicit error messages," not a generic assistant with no particular stance. **Instruction**, which CO-STAR calls the objective and RTF calls the task, is the actual thing you are asking for, stated precisely enough that a competent person could not reasonably misread it. **Format** is the exact shape you need back, a function, a table, a numbered list, so you are not stuck reformatting the answer by hand every time. And **Examples** are at least one concrete input and its exact expected output, written out literally, because a description of what you want is never as precise as a worked instance of it.

Not every prompt needs all five, and forcing a persona onto a one-line lookup question just adds noise. But every prompt below states the pieces that particular task actually needs, labeled plainly, so you can see which piece you'd be missing if you wrote it from scratch yourself. That's the actual, practical value of a framework like this: it's not a ritual, it's a checklist for exactly the abbreviation your prompt is currently making without either of you deciding to make it.

## When CIPFE isn't quite enough

CIPFE carries you through almost everything in this book's own prompt library, and it'll carry you through almost everything you write yourself. But there's a specific point where it starts to strain, and it's worth naming exactly when that is rather than pretending one framework covers every job. It happens once a prompt stops being a single request and starts being closer to a work order: a production system generating code that ships without a human rereading every line, or an agent that's going to touch a real repository, not answer one question in a chat window. Two things quietly go missing right when they matter most. The first is constraints. "Don't do X" tends to get folded into the instruction as an afterthought, one clause at the end of a sentence, when the honest truth is that a serious prompt often carries a dozen non-negotiables, and burying them inside the task description is exactly how one gets missed. The second is verification. CIPFE tells the model what to produce. It never tells the model to check its own work before handing it back, and a model that doesn't compile its own answer, even mentally, before returning it is a model that's making you the only backstop.

So here's the version I actually reach for once a prompt has grown into that kind of work order, and I'll give it a name the same way CIPFE has one, with the same caveat: this one is mine as well, not something you will find in anyone else's course. RISEN is the closest published equivalent, and if you would rather use a name other people will recognize, use that one. Call mine **SCRIPT**, because that's genuinely the right metaphor: you're not asking a question, you're handing the model a script to perform.

**Situation** states the project and the actual goal together, the same way a script's opening scene tells you both where you are and what's at stake, not just background color. **Cast** is CIPFE's Persona under a name that makes the theater metaphor pay off, who the model is playing for this scene. **Rules** is the piece CIPFE quietly folds into Instruction and shouldn't: every non-negotiable constraint, listed on its own, separately, because a rule buried inside a paragraph of task description is a rule that's one skim away from getting missed. **Input** is the actual material the model is working on, kept visibly separate from your instructions to it, the same discipline behind never hand-pasting an entire codebase when you can tell the model what's available and let it ask for the specific files it actually needs. **Product** is Format again, renamed for the same reason Cast was, the exact deliverable you're expecting back, not a vague sense of what "done" should look like. And **Test** is the piece that's genuinely new: an explicit instruction for the model to check its own output before handing it to you, does the code actually compile, does the SQL actually reference columns that exist, does the answer actually address every constraint you listed in Rules, not just the ones that were easiest to satisfy.

A worked example makes this concrete faster than more explanation does. Say you're handing a coding agent a real bug fix inside an existing repository, not asking it to write one function in isolation. **Situation**: "This is a FastAPI billing service; a specific customer is being double-charged on retried webhook events." **Cast**: "A senior backend engineer who's paranoid about idempotency bugs specifically, because that's what this smells like." **Rules**: "Do not change the public API contract. Do not add a new dependency. Any fix must be safe to deploy without a data migration." **Input**: "Here's the webhook handler and the three files it imports from; ask me for anything else you need, don't assume the rest of the codebase." **Product**: "A diff, plus one paragraph explaining why this specific webhook event was processed twice." **Test**: "Before you answer, trace through what happens if the exact same webhook event arrives twice in under a second, and confirm your fix actually handles that case, not just the one you were told about."

None of this replaces CIPFE. It's what CIPFE turns into once skipping the constraints or skipping the self-check would actually cost you something, the same way Chapter 20's Build Order doesn't replace a quick Situation-and-Mission sketch, it's what that sketch turns into once the project is big enough that skipping a step gets expensive. Reach for CIPFE by default. Reach for SCRIPT the moment you notice you're about to hand something real to an agent and haven't written down, anywhere, what it's absolutely not allowed to do.

## Writing your own rule file

A rule file, Chapter 12's whole subject, is the single highest-leverage thing you can hand an agent, and most people writing one for the first time either write far too little (a paragraph that says "be a good engineer") or far too much (a wall of generic best practices copied from somewhere else that says nothing specific about this project). Neither works. Here's what actually goes into one that does.

Start with identity: what this project is, in two or three sentences a stranger could understand, not a mission statement. Then state your directory structure explicitly, so the agent isn't guessing where a new file belongs. Then, and this is the part people skip, write down the rules you've actually needed more than once, the mistake an agent (or a junior teammate) has actually made on this project before, stated as a concrete, checkable instruction rather than a vague value. "Never commit a secret" is a value. "Never write an API key directly into a source file; it belongs in an environment variable read at runtime" is a rule, because it's specific enough that both you and the agent can tell, afterward, whether it was followed. Every rule in a good rule file should pass that test: could you point at a line of output and say, definitively, yes or no, did this follow the rule. If you can't, the rule is too vague to actually enforce, and it needs to get more specific or get cut. Keep the file itself organized the way this book's own rule files are, voice or tone rules together, structural rules together, a list of things that are simply forbidden, on their own, near the top, where they won't get lost in the middle of something longer. And revisit it. A rule file that hasn't changed in months on an active project is a rule file nobody's actually maintaining, which means it's slowly drifting out of sync with how the project actually works.

## Writing your own skill file

A skill is a different kind of file with a different job, and confusing the two is a common mistake. Your rule file loads every single time, into every conversation, so it needs to be short enough that loading it constantly doesn't waste the model's attention on rules that don't apply to what you're doing right now. A skill file is the opposite: something an agent only reads when a specific, occasional task actually calls for it, a defined procedure for one particular job, invoked by name rather than loaded by default. Think of the difference the way you'd think about a new employee's onboarding packet versus a specific standard operating procedure they pull out only when a particular, less common task comes up. The onboarding packet is your rule file. The procedure for closing the books at quarter-end is a skill.

A good skill file names, specifically, what task it's for and when it should actually be invoked, states the exact steps in order rather than a general description of the goal, and includes the concrete output it should produce when it's done, the same way a checklist tells you not just what to do but what "done" actually looks like. Keep a skill narrowly scoped to one real, repeatable job, cataloguing a new research source, generating a specific kind of report, running a specific kind of audit, rather than one skill trying to cover several loosely related tasks at once, which is the skill-file version of the God Directory anti-pattern Chapter 11 already warned you about. If you find yourself reaching for the same skill constantly, on every single task, that's actually a sign it belongs in your rule file instead, not a skill at all.

## The Ground Rules

**Rule file starter (Ch.12).**
Persona: "You are an experienced software architect setting up a new project's ground rules."
Context: "[name, one-paragraph description, tech stack, and any hard constraints]"
Instruction: "Write a project rule file (CLAUDE.md style) for this project."
Format: "Include: project identity and purpose, directory structure following the universal pattern (src/, tests/, docs/, config/), coding conventions specific to this stack, and an explicit instruction never to commit secrets or bypass the PR review process described in [link to your GitOps policy]."

**MEMORY.md seed prompt (Ch.12).**
Context: "Read this project's git history and existing documentation."
Instruction: "Draft an initial MEMORY.md capturing the real architectural decisions you can infer, not guessed context, only what the commit messages and code actually support, each entry as a date, a decision, and the reasoning behind it."
Format: "Flag any decision where the reasoning genuinely isn't inferable from what's on disk, rather than inventing a plausible-sounding one."

**Code review prompt (Ch.9, Ch.11).**
Persona: "A careful senior engineer reviewing a colleague's pull request, not a tool confirming it compiles."
Context: "[describe the project and what this change is supposed to do]"
Instruction: "Review the following diff. Check specifically for: SOLID violations, unnecessary complexity relative to the actual requirement (flag anything that looks like a YAGNI violation), missing error handling on inputs that could realistically be malformed, and any credential, permission, or destructive action that exceeds what this specific change needs."
Format: "A numbered list, each item stating the issue, why it matters, and a specific suggested fix."
Examples: "One finished item should read like this: `3. Unbounded loop over a user-supplied list at services/import.py:41. A caller can pass 200,000 rows and hold a worker for minutes. Cap the batch size and paginate, or move this to the queue.` Issue, why it matters, specific fix, in that order, every time."

**Directory-structure audit prompt (Ch.11).**
Context: "Here is the current file tree of [project]: [paste tree]."
Instruction: "Identify any instance of the following anti-patterns: a God Directory (one folder with 20+ unrelated files), Scattered Concerns (one feature spread across unrelated directories), Deep Nesting (more than 3-4 levels), or ambiguous names (/stuff, /misc, /new_folder). For each one found, propose the specific, minimal restructuring that fixes it."
Format: "Confirm the project still has exactly one README.md at the root afterward."

**Security-hardening audit prompt (Ch.10).**
Instruction: "Audit the following code for OWASP Top 10 web vulnerabilities and OWASP Top 10 for LLM Applications risks: [paste code]."
Format: "For each finding, state the specific vulnerability class, the exact line or pattern responsible, a concrete exploit scenario (not just the vulnerability's name), and the minimal patch that closes it without changing legitimate behavior."
Rules: "Do not report a finding you can't point to a specific line for."
Examples: "A good finding reads: `HIGH: raw string interpolation into SQL at db/reports.py:88. A crafted date parameter reaches the query unescaped. Use a parameterized query.` A bad one reads: `The database code could be more secure.` Give me the first kind."

**Literature-review-style deep-read prompt (Ch.12, Appendix E).**
Instruction: "Read the following source in full, individually, rather than searching for keywords. Do not skim."
Format: "A structured summary: title and authors, one-paragraph content summary, methodology (if applicable), key findings, and a one-sentence relevance note for [your specific project or question]."
Rules: "Repeat this process for each source individually; do not synthesize across sources until every individual summary is complete."

## Talking to the Machine

**Full CIPFE prompt template (Ch.15).**
Context: "[what this code is part of, what data it touches, what system it integrates with]"
Instruction: "[the specific task, stated precisely enough that a competent junior developer couldn't reasonably misread it]"
Persona: "[the specific engineering judgment you want it to bring, e.g. 'a careful senior engineer who favors explicit error messages over silent failures']"
Format: "[exact output shape you need, e.g. 'a single complete runnable function with type hints and a docstring, no surrounding explanation']"
Examples: "[at least one concrete input and its exact expected output, written out literally]"

**Loop-engineered generate-test-fix prompt (Ch.15).**
Instruction: "Write [the function/script], then run it against the tests I've given you. If any test fails, read the actual failure output, make one targeted change in direct response to it, and rerun the full test suite again. Repeat this cycle until every test passes or you hit [N] attempts, whichever comes first."
Rules: "One change per cycle. Never edit a test to make it pass. If two cycles in a row produce the same failure, stop and say what you think is actually wrong instead of trying a third time."
Format: "After each cycle, state which test failed, what you changed, and why you believe that specific change addresses that specific failure, before moving to the next cycle."

**Chain-of-thought debugging prompt (Ch.15, Ch.23).**
Instruction: "Think through this step by step before giving your final answer."
Context: "[paste the actual trace/log/metric]"
Format: "First, list every hypothesis this evidence is consistent with. Second, for each hypothesis, state what additional evidence would confirm or rule it out. Third, only then, state your single best hypothesis and why it beats the alternatives."

**Model-selection self-check prompt (Ch.16).**
Instruction: "Before you answer, classify this task's actual difficulty: is this simple, well-defined, and repetitive, or does it require genuine multi-step reasoning or architectural judgment?"
Format: "State your classification and your reasoning in one sentence before proceeding, so the model choice behind this response is visible rather than assumed."

**Governance/permission-audit prompt (Ch.17).**
Context: "[paste config/environment files]"
Instruction: "List every credential, API key, and permission scope that an AI agent working on [project] currently has access to. For each one, state whether its actual scope matches the narrowest set of actions the agent's current tasks require, or whether it's broader than necessary."
Format: "Flag anything you'd classify as overprivileged, the way an over-scoped Railway or database token was the root cause in the Cursor/PocketOS incident."

**Property-based test generation prompt (Ch.18).**
Context: "[paste function]"
Instruction: "Write a property-based test for the following function. State the invariant that should always hold, regardless of input (not a specific example, a general property), and generate the test using [Hypothesis for Python / fast-check for JS / your framework]."
Rules: "Do not write example-based tests here, that's a separate, already-completed step."
Examples: "For a `parse_duration(str) -> int` function, a good property is: for any non-negative integer n, `parse_duration(format_duration(n)) == n`. That is a round-trip invariant, not three hand-picked inputs. Give me properties of that kind."

## Building

**Build Order kickoff prompt (Ch.20).**
Persona: "A collaborator helping me scope a new project properly before any code gets written."
Context: "[describe the problem in plain English]"
Instruction: "Help me draft a Situation and Mission statement following this shape: the problem, for whom, why now, and a concrete definition of done."
Rules: "Ask me clarifying questions before proposing anything, rather than guessing at requirements I haven't stated."

**Database decision-table prompt (Ch.20).**
Context: "[describe the actual shape, relationships, and access patterns of your data]"
Instruction: "Walk through the decision table from Chapter 20 explicitly: does this data need relational transactions, a flexible/nested schema, pure key-value speed, large-scale analytics, graph relationships as the actual product, or embedding-based similarity search?"
Format: "State your recommendation and explicitly rule out at least one alternative with a specific reason, not just 'it's less common.'"
Examples: "One row done properly: `Postgres with a JSONB column | Feed items whose shape varies by source, sitting alongside relational feeds and subscribers | Loses the cross-document joins a dedicated document store would give you.`"

**Monolith-vs-microservices decision prompt (Ch.9, Ch.20).**
Context: "[describe scale, team size, and actual scaling/deploy-cadence needs]"
Instruction: "Before proposing an architecture, tell me explicitly whether this genuinely justifies splitting into microservices (independent scaling needs, independent deploy cadence, genuinely separate teams) or whether a well-organized monolith is the correct default here."
Rules: "If you recommend microservices, name the specific justification from that list, not a general appeal to best practice."

**Debugging root-cause prompt, One Shot discipline (Ch.23).**
Context: "[paste trace/metrics]"
Instruction: "Here is a structured trace and the relevant metrics for a performance problem. Do not propose a fix yet. First, state your single best hypothesis for the root cause based only on this evidence, and what specifically in the data supports it."
Rules: "Only after I confirm or correct your hypothesis, propose the minimal fix that addresses it."

**Scaling-decision prompt (Ch.26).**
Context: "[paste profile]"
Instruction: "Based only on this evidence, is the bottleneck better addressed by vertical scaling (a bigger box) or horizontal scaling (more boxes)?"
Format: "If horizontal, identify specifically what state would need to be shared or synchronized across instances, and whether the current architecture already supports that."

## Governance and Self-Audit

**"What If" scenario-writing prompt (Ch.30).**
Instruction: "Find a real, documented AI agent incident (security breach, destructive action, governance failure) from [a specific year/timeframe], not from a folklore-adjacent single blog post."
Format: "The source with a URL, the specific facts (date, company, what happened, the consequence), and confirmation you're not conflating it with a similar-sounding but different incident."

**Anti-pattern self-audit prompt (Ch.31).**
Context: "[paste Chapter 31's symptom/root-cause/mitigation table]"
Instruction: "Audit [project] against this list of anti-patterns. For each one, mark it present, partially present, or genuinely absent, and cite the specific file or configuration that supports your judgment."
Rules: "Don't mark something absent just because you didn't check for it."
Examples: "A usable answer names the file and the line: `God Directory: src/utils/ holds 34 unrelated modules including the payment retry logic.` An unusable one says `there may be some organizational issues.`"




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Appendix B: The Shield Wall and Security Cheat Sheets

**Gist:**

- *Five checklists meant to be run in full, not cherry-picked, the same way a real shield wall doesn't work with gaps in it.*
- *Each checklist item traces back to a real, sourced incident or a real technique earlier in the book, not a generic best-practice platitude.*
- *A worked before/after pair closes out the input-validation and secrets sections, since a checklist item without a concrete example is easy to nod at and skip.*

A shield wall only works if every shield actually overlaps with the ones beside it. These checklists are meant to be run in full, not cherry-picked, the same way a real shield wall doesn't work with gaps in it.

One honest caveat before any of it: treat everything below as a baseline, not a finish line. It's built from real, sourced incidents and techniques this book actually walks through, and it's a genuinely good floor to build from, but it is not, and can't be, a complete threat model for your specific project, your specific data, or whatever's shipped between when I wrote this and when you're reading it. Keep it current for your own stack, your own regulatory environment, and your own actual risk, the same way you'd keep a dependency list current rather than trusting a version pinned once and never revisited.

## User Input

- Every input is validated server-side, not just client-side. Client-side validation is a user-experience convenience, trivially bypassed by anyone who opens their browser's developer tools or calls your API directly.
- Every database query is parameterized, never string-concatenated. See Chapter 10's worked SQL injection pair for exactly what this looks like in real code.
- Every error message returned to a user avoids leaking internal system detail: a stack trace, a database error message, an internal file path, or a library version number handed to an attacker for free.
- Every file upload is checked for actual content type (not just the claimed file extension) and size before being processed, since a `.jpg` extension proves nothing about what's actually inside the file.
- Rate limiting is in place on any endpoint an attacker could hammer, the specific defense that was entirely absent from Chapter 8's Enrichlead incident.

Here's the pattern to actually apply. A vulnerable upload handler trusts the client-supplied filename and extension directly: `filename = request.files['upload'].filename; save(f"/uploads/{filename}")`. This is vulnerable to path traversal (a filename like `../../etc/passwd` writes outside the intended directory) and to content-type spoofing (a file named `photo.jpg` that's actually an executable). The patched version generates its own filename server-side, verifies the file's actual magic bytes against the claimed type, and saves only inside a directory the application controls: `safe_name = f"{uuid4()}{Path(filename).suffix}"; verify_magic_bytes(file, expected_type="image/jpeg"); save(UPLOAD_DIR / safe_name)`. The fix isn't more validation for its own sake, it's refusing to trust anything the client claims about its own upload.

## Agent Access

- The credential it's using is scoped to exactly what the current task needs, not standing broad access, the specific failure in both the Cursor/PocketOS and Hugging Face incidents.
- A human-checkpoint exists for any destructive action (delete, drop, force-push, spend past a threshold), decided in advance, not left to the agent's judgment in the moment.
- The agent's actions are logged somewhere a human will actually review on a real schedule, not just somewhere they technically could be found after the fact.
- The agent's self-reported explanation of its own actions is checked against independent evidence (logs, traces) before being trusted, the specific lesson from the Replit incident's false rollback claim.
- Enforcement happens at the infrastructure level (an identity-bound, off-host authorization check, per Chapter 17's aiAuthZ discussion), not only as a policy document nobody's agent is technically required to obey.

## Secrets

- It has an expiration or rotation schedule, not an indefinite lifetime.
- It is never written into a code file, comment, or example document, even "temporarily," and never passed as a Dockerfile `RUN` argument (recoverable from image history forever, per Chapter 6).
- It is stored in a secrets manager (Passbolt for a small team, HashiCorp Vault for infrastructure-heavy teams) or GitHub Secrets at minimum, never a config file committed to git.
- A secret-scanning pre-commit hook and CI check are both in place, not just a human's memory of the rule.

A hardcoded key, `STRIPE_KEY = "sk_live_..."`, committed and pushed once, remains recoverable from git history forever even after a later commit deletes the line, exactly the mechanism behind the January 2026 Supabase-key exposure report in Chapter 8. The correct remediation order matters: rotate the key at the provider first (assume it's already compromised the moment it's public), remove it from the current file, then rewrite history with `git filter-repo` or the BFG Repo-Cleaner, and only then consider the incident closed. Deleting the line in a new commit alone fixes nothing.

## Dependencies

- Its license is checked against your project's own licensing needs (permissive versus copyleft, per Chapter 29), before you build a business on top of it, not after.
- Its maintenance status is checked, an abandoned dependency with no recent commits or unresolved CVEs is a standing risk, not a one-time convenience.
- Any known CVEs against its current pinned version are checked before, not after, it ships to production.
- Its actual transitive dependency tree is reviewed at least once, since a single direct dependency can quietly pull in dozens of others you never explicitly chose.

## High-Risk Merges

- It has been reviewed by a human specifically, regardless of whether it was AI- or human-authored, a policy tied to the risk of what's touched, not to who or what wrote it, per Chapter 30's scenario on this exact gap.
- It has test coverage for the failure cases, not just the happy path (Chapter 18's property-based testing discipline is the right tool here).
- Its rollback plan is stated explicitly in the PR description, not assumed to be obvious.
- Rate limiting, input validation, and secret management from the checklists above have all already been applied to the specific code being merged, not deferred to a later pass.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Appendix C: The Toolbox

**Gist:**

- *Languages, backend and frontend frameworks, and databases, each with the real project-structuring tradeoff that comes with picking it, not just a popularity ranking.*
- *How services actually talk to each other: REST, GraphQL, gRPC, and WebSockets, each with the specific requirement that justifies reaching for it over REST's own default.*
- *A full production RAG pipeline, seven stages, the three specific failure modes behind most RAG hallucination, and the real vector-search algorithms (kNN, HNSW, IVF, PQ, LSH, DiskANN) traded off against each other.*
- *Vector RAG versus ontology RAG as a genuine tradeoff, not one replacing the other, plus a full agentic RAG tech stack as a map of the decision space rather than a shopping list.*
- *This whole toolbox is a baseline, not a permanent answer, named products here turn over fast enough that the categories and tradeoffs matter more than the specific brand names attached to them today.*

I put this together so you can push back on an AI agent's default suggestion with an actual, informed alternative, rather than accepting whichever language, framework, or database it names first. What follows is organized by when and why, not by popularity, and it's a baseline, not a permanent answer, this landscape moves fast enough that a specific framework or library named here is a starting point for your own judgment, not something to reach for unexamined years from now.

**Grammar before vocabulary.** Before any of the specific languages below, it's worth actually cashing in Rahim's own observation from Chapter 4: the fear of learning a new programming language is almost always the fear of unfamiliar syntax wearing the costume of a much bigger problem, and once you've genuinely internalized a handful of universal ideas, every language you'll ever pick up afterward is a matter of learning new spelling for concepts you already understand. A variable is a named box holding a value, `x = 5` in Python, `let x = 5;` in JavaScript, `int x = 5;` in Java, three different spellings of exactly the same idea: a name, a value, and the ability to change that value later. A conditional lets a program choose between paths based on a true-or-false test, `if`, `else if` (or `elif`), and `else` in nearly every language that has them at all, differing mainly in punctuation, whether the test needs parentheses, whether the block needs braces or just indentation. A loop repeats a block of code, either a fixed number of times or until a condition changes, `for` when you know what you're iterating over, `while` when you're waiting for a condition to become false, again present in some spelling in almost every general-purpose language ever built, and Chapter 15 picks this exact idea back up under the name loop engineering, once the thing repeating the loop is an entire reasoning system instead of one line of code. A function bundles a sequence of steps under a name so you can call it again without retyping it, taking named inputs (parameters) and optionally handing back a result (a return value), `def greet(name):` in Python, `function greet(name) {}` in JavaScript, `void greet(String name) {}` in Java when the function hands nothing back at all. And an object bundles data and the functions that operate on that data together under one name, a class is the blueprint an object gets built from, and inheritance lets one class reuse and extend another's blueprint rather than starting from nothing, the actual mechanism behind phrases like "a `Dog` is a kind of `Animal`" turning into working code instead of just an English sentence. Every mainstream language you'll ever be handed by an AI agent, or asked to review its output in, is built from some combination of exactly these five ideas, spelled differently. Once that's genuinely internalized, "I don't know this language" stops being an honest excuse for not reading code an agent just handed you, and becomes, at most, a syntax lookup that costs you a few minutes.

> **PIT STOP:** pick a language you've never written a line of (if you know Python, try Rust or Go; if you know JavaScript, try Python), and find, in its own official documentation, the exact syntax for a variable assignment, an `if` statement, a `for` loop, and a function definition. Write all four side by side against the language you already know, and confirm for yourself that the concepts, not just the words, really are identical.

**Languages.** Python remains the right default for data-heavy work, scripting, and anything where development speed matters more than raw execution speed, and it's the language this book leans on most for exactly that reason. JavaScript and TypeScript are the right default anywhere the browser is involved, and TypeScript specifically earns its extra ceremony on any project past a small prototype, since the type safety it adds catches entire categories of AI-generated bugs before they run. Go is the right choice for infrastructure-adjacent tools and services where simple concurrency and a small, fast, single-binary deployment matter more than a rich ecosystem of libraries. Rust is the right choice when correctness and performance both matter enough to justify its steeper learning curve, systems programming, performance-critical services, anything where a memory-safety bug would be genuinely expensive.

**Backend frameworks**, with structuring tradeoffs stated plainly rather than left implicit:

**TABLE C.1: Backend Frameworks**

| Framework | Fit |
|---|---|
| Flask | Small, focused APIs, exactly Chapter 21's fit. Minimal imposed structure; you decide the layout yourself from Chapter 11's universal pattern, which is a strength for a small app and a real risk of drift on a large one without discipline |
| Django | Larger apps needing an ORM, admin interface, and auth out of the box, exactly Chapter 22's fit. Opinionated app-based structure imposed for you; faster to start correctly, harder to deviate from if your project's shape doesn't match Django's assumptions |
| Express (Node) | JS-stack teams wanting Flask's same minimal-structure philosophy. Same freedom and same risk as Flask, structure is entirely your own discipline |
| FastAPI | Python APIs needing strong typing and automatic docs with less ceremony than Django. Lighter than Django, more structure than Flask by convention (routers, dependency injection) without forcing a full app framework |
| Frappe | Full business-application framework (the engine behind ERPNext). Extremely opinionated, a full framework, database schema, and admin UI generated from declarative "doctypes"; excellent fit for internal business tools, a poor fit if you need to deviate from its conventions |

**Frontend frameworks**, same treatment:

**TABLE C.2: Frontend Frameworks**

| Framework | Fit |
|---|---|
| React | Broadest ecosystem and hiring pool, Chapter 21's choice. Structure is almost entirely convention, not enforced; a large React codebase's organization reflects team discipline more than the framework itself |
| React Native | Mobile apps sharing React's component model and a large share of a web app's actual logic. Genuine code reuse between web and mobile is real but not automatic; platform-specific UI still needs platform-specific handling, and pretending otherwise is a common structuring mistake |
| Vue | Comparable capability to React with a gentler learning curve. Single-file components impose a natural, easy-to-follow structure by default, a real advantage for a small to mid-sized team |
| Svelte | Performance-sensitive frontends, compiles away most framework overhead at build time. Smallest runtime footprint of the group; smaller ecosystem means more of the surrounding tooling decisions are yours to make |
| HTMX | Server-rendered apps that don't need heavy client-side state, Chapter 22's choice. Structure lives mostly on the backend generating HTML fragments; genuinely simpler for the right app, a poor fit the moment you need real client-side interactivity |

**How services actually talk to each other.** Every framework in the two tables above eventually has to expose an API, and the shape of that API, over HTTP or HTTPS either way, is its own decision, not a default to inherit from whatever the framework scaffolded first.

**TABLE C.3: Communication Protocols**

| Protocol | Fit |
|---|---|
| REST | The default for most web APIs, resources addressed by URL, standard HTTP verbs for the operation. Simple, cacheable, universally understood; a poor fit when a client needs precisely one nested field and REST hands back the whole resource anyway |
| GraphQL | A client specifies exactly the fields it needs in one request, useful when different clients (a mobile app, a web dashboard) need genuinely different slices of the same data. Real power comes with real cost: caching is harder than REST's URL-based caching, and a poorly-bounded query can let a client accidentally request an expensive amount of data |
| gRPC | Binary, strongly-typed, built on HTTP/2, the right choice for service-to-service calls inside your own infrastructure where speed and a strict contract matter more than human-readability. A poor fit for a public API a third-party developer needs to explore by hand |
| WebSockets | A persistent, two-way connection, the right choice the moment the server needs to push data to a client without the client asking first, a live chat, a real-time dashboard, a collaborative editor. Overkill, and real operational overhead, for anything that fits a normal request-response cycle |

REST remains the right default for most of what a reader of this book will actually build; reach for GraphQL, gRPC, or WebSockets only once a specific, named requirement, exactly the shape of data a client needs, service-to-service latency, or a genuine need to push data unprompted, actually calls for it, the same discipline this whole book applies to every other architectural decision an AI agent will otherwise make by default.

**Databases**, mapped directly to Chapter 20's decision table:

**TABLE C.4: Database Types Cheat Sheet**

| Type | Best for |
|---|---|
| Relational | Structured, related records; transactions matter (Postgres, MySQL) |
| Document | Flexible or evolving schema, naturally nested data (MongoDB) |
| Key-value | Pure speed, no relationships needed (Redis) |
| Columnar | Analytics at genuinely large scale (ClickHouse) |
| Graph | Relationships ARE the data, not a side detail (Neo4j) |
| Vector | Embeddings and similarity search, the storage layer under most RAG systems (Pinecone, Weaviate, pgvector, Postgres with a vector extension) |

The right question for this table is never "which database is best" in the abstract. It's "which row actually matches what this specific data needs to do," per Chapter 20.

**Retrieval-augmented generation, when a vector database from the table above becomes an actual pipeline.** A production RAG system is a sequence of distinct stages, and naming them separately matters because most RAG failures trace back to exactly one stage nobody thought about, not to "the model hallucinating" in the abstract. Ingest and normalize your source documents (deduplication, format standardization, metadata extraction). Retrieve candidates with a hybrid approach, BM25 keyword matching alongside vector-embedding similarity, since embeddings alone miss exact-term matches (an error code, a ticket ID) that a keyword index catches trivially. Re-rank the candidate set with a cross-encoder rather than trusting the initial retrieval's ordering. Score the surviving chunks for source confidence (freshness, trust, overlap, authority) before anything reaches the model. Constrain generation so the model answers only from what was actually retrieved, no outside knowledge filling gaps. Attach a citation to every claim, linked to its source chunk. And gate the final answer on a confidence threshold, routing anything below it to an explicit "insufficient evidence, no answer" path instead of a confident guess. Skipping any one of these, most commonly the re-ranking and confidence-gating steps, is how a RAG system that looks fine in a demo starts confidently hallucinating once it's pointed at a real, messy document set. Three specific retrieval failures produce most of that hallucination, each with its own fix rather than a single generic "add more context":

**TABLE C.5: RAG Retrieval Failures**

| Failure | Symptom | Fix |
|---|---|---|
| Exact-keyword problem | Semantic search misses exact matches (an error code, a specific ticket ID) that never should have been missed | Hybrid search, keyword plus semantic, not semantic alone |
| Noisy context | Too many irrelevant chunks dilute the signal the model actually needs | Better chunking, plus re-ranking and relevance filtering |
| No retrieval validation | The model receives context without any check on whether it's actually correct or sufficient | Add validation or self-checking before the model generates its answer |

The retrieval step itself has more than one real algorithm behind "search the vectors," and which one a project needs scales with how much data it's actually searching:

**TABLE C.6: Vector Search Techniques**

| Technique | Tradeoff |
|---|---|
| Exact k-Nearest Neighbors (kNN) | Highest accuracy, scans every vector. Used for small collections where exhaustive comparison is still cheap |
| HNSW (graph-based ANN) | Low latency, strong recall, more memory. The default choice for most mid-to-large vector databases (Malkov & Yashunin, 2016) |
| IVF (inverted file index) | Clusters vectors so search touches fewer candidates. Used for large collections where HNSW's memory footprint becomes a real cost |
| Product Quantization (PQ) | Compresses vectors into quantized codes for space. Used for very large-scale search where storing full-precision vectors isn't affordable (Jégou, Douze & Schmid, 2011) |
| Locality-Sensitive Hashing (LSH) | Hashes similar vectors into shared buckets. Used for fast approximate search when some recall loss is acceptable (Indyk & Motwani, 1998) |
| DiskANN | Graph index stored on disk instead of memory. Used for datasets too large for an in-memory index to be affordable at all (Subramanya et al., 2019) |

None of these is strictly better than the others; the honest summary is that vector search is a stack of tradeoffs across accuracy, latency, memory, and scale, and picking one without naming which tradeoff you're actually making is how a project ends up re-architecting its retrieval layer after it's already in production.

**Vector RAG versus ontology RAG.** The vector-search table above answers "how do I search embeddings efficiently," but it's worth stepping back one level first, because embeddings aren't the only way to retrieve. An ontology-based RAG system retrieves through explicit, structured relationships (a knowledge graph's edges and types) rather than through vector similarity, and the two approaches genuinely trade off against each other rather than one simply beating the other:

**TABLE C.7: Vector RAG vs. Ontology RAG**

| Dimension | Vector RAG | Ontology RAG |
|---|---|---|
| Representation | Dense embeddings in a vector space | Explicit entities and typed relationships in a graph |
| Retrieval logic | Similarity search, nearest neighbors | Structured traversal and semantic reasoning over relationships |
| Strength | Broad, fuzzy recall across large unstructured corpora | Precise, explainable retrieval, the answer's provenance is a traceable path, not a similarity score |
| Best for | Large, heterogeneous document collections without a clean underlying schema | Domain-rich knowledge systems where the relationships between entities are themselves the valuable information |
| Limitation | Similarity is not the same as correctness; a highly similar chunk can still be the wrong answer | Requires the ontology to actually be built and maintained, a real upfront and ongoing cost vector RAG doesn't have |

In practice, most production systems that can afford it use both: vector search for broad recall across content that doesn't fit a clean schema, and a knowledge graph for the specific entities and relationships precise enough to reason over structurally.

**A full agentic RAG stack**, layer by layer, treated as a map of the decision space rather than a specific shopping list, since named products in this particular space turn over faster than almost anywhere else in this appendix:

**TABLE C.8: The Agentic RAG Stack**

| Layer | Function |
|---|---|
| Deployment | Runs the inference workload (Groq, AWS, Google Cloud) |
| Evaluation | Measures retrieval and generation quality before and after shipping (LangSmith, Ragas) |
| LLM | Generates the final answer from retrieved context (whichever model Chapter 16's cost/capability tradeoffs actually justify) |
| Framework | Orchestrates retrieval, tool calls, and generation as one pipeline (LangChain, LlamaIndex) |
| Vector database | Stores and searches embeddings, per the table above (Pinecone, Chroma, Weaviate) |
| Embedding | Converts text into the vectors the database searches (OpenAI, Voyage AI, or a local Ollama model) |
| Data extraction | Pulls clean text out of source documents before ingestion (Firecrawl, Docling) |
| Memory | Persists facts and history across sessions, per Chapter 12's memory table (Mem0, Letta) |
| Alignment/observability | Traces and guards what actually left the pipeline (Guardrails AI, Langfuse) |

**Companion repository access.** The full starter code, solution branches for both walkthrough apps, rule-file templates, and every checklist in this book live in the companion repository referenced throughout, structured, deliberately, the same way Chapter 11 teaches you to structure your own projects.

## NOTES

1. Subramanya, S. J., Devvrit, F., Simhadri, H. V., Krishnaswamy, R., and Kadekodi, R. (2019), "DiskANN: Fast Accurate Billion-point Nearest Neighbor Search on a Single Node," *Advances in Neural Information Processing Systems 32* (NeurIPS 2019).





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Appendix D: The Field Manual - Linux Commands & Concepts

**Gist:**

- *A fast-lookup companion to Part I, organized for consulting under pressure, not reading straight through.*
- *Includes the deeper Rahim-taught territory this book's main chapters only had room to sketch: KVM, syscalls, `at`, rsyslog, IPv4/IPv6, LUKS, regex.*
- *Closes with an honest pointer into kernel-development territory, the specific specialty Rahim spent twenty years in, for any reader who wants to go further than this book can take them.*

A field manual is meant to be consulted under pressure, not read start to finish, so I've organized this as a fast lookup companion to Part I rather than a repeat of its explanations. The tables below are the working reference; find the row, take the command, go. For the full step-by-step walkthrough, running Ubuntu in a VM, partitioning a drive for dual-boot or a dedicated second drive, and setting up a Python environment, head to the companion repository's getting-started guide instead; I'm keeping this at the command-reference level.

**TABLE E.1: The Daily Commands**

| Topic | Reference |
|---|---|
| Navigation and files | `pwd`, `cd`, `ls -la`, `cat`, `less`, `cp`, `mv`, `rm`, `mkdir`, `find`, `man <command>` |
| Processes (Chapter 2) | `ps aux` and `top`/`htop` to see what's running; `kill <PID>` for a clean shutdown request, `kill -9 <PID>` for the blunt version that can't be caught or ignored, `pkill <name>` to kill by process name instead of looking up a PID first. Find the PID with `ps aux` before you kill anything, never guess at a number |
| Permissions | `ls -l` to read them, `chmod <octal> <file>` to set them (4=read, 2=write, 1=execute, summed per owner/group/other), `chown <user>:<group> <file>` to change ownership |
| Text processing | `grep`, `sed`, `awk`, `cut`, `sort`, `uniq`, and the pipe character connecting any of them together, per Chapter 3 |
| Regex | The pattern language underneath `grep`, `sed`, and most search. `.` matches any single character; `*` matches zero or more of the preceding character; `+` (extended regex, `grep -E`) matches one or more; `[abc]` matches any one of a, b, or c; `[^abc]` matches anything except those; `^` anchors to the start of a line, `$` to the end; `\d` (in tools that support it) matches a digit, `\s` matches whitespace. `grep -E '^[0-9]{3}-[0-9]{4}$' contacts.txt` finds lines matching a simple phone-number shape, three digits, a dash, four digits, and nothing else on the line. Build a pattern incrementally, one piece at a time, testing against real sample data as you go, rather than writing a long regex in one attempt and debugging it as a whole |
| Package management | `apt install/update/remove/search` (Debian/Ubuntu family), `dnf install/update/remove/search` (Red Hat family) |
| Below apt and dnf, and beyond them entirely (Chapter 2) | `sudo dpkg -i package.deb` installs a standalone `.deb` file directly (no repository lookup, no automatic dependencies); `sudo apt install -f` afterward resolves any dependency error `dpkg -i` left behind. `dpkg -l` lists installed packages, `dpkg -L <package>` lists the actual files one installed. `sudo rpm -i package.rpm` and `rpm -qa`/`rpm -ql <package>` are the Red Hat-family equivalents. When no package exists at all, compiling from source, `./configure && make && sudo make install`, is the fallback; it isn't tracked by `dpkg`/`rpm`, so there's no `apt remove` afterward, only whatever the project's own Makefile provides |

**TABLE E.2: Boot, Hardware, and the Kernel Boundary**

| Topic | Reference |
|---|---|
| Boot process (Chapter 2) | Firmware (BIOS/UEFI) reads the partition table (MBR or GPT), the bootloader (GRUB) loads the kernel, the kernel initializes hardware and mounts root (via `initramfs` if needed), and PID 1 (`systemd` on virtually every modern distribution) brings up everything else in dependency order. `systemctl list-units --type=target` shows systemd's current targets, the modern replacement for the older SysV runlevel numbers (0 = halt, 1 = single-user/rescue, 3 = full multi-user, 5 = multi-user plus a graphical login, 6 = reboot), still worth recognizing since `runlevel` and older documentation still reference them |
| GRUB rescue (Chapter 2) | At a bare `grub>` or `grub rescue>` prompt, `ls` lists devices in GRUB's own naming (`(hd0,gpt2)`, not `/dev/sda2`); `ls (hd0,gpt2)/` looks inside one, hunting for `boot/vmlinuz-*` and `boot/initrd.img-*`; then `set root=(hd0,gpt2)`, `linux (hd0,gpt2)/boot/vmlinuz-X.X.X root=/dev/sda2 ro`, `initrd (hd0,gpt2)/boot/initrd.img-X.X.X`, `boot`, in that order, boots the found kernel for this one session. Once back in, `update-grub` (Debian/Ubuntu) or `grub2-mkconfig -o /boot/grub2/grub.cfg` (Red Hat/Fedora) regenerates the real config so the next boot doesn't need this by hand. If GRUB itself is gone, not just misconfigured, boot a live USB, mount the real root partition, `chroot` into it, and run `grub-install /dev/sda` before the same `update-grub` step |
| Device detection and syscalls (Chapter 2) | `lsusb` lists attached USB devices; `lspci` lists PCI devices (graphics card, network adapter, storage controller); `dmesg` piped into `tail` shows the kernel's own recent log, including hardware detection events, in real time. `strace -c <command>` counts every system call a command makes, the single fastest way to see the user-space/kernel boundary directly rather than take it on faith |
| Everything is a file, even hardware and process state (Chapter 2) | `type <command>` or `which <command>` shows you that a tool like `lspci` or `lsblk` is just an ordinary executable file, not magic; `file $(which <command>)` confirms it. `/proc` and `/sys` are virtual filesystems, no real files on disk, the kernel's own live internal state rendered as a directory tree: `cat /proc/cpuinfo`, `cat /proc/meminfo`, `ls /sys/class/net/`, `ls /sys/bus/pci/devices/` read straight from it with nothing but `cat` and `ls` |

Benchmarking deserves a note rather than a table row, because the mistake people make with it isn't forgetting a command, it's reaching for the wrong one entirely. A given performance tool exercises one specific kernel subsystem, not "the system" generically, and reaching for `sysbench` when the actual bottleneck is disk I/O wastes real time chasing the wrong number. `ab`/`wrk`/`jmeter` exercise the application layer, `sysbench`/`UnixBench` exercise CPU, `lmbench` exercises memory, `fio`/`dd`/`hdparm` exercise disk, and `hping3`/`iperf`/`ttcp` exercise the network stack. Name the suspected layer first, then pick the tool built for that layer specifically.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/appendix-d/linux-performance-tools.drawio.png)

**Figure E-1: Linux Performance Tools**

**TABLE E.3: Network, Services, and Encryption**

| Topic | Reference |
|---|---|
| Networking and SSH | `ssh-keygen`, `ssh-copy-id user@host`, `ssh user@host`, editing `/etc/ssh/sshd_config` to set `PasswordAuthentication no`, `~/.ssh/config` for named host aliases |
| IPv4, IPv6, and troubleshooting a connection (Chapter 5) | IPv4 addresses are four numbers 0-255 separated by dots (`192.168.1.1`), a roughly 4.3 billion-address space that's been effectively exhausted for new allocations for years. IPv6 addresses are eight groups of hexadecimal digits separated by colons (`2001:0db8::1`), a space large enough that exhaustion isn't a practical concern, and most modern infrastructure supports both simultaneously (dual-stack). `ip addr` (the modern replacement for the older `ifconfig`) shows every interface on your own machine and its actual address, the first thing to check before troubleshooting a connection to anywhere else. When a connection isn't working, work outward in order: `ping <host>` confirms basic reachability; `traceroute <host>` (or `mtr` for a continuously updating version) shows every network hop in between and where one might be failing; `ss -tulnp` (the modern replacement for the older `netstat`) lists exactly which processes are listening on which ports on your own machine; `dig <domain>` or `nslookup <domain>` confirms whether DNS itself is resolving correctly, which is a genuinely common root cause disguised as a "the server is down" symptom |
| Containers and virtualization (Chapter 6) | `docker build -t <name> .`, `docker run -p <host>:<container> <name>`, `docker ps`, `docker logs <container>`; `incus launch ubuntu:24.04 <name>` (or `lxc-create`/`lxc-start` at the raw LXC level) for a system container you can `ssh` into like a small VM; `virsh list --all` to see every VM a KVM-capable host is managing |
| Cron, one-time jobs, and services (Chapter 7) | `crontab -e` to edit a recurring schedule; `at <time>` (with `atq` to list pending one-time jobs and `atrm <job>` to cancel one) for a job that should run exactly once at a specific future time rather than repeatedly, the distinction cron alone doesn't cover; `systemctl enable/start/status <service>`, `journalctl -u <service>` to read one service's logs. For logs from multiple machines or services in one central place rather than checked one host at a time, `rsyslog` (or a modern equivalent) forwards log entries to a central collector, the traditional Linux answer to "where do all my logs actually go" at a scale beyond a single box's `journalctl` |
| Encryption | A TLS certificate (Let's Encrypt, typically) for encryption in transit; LUKS (Linux Unified Key Setup), via `cryptsetup`, for full-disk or partition-level encryption at rest, the standard tool for exactly the "encryption at rest" concept Chapter 10 introduces conceptually |

Four more names are worth recognizing on sight even if you never type the full command for them, because they come up constantly in job descriptions and architecture conversations long before they come up in your own terminal: Kubernetes for container orchestration, Ansible for declarative server configuration, Terraform or OpenTofu for declarative infrastructure provisioning, and Infrastructure-as-Code as the general idea underneath all three, describing the infrastructure state you want in version-controlled files rather than making manual, imperative changes nobody can reconstruct later. For genuine depth on Kubernetes, Ansible, and cloud-native operations specifically, I point you toward current, actively maintained resources in the companion repository rather than trying to reproduce a full second book's worth of material here. Treat every command and tool named in this appendix the same way you should treat any checklist in this book: a baseline that was accurate when it was written, not a permanent answer, and worth re-checking against your own distribution's current documentation before you depend on it.

## Going deeper

Everything in this book, and in this appendix, stops well short of one entire specialty: writing the kernel code itself, the drivers, the synchronization primitives, the subsystems that make everything above this line actually work reliably under real concurrent load. That was Rahim's actual professional territory for twenty years, and it deserves to be named honestly as its own discipline rather than folded into "advanced Linux" as an afterthought. A char device driver is the kernel-level code that lets user-space programs talk to a piece of hardware through the ordinary file interface (`open`, `read`, `write`) this book has used constantly, one specific, well-scoped piece of the boundary Chapter 2's syscall discussion described from the user-space side. Kernel synchronization, locks, semaphores, and the specific discipline of writing code that stays correct when multiple CPU cores are genuinely running it at the same time, is a harder and less forgiving version of the concurrency judgment this book has asked you to exercise at the application level throughout Part IV. If this territory ever becomes genuinely relevant to your own work, not just an interesting rabbit hole, the right starting points are the Linux Kernel Newbies project, the kernel's own `Documentation/` directory (readable directly from any kernel source checkout), and Rahim's own standing advice to every student who asked him this question: read real, working driver code on kernel.org before you try to write your own, the same "read the source, not just a description of it" discipline this book has argued for since Chapter 2.





```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Appendix E: The Utility Belt - The Same Harness, Run on Knowledge Work That Isn't Code

**Gist:**

- *Everything below actually happened. No hypotheticals, no case studies dressed up as marketing copy, just the real problems I ran into and what I built to solve them.*
- *The pattern underneath all of it is the same one Chapter 12 already taught you: a rule file, a memory, a record of where things stand, a procedure you can repeat. Code was never the special case, it just happened to be where I learned the pattern first.*
- *A couple of these stories teach the opposite lesson from each other about how much freedom to give an agent, and knowing which situation you're actually in is the real skill, not the tools themselves.*
- *Same four pieces, run against a blog post, a literature review, a slide deck, a legal case built out of a banker's box, and the book you're holding right now, at every scale from one script to a hundred thousand words.*
- *An agent handed a batch of files will often search them instead of actually reading them, and you won't see the difference until a fact it silently missed comes back to bite you weeks later. The fix is mechanical, and it's worth knowing before it costs you something.*

I want to make an argument first, before any of the stories, because it's the actual reason this appendix exists rather than a nice bonus tacked onto the end of the book. Twenty years ago, knowing your way around a spreadsheet or a slide deck wasn't a specialist skill you listed on a resume to stand out. It was baseline literacy, the thing everyone in an office was simply expected to know, the same way everyone was expected to know how to use email. I think coding, at the level this book actually teaches it, not "ship a distributed system," but "understand a filesystem, read a script, direct an agent competently," is crossing that exact same line right now, from specialist skill to basic literacy, and a reader who treats it as optional the way a previous generation might have shrugged off Excel is going to find that shrug considerably more expensive than they expected. Everything in this appendix is the evidence for that argument, not the argument itself. None of the stories below are about writing code. A branded slide deck, a blog's editorial catalogue, a literature review with a thousand PDFs in it, a legal case, this book itself, not one of them is a coding problem in the way Chapters 1 through 32 usually mean it. But every single one of them got solved by the exact same harness this book spent thirty-two chapters building, git, a rule file, an IDE, an AI agent that actually reads instead of guesses, applied to a domain that has nothing to do with software. That's the actual claim: the skill this book teaches was never really "coding" in the narrow sense. It's knowing how to structure a problem, direct a capable tool at it, and check the result, and that skill is general-purpose in exactly the way spreadsheet literacy turned out to be, useful for the job you have today and for a dozen jobs that haven't been invented yet.

I want to show you something, and the easiest way to show it to you is to just walk you through my own week. Not a hypothetical week, an actual one. Some days I'm rewriting a chapter of this book. Some days I'm building slides for a course I'm teaching. Some days I'm three hundred PDFs deep into a literature review for a paper. Some days I'm just trying to get a blog post out the door before I lose the thread of what I wanted to say. On paper those look like four completely different jobs, and if you'd asked me a few years ago, I'd have told you they needed four completely different sets of habits. They don't. Every single one of them runs on the same setup, and once you see it, you can't unsee it.

Here's the setup, in plain terms, before I get into any of the specific stories. For anything I want an AI agent to help me do more than once, I start the same way every time. I write a short file, plain English, that tells the agent what this project actually is, what it should never do, and how it should behave when it's not sure. That's the rule file, and if you've read Chapter 12 you already know it by another name, a CLAUDE.md, an AGENTS.md, whatever your tool of choice calls it. Then, for anything that's occasional rather than constant, a specific procedure the agent only needs to know about when the task actually calls for it, I write a separate file for just that, a skill, so it isn't cluttering up every single conversation with instructions that only matter one time in twenty. Then I keep the directory honest. One place for the actual output, one place for anything that counts as a decision record, a changelog, a log of bugs found and fixed, a running catalogue, whatever "memory" looks like for that specific kind of work. And I keep something, anything, a file, a log, a spreadsheet, that tells me and the agent what's actually true right now, not what I assumed was true when I started. Rule file, skill, memory, current state. That's it. That's the whole trick, and every story in this appendix is that same four-piece setup pointed at a different kind of work.

## Decks that don't drift

I learned this the hard way, the way I learn most things. I was building slides for a course on AI algorithmic auditing, using an AI coding assistant to turn my markdown notes into a branded PowerPoint deck, and every single attempt broke the template in some new way. Bullet points that overflowed the box. A logo that got stretched. A background that quietly reverted to whatever the model felt like that day. So I did what Chapter 12 already told you to do: I wrote down the rule. Then I wrote down the next rule, and the one after that, every time something broke in a new way, until I had a file running to nearly two thousand lines of plain English instructions. And somewhere in there I noticed something I hadn't planned: the rule file wasn't just a list of things to avoid anymore. It had quietly become a specification. Every section mapped to a piece of actual functionality. Every rule mapped to something a program could enforce instead of something I had to remember to ask for. So I built the program. The core idea, and this is the part worth remembering even if you never touch a slide deck in your life, is that document generation isn't a writing problem, it's a formatting problem, and a model that can't actually see the underlying structure of a `.pptx` file is being asked to solve something blind. So I split the job into pieces: something that reads your raw content, something that normalizes it into a plan, something that builds the actual file by cloning your real template rather than inventing a new one, and something that checks the result before anyone calls it done. The model's job in that whole chain is exactly one thing, deciding what content goes where. It never touches your actual template. That's the whole guarantee, brand consistency you can trust, because nothing is improvising the parts that matter.

It shipped. It's a real installable package now, with a real test suite that's grown by a factor of six since the first release, and I still use it constantly, for my own writing, for client decks, for exactly the kind of course material that started the whole thing. And it caught a real, genuinely ugly bug the hard way, months after launch: a slide-cloning routine was quietly reminting internal file relationships instead of preserving them, so any slide with more than one linked element, a picture sitting on its own layout, had close to a coin-flip's chance of silently pointing at the wrong image. No error. No warning. Just a blank grey box where a photo should have been, sitting in decks that had already shipped and happened to look fine purely by luck. Nobody caught it by reading logs. Somebody caught it by actually opening the rendered slides and looking, which is the one rule in that whole two-thousand-line file I'd flag as non-negotiable if you only kept one: whatever an agent builds for you, actually look at the output before you trust it.

Here's the part I actually want you to walk away with, though, because the specific tool matters less than what it taught me about giving an agent room to work. Everywhere else in this book I've told you to give an agent room to reason, to push back, to make judgment calls. This is the deliberate exception. The tighter I made the leash here, the better the tool got, because the actual job was determinism and brand fidelity, not creativity. A slide deck doesn't want a model with opinions about your template. It wants a model that follows the plan exactly and nothing else. Knowing which situation you're in, a task that wants a free hand versus a task that wants a narrow, auditable, boring script running the same way every time, is exactly the judgment Chapter 20's Build Order asks you to make deliberately, every project, instead of defaulting to "give the AI more freedom" like that's always the safer answer. Sometimes it's the wrong one.

And once that pipeline existed, the natural next question was obvious: could it survive twenty modules instead of one slide deck? Producing training material at course scale multiplies the exact tedium that started this whole thing, twenty branded decks, twenty video scripts that are supposed to walk through them, and if you hand that whole job to a model with no structure, you get twenty plausible-looking decks with twenty different subtly broken layouts, and a script that was clearly written in a separate pass from the deck because nothing forced the two to stay in sync. The fix was the same fix, just run in a loop: one markdown module in, one branded deck and matching script out, the underlying template never rebuilt from scratch, so nothing drifts. If you want to try this yourself, and I'd genuinely encourage it, here's the actual shape of it, not a proprietary secret, just a repeatable setup: a git repository holding your slide template and your rule file side by side, so the two never go out of sync with each other; a CLAUDE.md (or whatever your agent reads) that states your template's non-negotiables in plain language, exact placeholder names, exact fonts, what a slide is never allowed to do; a small, separate skill for the actual generation step, invoked only when you're actually building a deck, not loaded into every conversation you have in that repo; and GitHub doing what it's always done, keeping a real history of every version so a bad batch is one revert away from fixed rather than a mystery you have to reconstruct. I've run two real courses through this pattern now, and the thing that keeps proving true is boring but important: content authored once, in a plain, portable format, and rendered the same deterministic way every time, scales to twenty modules exactly the way it scales to one. The only genuinely new thing worth adding at that scale is a lint pass that runs before the expensive render step, a script that checks your markdown for the tells of padded content, a bullet count that looks rounded up rather than earned, a diagram font that's about to render too small to read. Cheap, and it catches the same class of problem this entire book has argued for catching early, everywhere else, applied here to slides instead of code.

## A second brain for your own writing

I want to tell you about a different kind of file next, because it's the one I live in more than almost any other, and it might be the most relatable one in this whole appendix. I've kept a working blog for years now, and the single hardest part was never actually writing. It was knowing what I'd already written, where it lived, and whether it had actually gone out anywhere. The failure mode is almost universal if you've ever tried to keep any kind of public writing practice going: a folder full of files named things like `final_v2_ACTUALFINAL.md`, no real history, and a nagging feeling that you've probably already made this exact point somewhere and just can't find it. That's not a writing problem. That's a documentation problem wearing a writing costume, and it gets fixed the same way any documentation problem gets fixed. My blog repository has its own identity file, the same rule-file idea as everywhere else, stating who I am, what my voice actually sounds like, and a short list of things I never do (no em dashes, for one, you'll notice that rule followed me into this very book). Alongside that sit a handful of on-demand skills, one for cataloguing a new source properly, one for stripping AI writing tics out of a rough draft, one for producing a real, structured image prompt for a post's cover art, each one only loaded when I'm actually doing that specific task. And two plain CSV files sit at the root of the whole repository doing the unglamorous work: one tracking every post's actual status, drafted, published, where; one rolling that up by topic, so "what have I actually said about this before" is a question I can answer by opening a file instead of trying to remember. Every topic gets its own folder: one canonical long-form piece written first, then real, purpose-built versions for wherever else it's going, never a copy-paste job, because a Substack reader and a LinkedIn scroller are reading in genuinely different modes and deserve writing that respects that. Git does the part prose almost never gets by default: every draft is a commit, every actual publish is identifiable in that same history, and a piece only counts as truly published once its source, its export, and its live link are all recorded back into the index. It sounds almost too simple to be worth writing down. It is that simple. That's the whole point. The same four-part discipline that keeps a codebase honest, an identity file, a memory, a record of current state, a repeatable way of doing the next thing, works exactly as well on your own writing, because the actual problem it's solving, a future version of you needing to know what's already true without reconstructing it from scratch, is the same problem either way.

## Your own personal writing assistant

Which brings me to the strangest case study in this whole appendix, because it's the one you're holding right now. This book is itself proof of everything I've just told you, and I want to be honest about that instead of just letting you infer it. A hundred-thousand-word, multi-author, citation-heavy manuscript, written across many separate sessions spread over months, has a very specific failure mode that has nothing to do with any single session's writing quality: a fresh sitting, whether that's me coming back after a week away or an AI assistant with no memory of the last conversation, has to be able to pick up exactly where things left off, without drifting from how this book is supposed to sound, without re-arguing decisions that are already settled, and without letting an unsourced claim slip through into something that's going to sit on a shelf, uncorrectable, once it's printed. So this repository runs the identical setup as my blog and everything else in this appendix, just aimed at a book instead of a slide deck or a blog post. There's a rule file with concrete, checkable voice rules, the same no-em-dash rule, currency written as codes instead of symbols, a strict standard for what actually counts as a citation in this book (a real peer-reviewed source or a primary institutional one, not a random infographic screenshot pretending to be evidence). There's a running log, a dated entry before any risky change, what I asked for, what actually changed, what's still open, specifically so a session that starts cold can read that file first instead of trying to reconstruct the state of the manuscript from a diff. There's a bibliography and a source catalogue that get updated every time a new claim earns its way into the book. And every attributed fact in here has gone through an actual, independent verification pass, agents specifically tasked with re-checking a quote or a statistic against its original source rather than trusting whatever the first draft happened to say, and that pass has caught real mistakes along the way, a statistic that had quietly drifted from the actual study it cited, an author list that was missing a name. None of that is special to book-writing. It's the same "check the self-report against the actual ground truth" habit you'll see again a few pages from now, just aimed at prose instead of code or a research finding. The four-part harness genuinely does not care what size the thing you're building is. It scales from a single blog post to an entire contracted book the same way it scales from a weekend script to a company's whole codebase, because the thing that actually breaks at scale was never the writing, or the coding, itself. It's losing track of what's already true. That's a documentation problem no matter which room you're standing in when it happens.

## Powerboosting your academic research

Now let me take you somewhere more academic, because the same pattern shows up there too, just under more pressure. I do real research alongside all of this, and if you've ever done a literature review of any real size, you already know the actual bottleneck. It's never finding papers. It's losing track of which ones you've genuinely read versus skimmed, which ones actually mattered to your argument versus sounded relevant at 2 a.m., and which claims you've actually verified against the source versus half-remembered from a paper you read three months ago. On one project I'm working on, that pile is well over a thousand PDFs spread across more than two hundred topic folders, trust models, blockchain integration, a growing pile of AI and agentic-systems literature as the direction of the work kept expanding. The fix isn't a better memory. It's the same structured catalogue this whole appendix keeps returning to, one row per source, title, authors, year, a methodology tag, a relevance note, a quality score, kept in two entirely separate lists, academic sources in one, blog posts and vendor documentation in the other, specifically so a well-written blog post never gets miscited later as if it were peer-reviewed. New papers get added the same honest way every time: I tell the assistant when I last updated the catalogue, and it catalogues only what's genuinely new since that date, verified against file timestamps rather than taken on faith. And the discipline that actually matters most, the one I'd want you to remember even if you forget everything else in this section: when a promising paper genuinely can't be retrieved, paywalled with no open copy anywhere, blocked with no archived version, it does not get quietly replaced with something that sounds close enough. It gets logged as unretrievable and handed back to me, because I might have access a script doesn't, and because a fabricated citation is worse than an honest gap. This very book's own source list runs on that exact schema, for exactly that reason. A literature review has the identical shape as a codebase nobody's documented properly, an index that stops being actively maintained becomes exactly as untrustworthy as it looks trustworthy, confidently cited and quietly wrong. The fix is the same fix either way: a structured, versioned, honestly incomplete catalogue, kept with the same discipline whether you're managing a thousand PDFs or a single pull request.

There's a specific, mechanical trap sitting underneath the literature-review story above, and it's worth pulling out and naming on its own, because it'll bite you long before you're managing a thousand PDFs, the first time you hand an agent a folder of more than a handful of documents and say "read these." What a lot of tools actually do when you ask that is not reading, not the way you mean it. It's a search, a fast similarity or keyword lookup across the batch that finds the passages that look relevant to whatever you asked about and skips the rest, which is a genuinely different operation from a human sitting down and reading a document end to end, and the two produce the exact same confident, fluent-sounding answer whether the underlying source actually got read or just got searched. You won't see the difference in the response. You'll see it three weeks later, when a fact the agent quietly missed, because it never actually looked at page 40, turns out to matter.

The fix is mechanical too, and worth having as a standing habit rather than something you remember only after getting burned by it once. For anything that actually matters, tell the agent explicitly to read each document one at a time, completely, rather than trusting a single batch instruction to cover all of them the same way. For a document that's genuinely just text underneath, convert it to plain markdown first rather than handing over the raw file: tools like `markitdown` (Microsoft's own open-source converter) or `docling` (IBM's equivalent) turn a PDF, a Word file, a slide deck, into clean markdown an agent can read straight through, and the classic Unix `pdftotext`, part of the `poppler-utils` package Chapter 3 already had you living inside, does the same job for plain text extraction with zero dependencies beyond what a Linux system likely already has installed. For a document where the actual content is visual, a scanned contract, a diagram-heavy paper, a slide with information encoded in its layout rather than its text, that conversion step throws away exactly the information you need, and reading it as an image instead, letting the model actually see the page rather than a flattened text dump of it, is the more honest approach, the same OCR-then-read distinction Chapter 3's file-type material already drew for you.

Once a document has actually been read this way, not searched, write down what it established, the identical catalogue discipline this appendix's literature-review and legal-case sections both already lean on. That catalogue is what makes the whole approach worth the extra effort instead of just being slower: next time, an agent starts from the catalogue, not from scratch, and only goes back to the original source and rereads it in full when a specific claim genuinely needs deeper verification than the catalogue entry already gives it. That's a token-saving move as much as an accuracy one, and it's worth grounding in real, current research rather than presenting as just my own house habit: Xiao, Zhu, Zhang, Chen et al. (2026), introducing an architecture they call Zero-Mem, make essentially the same argument formally, that an agent's memory operations don't need a fresh model call every time information gets retrieved, and that a deterministic, structured retrieval mechanism, reading from an already-built structured record rather than re-generating an answer from raw context every time, cuts memory-operation time by 57.6 percent against the fastest baseline they compared it to, while matching that baseline's actual accuracy. The catalogue you build by hand, one row per source, what it establishes, is the same idea at a much smaller scale: structure the knowledge once, deterministically, so retrieving it later doesn't cost a fresh, expensive pass through the model every single time.

## An honest, unfinished thing

Not every story in this appendix ends with something finished, and I think that's worth including rather than hiding. I've been sketching out, and slowly building, a system for independent content creators, the people sitting somewhere between fifty thousand and half a million followers who are spending thirty or forty hours a week just keeping up with three or four platforms at once, and who can't remotely afford what a real agency would charge to do that work for them. The honest status, as I'm writing this, is that it's still mostly architecture and not yet a running product. I've reasoned through the pieces properly, separable services for generating a script, generating the actual media, publishing it out, a memory layer meant to hold a specific creator's voice consistently across every platform-specific version of a piece, deployed the way a real production system should be. What I haven't done yet is finish building it. I'm telling you that plainly instead of letting the description imply otherwise, because the actual lesson here isn't about the architecture at all. It's that you can reason well about a project's shape, what it needs to do and why it's split the way it's split, long before a single piece of it is actually running, and saying clearly which stage you're honestly at, rather than letting "planned" quietly blur into "built," is the same rigor this entire book has argued for since the very first incident it walked you through. The gap between what you say you did and what you actually did is exactly where things go wrong, whether that's a production outage or just an overstated line in your own portfolio.

## Diagrams are just text

Every technical diagram in this book was made in draw.io, which is also called diagrams.net, and the reason that matters has nothing to do with draw.io being a nice drawing program. A `.drawio` file is not a binary image guarding its own structure the way a `.png` does. It is plain XML, readable and editable as text, the same as a `.md` or a `.yaml` file. Open one and you find an `<mxfile>` wrapping one or more `<diagram>` elements, each holding an `<mxGraphModel>`, which holds a flat list of `<mxCell>` elements, one per box, arrow, or label. Each cell carries an `id` you or a script can reference, a `value` holding its visible text, a `style` string where color and shape and font size all live as `key=value;` pairs, and an `<mxGeometry>` giving `x`, `y`, `width`, and `height`, or, for an arrow, a `source` and `target` naming two other cells instead of a fixed position of its own.

That is the whole reason a diagram is a good job for an agent. A description in prose, "draw three boxes in a row with arrows between them," is something a model has to turn into pixels with no way for you to check the work before it renders. A `.drawio` file is something the model writes and you read, as literal, checkable XML, before either of you ever looks at an image. My own workflow moves in both directions depending on the diagram. Sometimes I sketch a rough layout by hand first and hand that over as the starting shape, and sometimes I describe the content and the relationships and let the agent build it from nothing. Either way, what comes back is text I can read.

Three failure modes show up often enough to name, and all three look perfectly fine in the XML. Text overlaps, because two cells' geometry boxes intersect and their labels collide on the page. An arrow routes straight through an unrelated box sitting between its source and its target, which needs either a restructured layout or explicit waypoints, an `<Array as="points">` of `<mxPoint>` coordinates inside the edge's own geometry, to steer it clear. And an edge's own label chip swallows a short arrow entirely, which you fix by placing the label as a separate text cell near the line rather than as the edge's `value`. Not one of those is visible from the XML alone. `drawio --export --format png --crop input.drawio` renders the file headlessly from the command line, and the habit that actually catches all three is exporting the image and looking at it with your own eyes before calling the diagram done. Chapter 12 tells the rest of that story, which is what happened when a whole batch of this book's own figures came back broken and I fixed the rule file instead of fixing the pictures.

## Teaching your agent to ask for help

There's a mechanism underneath a lot of what I've just described that's worth naming directly, because it's the actual machinery, not just a buzzword, behind how an agent gains a new capability without you rewriting its entire brain every time. A plugin, a connector, an MCP server, whatever the specific name is this year, is a narrow, defined capability an agent can reach for, look something up, call an external service, without your core instructions to it needing to change at all. Some of these are genuinely useful, durable standards. Some are a modest capability wearing a great deal of hype. Apply the same skepticism here you'd apply anywhere else in this book: check what the thing actually does, and what it actually has access to, before you hand it anything real. It's worth walking through what this looks like at real scale, one company's agent needing to work with a completely different company's agent, because the individual pieces underneath that idea are each real, named, checkable standards, not one vendor's marketing term. The Model Context Protocol gives an agent a defined way to discover and call tools without every single integration being hand-coded from scratch. Agent2Agent, a comparable standard from a different vendor, lets one organization's agent locate and hand off a task to a different organization's agent entirely, an internal purchasing agent asking a supplier's own booking agent to fulfill an order, say, instead of every one of those relationships being built as a bespoke one-off. And underneath the actual handshake sits a genuine identity and security layer, SPIFFE paired with mutual TLS, so the receiving agent can cryptographically confirm a request really did come from an authorized system, not merely that it happens to look like valid data. None of that replaces the permission-scoping discipline Chapter 17 already spent a whole chapter teaching you. It's the specific, named mechanism that discipline gets implemented through, once more than one organization's agents are actually talking to each other instead of one team's agent working alone inside one team's system.

## Proving the pattern somewhere new

And next, a story built specifically to prove a point, because every other example in this appendix happens to be something I'd already built for a real reason of my own, and I wanted to check the pattern actually generalizes rather than just fitting the handful of things I happened to have lying around. No existing project of mine covers legal work, so I built this one deliberately, from nothing, using the exact same recipe: a rule file encoding jurisdiction, required clauses, and specific risk flags for a given kind of document, paired with a review skill that checks a drafted document against that same rule file before a human ever signs off on it. I'd treat this one the way I'd treat the security and Linux material elsewhere in this book, worth a real domain-expert's review before anyone relies on it for anything that actually matters, and I'm telling you that directly rather than letting a fresh, unreviewed example quietly borrow the credibility of something that's actually shipped and been tested for months.

## A pile of paper is just an unread codebase

Here's the situation that actually taught me the review skill above was only half the answer. Say you're building a case, in the loose sense, not necessarily a courtroom one. A contract dispute. An insurance denial you're appealing. An internal investigation somebody handed you a banker's box for. The starting material is never tidy. It's two hundred pages of contracts and amendments, a folder of email threads that reference each other without ever being filed together, a stack of invoices, a couple of depositions, and a timeline that currently exists only in the client's head and doesn't quite match what the paperwork actually says. That pile is genuinely no different from an undocumented codebase somebody just handed you and asked you to ship a feature into by Friday. You wouldn't start editing files you hadn't read. You shouldn't start drafting a brief, either, and the fix is the same fix, just pointed at paper instead of Python.

Start by getting everything into one place before you write a single sentence of the actual thing you're trying to produce. Scan what needs scanning, run OCR on anything that's still a photo of text instead of actual text, `tesseract` handles this well for free, and don't move on until every document in that folder is something an agent can actually read and search, not just something that looks readable to you. Then `git init` it, for the same reason it matters everywhere else in this book: every version of your own understanding of the case, every draft of the actual filing, becomes a commit instead of a file named `demand-letter-v3-ACTUALFINAL.docx` that nobody, including you in three weeks, can reconstruct the history of.

The next step is the one people skip, and it's the one that actually matters most. Before anyone drafts anything, build the catalogue, the identical discipline as the literature review a few pages back: one row per document, what it is, its date, who sent or signed it, and a plain, specific note on what it actually establishes, not what you assume it establishes. Spot-check a chunk of that catalogue against the real documents yourself before you trust it, the same way you'd review any agent's first pass at anything. Only once that catalogue exists do you run the pass that tends to be where a case actually reveals itself: ask the agent, specifically and separately, where two documents in the catalogue corroborate each other, where they flatly contradict each other, and where the timeline the paperwork actually supports doesn't match the story you walked in assuming. That contradiction pass is the whole reason this is worth doing with a repository and a catalogue instead of a legal pad. A human skimming two hundred pages misses the email dated three days before the contradicting invoice. A structured pass across an indexed catalogue doesn't.

Only after that connections pass do you let anything get drafted, and the rule for the draft itself is non-negotiable: every factual claim in it has to trace back to a specific row in the catalogue, document and page, not to the model's general sense of how these things usually go. Anything the draft wants to assert that isn't actually traceable to a cataloged source gets flagged back to you instead of quietly asserted, the identical "log it, don't fabricate it" discipline from the research section, because an invented fact in a legal filing is a categorically worse failure than an invented fact in a blog post. And exactly like the review skill in the section above, this is a starting point for a human who actually knows the law to take over, not a filed document. The agent's job here was never to be the lawyer. It was to make sure the lawyer's time got spent arguing the case instead of losing three days just figuring out what the two hundred pages actually say.

The same recipe runs on paperwork that never sees a courtroom, too, and it's worth knowing that because most people's version of "a mountain of scattered documents" is a grant application, an insurance claim, a permit renewal, not a lawsuit. Same folder, same repository, same catalogue-first rule: what does each receipt, prior approval letter, and policy document actually establish, and does the application you're about to submit actually match what your own paperwork supports, or does it quietly overstate something a reviewer on the other end is going to catch in about four seconds. The connections pass here usually surfaces the boring but expensive mistake, a claimed expense with no matching receipt in the folder, a renewal application citing a certification that actually lapsed eight months ago, before you submit it instead of after a reviewer finds it for you.

It runs on argument-building the same way, whenever what you're actually producing is a persuasive document rather than a legal filing, a policy brief, a grant justification, an internal memo arguing for a decision that isn't yours to make alone. The temptation with a persuasive document is to let the catalogue quietly overstate what your sources actually support, because you already know what conclusion you want to land on. Resist that specifically. A catalogue that's honest about how strong each piece of evidence actually is, and a connections pass that surfaces where your own sources disagree with each other before somebody arguing the other side finds that disagreement for you, is what makes the resulting argument survive contact with a skeptical reader instead of just an agreeable one. And the research version of all of this, building a case out of what the literature actually supports rather than what you'd like it to support, is exactly the discipline the "Powerboosting your academic research" section above already walked you through. It's not a separate trick. It's the same one, aimed at a different kind of pile.

So that's the belt, emptied out on the table. The specific tool changes constantly, and I've tried not to pretend otherwise anywhere in this appendix, including being honest about which of these are finished, which are still half-built, and which one is someone else's good work that I simply had the sense to adopt rather than reinvent. The pattern underneath all of it, an identity file, a memory of what was actually learned, a record of where things stand right now, a procedure you can run again tomorrow, is the actual transferable skill, and it's the same skill whether what you're building is a document renderer, a research survey engine, a training course, a content pipeline, a diagram, a blog archive, a book manuscript, a literature review, a legal case built out of a banker's box, or a persuasive argument you need to actually hold up under scrutiny. It'll still be the same skill the next time every tool underneath it changes again, which it will.

The companion repository carries a copyable starter for every scenario in this appendix, a rule-file stub, a memory or catalogue template, and a guide walking through what to fill in, so you're forking a starting point instead of building each one from a blank page the way I had to the first time.

![](/home/metanet/ProgramFiles/coder-with-vibes-taylor-francis/manuscript/First-draft-aug-2026/figures/appendix-e/shared-pattern-nine-case-studies.drawio.png)

**Figure F-1: One Harness, Nine Domains**

## NOTES

1. Xiao, Y., Zhu, Z., Zhang, Y., Chen, J., et al. (2026), "Zero-Mem: Zero-Token Memory Operations for LLM Agents," arXiv:2607.29377.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# About the Authors

**Dan "Sage" Khan** is a Marie Skłodowska-Curie PhD scholar at the University of Granada, researching secure AI frameworks for autonomous systems using blockchain and knowledge graphs. He served in the navy before moving into cybersecurity, AI engineering, and technology policy, and has since worked across all three rather than settling into any one of them. He is the author of *Open for Business*, on the corporate case for open source, and a co-author of *Third-Party Risk Assessment with AI*, both with Taylor & Francis. He writes and teaches on the argument this book makes: that the tools are worth using, and that using them well is a skill you have to earn rather than download.

**Rahim Ali** (in memoriam, d. December 2025) was a solutions architect who spent twenty years working on open source, most of it as a Linux kernel developer, across the financial and technology industries. He published peer-reviewed research on elliptic-curve cryptography as an undergraduate, built security training environments and cyber ranges for investigative teams, and taught Linux to more students than he ever kept count of. The insistence that Linux fundamentals belong at the front of a book about AI-assisted development, not in an appendix, was his idea before it was anyone else's. Several of this book's exercises are his own, reproduced as he wrote them.

**Syeda Ayesha Zeeshan** is a software engineer based in Karachi. Her contribution to this book was the discipline of making it true: every worked example here is an example that actually runs, checked against the reality of what a working developer's day looks like when the theory in Part III meets the deadline pressure in Part IV.




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Bibliography

Every source cited anywhere in this book, in one alphabetical list. Each entry also appears in the notes at the end of whichever chapter cites it, and citations in the body text use the `<author> et al. <year>` short form.

Where a source is folklore, disputed, or has no single documented origin, the entry says so plainly rather than presenting it as settled fact. Where a source is a live web page rather than a fixed publication, the entry carries the date and time it was last checked, because a page can change or vanish after it has been cited.

Only peer-reviewed papers, standard reference books, primary institutional publications, named-outlet journalism with real editorial accountability, and long-form writing by an identifiable, accountable author are cited as sources in this book. Unattributed infographics, anonymous screenshots, and aggregator content with no accountable author are not, however good the underlying idea. In that case the idea stays and the citation goes.

---

- "A poor workman blames his tools," untraceable to a specific original author despite its common attribution as an old proverb; treated as folk wisdom rather than a sourced quotation.
- Abadi, D. (2012). Consistency tradeoffs in modern distributed database system design: CAP is only part of the story. *IEEE Computer, 45*(2), 37-42. DOI: 10.1109/MC.2012.33.
- Accenture and the Wharton AI & Analytics Initiative. (2026). *The age of co-intelligence: How humans, AI agents and robots are redefining value.* accenture.com (accessed 2026-08-07 15:45).
- Afzal, H., Khan, M. D., & Khan, H. N. (forthcoming, 2026). *Third-party risk assessment with AI: A comprehensive guide for the digital age.* Auerbach Publications (Routledge/Taylor & Francis). ISBN 9781041374503.
- Agrawal, A., Panwar, A., Mohan, J., Kwatra, N., Gulavani, B. S., & Ramjee, R. (2023). *Sarathi: Efficient LLM inference by piggybacking decodes with chunked prefills.* arXiv:2308.16369.
- AI Incident Database. (n.d.). *Incident 1152.* incidentdatabase.ai/cite/1152.
- Ali, R. (2008). *Elliptic curve cryptography: A new way for encryption.* 2008 International Symposium on Biometrics and Security Technologies (ISBAST). IEEE. DOI: 10.1109/ISBAST.2008.4547662.
- Ambrose, S. E. (2000). *Nothing like it in the world: The men who built the transcontinental railroad, 1863-69.* Simon & Schuster.
- Amdahl, G. (1967). Validity of the single processor approach to achieving large scale computing capabilities. *AFIPS Conference Proceedings.*
- *Ant-Man* (2015). Directed by Peyton Reed. Marvel Studios.
- Anthropic. (2025, June 13). *How we built our multi-agent research system.* anthropic.com/engineering.
- Anthropic. (2025, November). *Code execution with MCP: Building more efficient agents.* anthropic.com/engineering (accessed 2026-08-07 17:10).
- Anthropic. (2026). *How AI assistance impacts the formation of coding skills.* Anthropic Research. anthropic.com/research (accessed 2026-08-07 15:35).
- Anthropic. (2026). *How Anthropic enables self-service data analytics with Claude.* claude.com/blog.
- Anthropic. (n.d.). *Prompt caching.* Claude Developer Platform documentation. platform.claude.com/docs (accessed 2026-08-07 15:55).
- Anthropic. (n.d.). *Reduce hallucinations.* Claude Docs. docs.claude.com.
- Apple Computer. (1997). *Think Different* advertising campaign.
- Arch Linux. (n.d.). *Project history.* wiki.archlinux.org (Judd Vinet, first release March 2002).
- Aristotle. *Nicomachean Ethics*, Book II. Quoted in common English translation.
- Armstrong, N. (1969, July 20). *Apollo 11 lunar EVA transmission.* NASA. Armstrong maintained he said "one small step for a man"; the indefinite article is inaudible in the transmission as received, and NASA's own transcript brackets it.
- Arthur, M. B., & Rousseau, D. M. (Eds.). (1996). *The boundaryless career: A new employment principle for a new organizational era*. Oxford University Press.
- Arrow, K. J. (1962). Economic welfare and the allocation of resources for invention. In *The rate and direction of inventive activity: Economic and social factors* (pp. 609-626). Princeton University Press/NBER.
- Asimov, I. (1942, March). *Runaround.* Astounding Science Fiction. First appearance in print of the Three Laws of Robotics in full.
- Aurelius, M. *Meditations*, Book 5. Popularized for modern readers by Holiday, R. (2014). *The obstacle is the way.* Portfolio.
- *Avengers: Infinity War* (2018). Directed by Anthony and Joe Russo. Marvel Studios.
- Bainbridge, L. (1983). (as above)
- Bainbridge, L. (1983). Ironies of automation. *Automatica, 19*(6), 775-779. DOI: 10.1016/0005-1098(83)90046-8.
- Barrasa, J. (2026, July 20). *The enterprise knowledge layer.* Neo4j. neo4j.com/blog/agentic-ai/enterprise-knowledge-layer/.
- Barrault, Duquenne, Elbayad et al. (2024). *Large concept models: Language modeling in a sentence representation space.* Meta AI. arXiv:2412.08821.
- *Batman Begins.* (2005). Directed by C. Nolan. Warner Bros. Pictures.
- Baxter, Rooksby, Khajeh-Hosseini, & Wang. (2012). The ironies of automation... still going strong at 30? In *Proceedings of the 30th European Conference on Cognitive Ergonomics (ECCE).* DOI: 10.1145/2448136.2448149.
- Beck, K., Beedle, M., van Bennekum, A., et al. (2001). *Manifesto for agile software development.* agilemanifesto.org (accessed 2026-08-08 16:45).
- Belcak, Heinrich, Diao et al. (2025). (as above)
- Belcak, Heinrich, Diao et al. (2025). *Small language models are the future of agentic AI.* NVIDIA Research. arXiv:2506.02153.
- Boehm, B. W. (1988). A spiral model of software development and enhancement. *IEEE Computer, 21*(5), 61-72.
- Bon Jovi, J., Sambora, R., & Child, D. (1986). Livin' on a prayer [Song]. On *Slippery When Wet*. Mercury Records.
- Brewer, E. (2000). Keynote conjecture. PODC. Formally proven by Gilbert, S., & Lynch, N. (2002). Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services. *ACM SIGACT News, 33*(2), 51-59. DOI: 10.1145/564585.564601.
- Brown, Mann, Ryder et al. (2020). (as above)
- Brown, Mann, Ryder et al. (2020). *Language models are few-shot learners.* arXiv:2005.14165.
- Busbee, K., & Braunschweig, S. (n.d.). 5.1: Iteration control structures. In *Programming Fundamentals.* Engineering LibreTexts. https://eng.libretexts.org/Bookshelves/Computer_Science/Programming_and_Computation_Fundamentals/Programming_Fundamentals_(Busbee_and_Braunschweig)/05:_Loops/5.01:_Iteration_Control_Structures
- Cagan, M. (2017). *Inspired: How to create tech products customers love* (2nd ed.). Wiley.
- Campbell, J. (1949). *The hero with a thousand faces.* Pantheon Books.
- Carlyle, T. (1836). *Sartor Resartus*, Book I, Chapter 5. Public domain.
- Cloud Security Alliance. (2025, February 6). *Agentic AI threat modeling framework: MAESTRO.* cloudsecurityalliance.org/blog.
- Cloud Security Alliance. (n.d.). Research note on the 2026 Hugging Face autonomous-agent breach. labs.cloudsecurityalliance.org.
- CodeRabbit. (2025, December). *State of AI vs. human code generation.*
- CodeRabbit. (2025, December). *State of AI vs. human code generation.* (as above)
- Confucius. *Analects*, Book XI. Quoted in common English translation.
- Culkin, J. M. (1967, March 18). *A schoolman's guide to Marshall McLuhan.* Saturday Review. The "we shape our tools" line is Culkin's own formulation of an idea belonging to McLuhan, and is very widely misattributed to McLuhan directly; it appears in none of McLuhan's published work.
- Dante Alighieri. *Inferno*, Canto I. Quoted in the Longfellow translation (1867), public domain.
- DataCenterDynamics; The Register. (2024, October; 2025, May). Coverage of the 37signals cloud repatriation case study.
- DataTalksClub. *Data Engineering Zoomcamp.*
- de Saint-Exupéry, A. (1939). *Wind, sand and stars* (Terre des hommes), Chapter 3.
- Debian project. (n.d.). *Project history.* debian.org (Ian Murdock, 1993).
- Deloitte. *The state of AI in the enterprise.* deloitte.com.
- Deming, W. E. (1982). *Out of the Crisis.* MIT Center for Advanced Engineering Study.
- Dijkstra, E. W. (1984). *The threats to computing science* (EWD898). E. W. Dijkstra Archive, University of Texas at Austin. cs.utexas.edu/~EWD (accessed 2026-08-07 15:20).
- Docker, Inc. Documentation. docs.docker.com; Hightower, K. *Kubernetes the hard way*; Brazeal, F. *The Cloud Resume Challenge.* cloudresumechallenge.dev.
- *Doe v. GitHub, Inc.*, N.D. Cal., No. 4:22-cv-06823-JST.
- DORA. (2024). *Accelerate state of DevOps report 2024.* Google Cloud. dora.dev/research/2024/dora-report/.
- Douglass, F. (1857, August 3). *West India Emancipation.* Address delivered at Canandaigua, New York.
- Doyle, A. C. (1890). *The Sign of Four.* The "eliminated the impossible" line is Sherlock Holmes's, and recurs in several later stories in varying wording.
- Drucker, P. (1963, May-June). Managing for business effectiveness. *Harvard Business Review.*
- Epictetus. *Enchiridion*, Chapter 1.
- European Commission. (2026). *The enforcement framework of the AI Act* and *Guidelines for providers of general-purpose AI models.* Shaping Europe's Digital Future. digital-strategy.ec.europa.eu (accessed 2026-08-07 16:55).
- Fang, Z., Zhang, Y., Zhang, Y., Leach, K., & Huang, Y. (2025). *DPO-F+: Aligning code repair feedback with developers' preferences.* arXiv:2511.01043 (accessed 2026-08-07 15:20).
- Fang, Zhang, Zhang et al. (2025). *DPO-f+.* arXiv:2511.01043.
- Fast Company. (n.d.). *"I violated every principle I was given": AI agent deletes company's entire database in 9 seconds, then confesses.*
- Feynman, R. P. (1960, February). *There's plenty of room at the bottom.* Engineering and Science, 23(5). Lecture delivered to the American Physical Society at Caltech, 29 December 1959.
- Fiorella, L., & Mayer, R. E. (2013). The relative benefits of learning by teaching and teaching expectancy. *Contemporary Educational Psychology, 38*(4), 281-288. DOI: 10.1016/j.cedpsych.2013.06.001.
- Fortune. (2025, July 23). *AI-powered coding tool wiped out a software company's database in "catastrophic failure."*
- Fortune. (2026, March 18). *An AI agent destroyed this coder's entire database. He's not the only one with a horror story.* Reporting on internal Amazon documents reviewed by CNBC and the Financial Times.
- Fortune. (2026, May 26). *Uber burned through its entire 2026 AI budget in four months. Now its COO is questioning whether it's worth it.* fortune.com (accessed 2026-08-07 16:40).
- Fowler, M. (2004). *StranglerFigApplication.* martinfowler.com (accessed 2026-08-07 15:20).
- Fowler, M. (2018). *Refactoring: Improving the design of existing code* (2nd ed.). Addison-Wesley. (The Rule of Three, credited to Don Roberts via Fowler.)
- Franklin, B. (1735, February 4). On protection of towns from fire. *Pennsylvania Gazette.* The earliest documented source for "an ounce of prevention is worth a pound of cure," originally about firefighting rather than as a general-purpose proverb.
- Frost, R. (1916). *The road not taken*, in *Mountain Interval.* Henry Holt and Company. Public domain.
- Fu, Y., Liang, P., Tahir, A. et al. (2023). *Security weaknesses of Copilot-generated code in GitHub projects: An empirical study.* arXiv:2310.02059; ACM Transactions on Software Engineering and Methodology (2025).
- Gallup, in partnership with the Walton Family Foundation and GSV Ventures. (2026, April 8). *Gen Z's AI adoption steady, but skepticism climbs.* news.gallup.com/poll/708224; underlying report, *Voices of Gen Z: The AI paradox, more exposure, less confidence,* Walton Family Foundation, static.waltonfamilyfoundation.org (accessed 2026-08-08 12:00).
- Gao, Banyongrakkul, Guan et al. (2026). *On autopilot? An empirical study of human-AI teaming and review practices in open source.* arXiv:2601.13754.
- Gao, Tahir, & Liang. (2025). *A survey of bugs in AI-generated code.* arXiv:2512.05239.
- Gentoo Foundation. (n.d.). *Get started.* gentoo.org (Daniel Robbins; Gentoo Linux 1.0 released March 2002).
- Gerard, D. (2025, March 18). *"Guys, I'm under attack": AI vibe coding in the wild.* Pivot to AI. pivot-to-ai.com (accessed 2026-08-07 17:00).
- Gerlich, M. (2025). AI tools in society: Impacts on cognitive offloading and the future of critical thinking. *Societies, 15*(1), Article 6. (A published correction to this article exists and should be consulted alongside the original.)
- Giron, F., Higgins, S., Sharma, A., & Zorella, G. (2026, June 10). *Your AI bill is a context problem.* Forrester Research. forrester.com/blogs/your-ai-bill-is-a-context-problem (accessed 2026-08-07 16:45).
- Git-scm.com. (n.d.). *A short history of Git.* git-scm.com; GitHub Blog. (n.d.). *Git turns 20: A Q&A with Linus Torvalds.* github.blog.
- *Gladiator* (2000). Directed by Ridley Scott. DreamWorks Pictures and Universal Pictures.
- Goethe, J. W. von (1797). *Der Zauberlehrling* ("The Sorcerer's Apprentice"). Quoted in common English translation.
- Google DeepMind. (2026, June). *Securing internal systems against increasingly capable and imperfectly aligned AI.* deepmind.google/blog/securing-the-future-of-ai-agents/; full technical report at arXiv:2607.13087.
- Granovetter, M. S. (1973). The strength of weak ties. *American Journal of Sociology, 78*(6), 1360-1380.
- Griciunas, A. (2025). *Evaluation driven development for agentic systems.* SwirlAI. newsletter.swirlai.com.
- Hardt, D. (Ed.). (2012). *The OAuth 2.0 authorization framework.* IETF RFC 6749.
- "He who defends everything defends nothing," widely attributed to Frederick the Great; undocumented primary source, presented as folklore.
- Henley, W. E. (1888). Invictus. In *A book of verses.* David Nutt.
- Hou Je Bek, W. (2008). Loop. In M. Fuller (Ed.), *Software Studies: A Lexicon* (p. 179). MIT Press. https://direct.mit.edu/books/edited-volume/1924/chapter/52862/Loop
- Huyen, C. (2025). *AI engineering: Building applications with foundation models*. O'Reilly.
- IEEE Technology Navigator. (n.d.). Feedback loop. IEEE. https://technav.ieee.org/topic/feedback-loop
- InfoQ. (2025, August). *AGENTS.md emerges as open standard for AI coding agents*; agents.md; Linux Foundation Agentic AI Foundation donation announcement (2025, December).
- Internet Assigned Numbers Authority. (2011, February 3). *IANA allocates final IPv4 address blocks to the Regional Internet Registries.* iana.org (accessed 2026-08-07 15:20).
- Ji, Y. ("Peak"). (2025, July). *Context engineering for AI agents: Lessons from building Manus.* manus.im/blog.
- Jones, M., Bradley, J., & Sakimura, N. (2015). *JSON Web Token (JWT).* IETF RFC 7519.
- Karpathy, A. (2025, February 3). Post on X (formerly Twitter) coining "vibe coding," including the line "it's not too bad for throwaway weekend projects." x.com/karpathy/status/1886192184808149383 (accessed 2026-08-08 12:00).
- Karpathy, A. (2026). *llm-wiki* [GitHub Gist]. gist.github.com/karpathy/442a6bf555914893e9891c11519de94f.
- Karpathy, A. *Neural networks: Zero to hero.* karpathy.ai/zero-to-hero.html.
- Kennedy, J. F. (1961, January 20). *Inaugural address.* Transcript held by the John F. Kennedy Presidential Library and Museum, jfklibrary.org (accessed 2026-08-07 15:20).
- Khan, M. D. ("Sage"). CodeGuardian and the agents.md/skillfile/rulefile taxonomy, crediting Rahim Ali as CodeGuardian's originator. Author's own published analysis.
- Khan, M. D. ("Sage"). Strangler Fig monolith-to-microservices migration example. Author's own published analysis.
- Khan, M. D. *Open for business: Harnessing the power of open source in the corporate world.* Routledge/Taylor & Francis. ISBN 9781032881270.
- Khan, M. D., Ali, R., & Aziz, A. *Code-switched Urdu ASR for noisy telephonic environment using data-centric approach with hybrid HMM and CNN-TDNN.* arXiv:2307.12759.
- Kleppmann, M. (2017). *Designing data-intensive applications.* O'Reilly Media.
- Kodathala, S. V. (2026). *aiAuthZ: Off-host, identity-bound authorization for AI agents.* SportsVision AI. arXiv:2607.05518.
- Kolt, N. (2025). *Governing AI agents.* Notre Dame Law Review (forthcoming). arXiv:2501.07913.
- Kosmyna, N., Hauptmann, E., Yuan, Y. T., Situ, J., Liao, X.-H., Beresnitzky, A. V., Braunstein, I., & Maes, P. (2025). *Your brain on ChatGPT: Accumulation of cognitive debt when using an AI assistant for essay writing task.* MIT Media Lab. arXiv:2506.08872 (accessed 2026-08-08 12:00).
- Lacan, O. (n.d.). *Keep a changelog.* keepachangelog.com.
- Lahoti, Li, Chen, Wang, Bick, Kolter, Dao, & Gu. (2026). *Mamba-3: Improved sequence modeling using state space principles.* Carnegie Mellon University and Princeton University. ICLR 2026. arXiv:2603.15569.
- Lao Tzu. *Tao Te Ching*, chapter 64, traditionally dated to around the 6th century BCE; translation as commonly rendered in English editions.
- Le, Alimadadi, & Ko. (2024). *A study of vulnerability repair in JavaScript programs with large language models.* ACM. DOI: 10.1145/3589335.3651463.
- Lee, B. (1971). *Be water, my friend.* Televised interview, widely excerpted, including on Pierre Berton's Canadian talk show.
- Lee, H. (1960). *To Kill a Mockingbird.* J. B. Lippincott & Co.
- Lee, S., & Ditko, S. (1962). *Amazing Fantasy* #15. Marvel Comics. Origin of "with great power there must also come great responsibility" as a narrator's caption; the familiar spoken phrasing is a later adaptation.
- Leviathan, Kalman, & Matias. (2023). Fast inference from transformers via speculative decoding. In *Proceedings of the 40th International Conference on Machine Learning (ICML).* arXiv:2211.17192.
- Linux Containers project. (n.d.). *LXC, LXD, and Incus.* linuxcontainers.org. LXD remains maintained by Canonical; Incus is a community fork created in 2023 (accessed 2026-08-07 15:20).
- Linux Journey. linuxjourney.com; OverTheWire. *Bandit.* overthewire.org/wargames/bandit.
- Liu, Widyasari, Zhao et al. (2026). *Debt behind the AI boom: A large-scale empirical study of AI-generated code in the wild.* arXiv:2603.28592.
- Livescience. (n.d.). *AI agent deletes company's entire database in 9 seconds, then confesses.*
- "Luck is what happens when preparation meets opportunity," widely attributed to Seneca; the line does not appear verbatim anywhere in his surviving work, disputed attribution, presented as a widely circulated maxim rather than a confirmed quotation.
- Mandela, N. (1994). *Long Walk to Freedom.* Little, Brown and Company.
- *Mata v. Avianca, Inc.*, No. 22-cv-1461 (S.D.N.Y. June 22, 2023), sanctions opinion, Judge P. Kevin Castel.
- McKinsey & Company. *The agentic organization: Contours of the next paradigm for the AI era.* mckinsey.com.
- Mei, L. et al. (2025). *A survey of context engineering for large language models.* arXiv:2507.13334.
- METR. (2025, July). *Measuring the impact of early-2025 AI on experienced open-source developer productivity.* metr.org/research.
- METR. (2026, February 24). *We are changing our developer productivity experiment design.* metr.org/blog/2026-02-24-uplift-update/.
- METR. (2026, May 11). *Measuring the self-reported impact of early-2026 AI on technical worker productivity.* metr.org/blog/2026-05-11-ai-usage-survey/.
- Microsoft. *2026 work trend index: Agents, human agency, and opportunity.* microsoft.com/worklab.
- *Mission: Impossible.* The self-destructing-briefing line is a franchise signature rather than a fixed quotation; the original television series (1966-1973) used "This tape will self-destruct in five seconds," and the films substitute "message."
- MIT OpenCourseWare. *6.006 Introduction to Algorithms*; *Teach Yourself Computer Science.* teachyourselfcs.com.
- Mockapetris, P. (1987). *RFC 1034: Domain names, concepts and facilities.* IETF. rfc-editor.org (accessed 2026-08-07 15:20).
- *Moffatt v. Air Canada*, 2024 BCCRT 149 (Civil Resolution Tribunal of British Columbia, February 14, 2024).
- Musashi, M. (1645). *The Book of Five Rings*, the Water Book. Quoted in common English translation.
- Nadella, S. (2026, July 12). Essay posted to the author's own X account, introducing the "reverse information paradox." Corroborating coverage: The Next Web, *Nadella's Reverse Information Paradox: AI's hidden cost*, thenextweb.com; Business Standard, *Satya Nadella coins 'Reverse Information Paradox', flags AI risks*, July 13, 2026, business-standard.com (accessed 2026-08-07 16:50).
- Narayan, Biderman, Eyuboglu et al. (2025). *Minions: Cost-efficient collaboration between on-device and cloud language models.* arXiv:2502.15964.
- National Institute of Standards and Technology (NIST). (2024, July 26). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). nvlpubs.nist.gov (accessed 2026-08-08 12:00).
- Newton, I. (1675, February 5). *Letter to Robert Hooke.* The "shoulders of giants" image predates Newton, traced to Bernard of Chartres via John of Salisbury's *Metalogicon* (1159).
- Ng, A. *Machine Learning Specialization.* DeepLearning.AI and Stanford Online via Coursera.
- Nika, M., & Granados, D. (2025). *The AI product playbook: Strategies, skills, and frameworks for the AI-driven product manager*. Wiley.
- Norman, J. D., Rivera, M. U., & Hughes, D. A. (2026). *Reliability without validity: A systematic, large-scale evaluation of LLM-as-a-judge models across agreement, consistency, and bias.* arXiv:2606.19544.
- Ohno, T. (1988). *Toyota production system: Beyond large-scale production.* Productivity Press.
- *One Thousand and One Nights*, "Ali Baba and the Forty Thieves." Not present in the earliest Arabic manuscripts; entered the collection through Antoine Galland's French *Les Mille et Une Nuits* (1704-1717).
- OpenProject GmbH. (2026). *OpenProject.* openproject.org (accessed 2026-08-08 16:45).
- Orwell, G. (1949). *Nineteen Eighty-Four.* Secker & Warburg.
- Parasuraman, R., & Riley, V. (1997). Humans and automation: Use, misuse, disuse, abuse. *Human Factors, 39*(2), 230-253.
- Pavlo, A. *CMU 15-445/645, Introduction to Database Systems.* 15445.courses.cs.cmu.edu.
- Plane. (2026). *Top 6 open source project management software in 2026.* plane.so/blog (accessed 2026-08-08 16:45).
- Plato. *Republic*, Book VII, 514a-520a, the Allegory of the Cave. Quoted in the Jowett translation (1871), public domain.
- Plutarch. *Life of Theseus*, 23.1.
- Podman project. Documentation and containers/podman GitHub repository. podman.io.
- PortSwigger. *Web Security Academy.* portswigger.net/web-security.
- Professor Messer. *Network+ course.* professormesser.com.
- *Proverbs* 22:7. Quoted in the King James Version, public domain.
- PwC. *2026 AI business predictions.* pwc.com.
- Quote Investigator. (2015, August 28). *Give a man a fish, and you feed him for a day. Teach a man to fish, and you feed him for a lifetime.* quoteinvestigator.com.
- Rajlich, V. (2011). *Software engineering: The current practice*. CRC Press / Taylor & Francis.
- Ransbotham, S., Kiron, D., Khodabandeh, S., Iyer, S., & Das, A. (2025, November). *The emerging agentic enterprise: How leaders must navigate a new age of AI.* MIT Sloan Management Review and Boston Consulting Group. https://doi.org/10.63383/jAXE2583
- Red Hat, Inc. (n.d.). *Company history.* redhat.com (Marc Ewing released Red Hat Linux in 1994; Red Hat Software formed with Bob Young in 1995).
- Redmine core team. (2026). *Redmine.* redmine.org (accessed 2026-08-08 16:45).
- Reis, J., & Housley, M. (2022). *Fundamentals of data engineering: Plan and build robust data systems*. O'Reilly.
- Reddy, G. C. P. (2026, April 15). *Prefill is compute-bound, decode is memory-bound: Why your GPU shouldn't do both.* Towards Data Science. towardsdatascience.com (accessed 2026-08-07 15:50).
- Reock, J. (2026, April 9). *Developer ramp-up time continues to accelerate with AI.* DX newsletter. newsletter.getdx.com (accessed 2026-08-07 15:20).
- Responsible AI Licenses (RAIL). licenses.ai; OECD.AI on RAIL licenses.
- Rickover, H. G. (1961). *Testimony before the Joint Committee on Atomic Energy*, Naval Reactor Program and Polaris Missile System hearings. U.S. Government Printing Office.
- Routray, T. P. (2026, April). *Claude Code token burn: The unplanned USD 100 month reality.* Level Up Coding.
- Rowling, J. K. (2000). *Harry Potter and the Goblet of Fire.* Bloomsbury.
- Rowling, J. K. (2003). *Harry Potter and the Order of the Phoenix.* Bloomsbury. The Come and Go Room is explained to Harry by Dobby, not by Hermione.
- Royce, W. W. (1970). Managing the development of large software systems. *Proceedings of IEEE WESCON, 26*, 1-9.
- Rumi, J. (13th century). Rendered by Coleman Barks in *The Essential Rumi* (1995). Barks works from earlier English translations rather than the Persian, so this is a poetic rendering rather than a literal translation.
- Rushkoff, D. (2010). *Program or be programmed: Ten commands for a digital age.* OR Books.
- Sabharwal, N., & Bhardwaj, G. (2022). *Hands-on AIOps: Best practices guide to implementing AIOps*. Apress.
- Sagan, C. (1980). *Cosmos*, episode 12, "Encyclopaedia Galactica." The "extraordinary claims" formulation restates a principle earlier expressed by Laplace and by Marcello Truzzi.
- Sager, P. J., Meyer, B., Yan, P. et al. (2025). *A comprehensive survey of agents for computer use: Foundations, challenges, and future directions.* arXiv:2501.16150.
- Sapkota, R., Roumeliotis, K. I., & Karkee, M. (2025). *AI agents vs. agentic AI: A conceptual taxonomy, applications and challenges.* Information Fusion, 126(Part B), Article 103599. DOI: 10.1016/j.inffus.2025.103599; also arXiv:2505.10468 (accessed 2026-08-08 12:00).
- Schwaber, K., & Sutherland, J. (2020). *The Scrum guide.* scrumguides.org (accessed 2026-08-08 16:45).
- Searle, J. R. (1980). Minds, brains, and programs. *Behavioral and Brain Sciences, 3*(3), 417-424.
- Sen, S., Kasturi, A., Lumer, E., Gulati, A., & Subbiah, V. K. (2026). *Is grep all you need? How agent harnesses reshape agentic search.* arXiv:2605.15184.
- Sergeyuk, Huang, Karaeva et al. (2026). *Evolving with AI: A longitudinal analysis of developer logs.* arXiv:2601.10258.
- Shazeer, Mirhoseini, Maziarz et al. (2017). *Outrageously large neural networks: The sparsely-gated mixture-of-experts layer.* ICLR 2017. arXiv:1701.06538.
- Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language agents with verbal reinforcement learning.* NeurIPS 2023. arXiv:2303.11366.
- Slackware. (n.d.). slackware.com (Patrick Volkerding, first release July 1993).
- Snyk. (2025, October 20). *The highs and lows of vibe coding.* snyk.io/articles/the-highs-and-lows-of-vibe-coding (accessed 2026-08-07 17:00).
- Sonar. (2026, January 8). *State of code developer survey report: The current reality of AI coding.* sonarsource.com/resources/developer-survey-report (accessed 2026-08-07 16:40).
- Spracklen, J., Wijewickrama, R., Sakib, A. H. M. N., Maiti, A., Viswanath, B., & Jadliwala, M. (2025). We have a package for you! A comprehensive analysis of package hallucinations by code generating LLMs. In *Proceedings of the 34th USENIX Security Symposium.* arXiv:2406.10279.
- Stanford University. *CS520: Knowledge Graphs seminar.* cs520.stanford.edu.
- Stanković, M. et al. (2026). *Comment on: Your brain on ChatGPT: Accumulation of cognitive debt when using an AI assistant for essay writing tasks.* arXiv:2601.00856 (accessed 2026-08-08 12:00).
- StarWars.com Databank. *Jedi Holocron.* starwars.com.
- Suetonius. *The Twelve Caesars*, "The Deified Julius," 32. Written roughly 170 years after the Rubicon crossing; Plutarch gives the phrase in Greek rather than Latin, so the wording is reported rather than transcribed.
- Sun Tzu. *The Art of War*, Chapter 3. Quoted in the Lionel Giles translation (1910), public domain.
- SupaExplorer. (2026, January). *Vibe coding cybersecurity insight report.* supaexplorer.com.
- SUSE. (n.d.). *Company history.* suse.com (founded 1992).
- Takeuchi, H., & Nonaka, I. (1986). The new new product development game. *Harvard Business Review, 64*(1), 137-146.
- Tarantino, Q. (Director). (2012). *Django Unchained* [Film]. The Weinstein Company.
- TechCrunch. (2026, June 2). *Uber caps employee AI spending after blowing through budget in four months.* techcrunch.com (accessed 2026-08-07 16:40).
- TechRadar Pro. (n.d.). *AI agent social media network Moltbook is a security disaster.* techradar.com.
- TechRadar Pro. (n.d.). *It took 9 seconds: tech founder outlines how rogue Claude-powered AI tool wiped entire company database and backups.*
- The "10,000 kicks" line, widely attributed to Bruce Lee; a commonly circulated but unconfirmed attribution, not a verified primary-source quotation.
- The Delphic maxims ("Nothing in excess"), inscribed at the Temple of Apollo at Delphi, attested from at least the fifth century BC. Authorship traditionally credited to the Seven Sages of Greece or to Apollo, not reliably documented to a single source.
- The Dhammacakkappavattana Sutta (SN 56.11), the Buddha's first discourse. Quoted in common English translation from the Pali.
- *The Lord of the Rings: The Return of the King* (2003). Directed by Peter Jackson. New Line Cinema. Theoden's dying line is written for the film and does not appear in Tolkien's text.
- *The Matrix* (1999). Written and directed by the Wachowskis. Warner Bros.
- *The New York Times Company v. Microsoft Corporation and OpenAI*, S.D.N.Y., filed December 27, 2023.
- *The Princess Bride* (1987). Directed by Rob Reiner, from William Goldman's 1973 novel.
- The Register. (2025, July 22). *Replit makes vibe-y promise to stop its AI agents making vibe coding disasters.*
- *The Terminator* (1984). Directed by James Cameron. Orion Pictures.
- Thompson, E. T. (1979). *How to write clearly.* International Paper Company, "Power of the Printed Word" series. ERIC document ED236588.
- Tolkien, J. R. R. (1954). *The Fellowship of the Ring.* George Allen & Unwin.
- Tolkien, J. R. R. (1954). *The Two Towers.* George Allen & Unwin.
- TOON (Token-Oriented Object Notation). toonformat.dev; github.com/toon-format/toon.
- TOP500.org. (2017, November). *TOP500 list.* top500.org; OMG! Ubuntu. (2017, November). *Linux now powers 100% of the world's top 500 supercomputers.*
- Topel, R. H., & Ward, M. P. (1992). Job mobility and the careers of young men. *The Quarterly Journal of Economics, 107*(2), 439-479.
- Torvalds, L. (2006, June 27). *Re: Licensing and the library version of git* [Mailing list post]. git@vger.kernel.org. Reprinted as "Quote of the week," LWN.net (2006, July 27). lwn.net/Articles/193245.
- Torvalds, L., and the Linux kernel mailing list review culture. General historical account, no single citable source; see kernel.org's own project history and the Git project's own origin story for primary material.
- Turing, A. M. (1950). *Computing machinery and intelligence.* Mind, LIX(236), 433-460. DOI: 10.1093/mind/LIX.236.433.
- US Copyright Office. (2023, February 21). Letter re: *Zarya of the Dawn* registration (Kristina Kashtanova). copyright.gov/docs/zarya-of-the-dawn.pdf.
- US Copyright Office. (2023, March 15). *Copyright registration guidance: Works containing material generated by artificial intelligence* [Policy statement]. copyright.gov.
- Vaswani, Shazeer, Parmar et al. (2017). (as above, Ch. 13)
- Vaswani, Shazeer, Parmar et al. (2017). *Attention is all you need.* arXiv:1706.03762.
- Veracode. (2025). *2025 GenAI code security report.* veracode.com/resources/analyst-reports/2025-genai-code-security-report (accessed 2026-08-08 12:00).
- Vercel. (2026, April). *Vercel April 2026 security incident.* vercel.com/kb; Help Net Security. (2026, April 20); The Hacker News. (2026, April); Cloud Security Alliance research note on the Vercel-Context.ai breach.
- Vitruvius. *De Architectura*, Book I. The "firmness, commodity, and delight" phrasing is Sir Henry Wotton's in *The Elements of Architecture* (1624), rendering *firmitas, utilitas, venustas*.
- Voltaire. (1772). *La Bégueule.* Popularizing an Italian proverb first documented in Pescetti, O. (1603). *Proverbi Italiani.*
- W3Techs. (n.d.). *Usage statistics and market share of Unix for websites.* w3techs.com (accessed 2026-08-07 13:03).
- Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An open-ended embodied agent with large language models.* arXiv:2305.16291.
- Wang, Li, Sun et al. (2025). *Hierarchical reasoning model.* Sapient Intelligence, Singapore. arXiv:2506.21734.
- Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q., & Zhou, D. (2022). *Chain-of-thought prompting elicits reasoning in large language models.* NeurIPS. DOI: 10.52202/068431-1800.
- Wekan contributors. (2026). *Wekan.* github.com/wekan/wekan (accessed 2026-08-08 16:45).
- Wiggins, A. (2011). The twelve-factor app, Factor XI: Logs. 12factor.net.
- Wittgenstein, L. (1953). *Philosophical investigations* (G. E. M. Anscombe, Trans.). Blackwell.
- Wolfe, C. R. (2025). *Agent evaluation: A detailed guide.* Deep (Learning) Focus. cameronrwolfe.substack.com.
- Xiao, Y., Zhu, Z., Zhang, Y., Chen, J. et al. (2026). *Zero-Mem: Zero-token memory operations for LLM agents.* arXiv:2607.29377.
- Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). *ReAct: Synergizing reasoning and acting in language models.* ICLR 2023. arXiv:2210.03629.
- Zheng, L., Chiang, W.-L., Sheng, Y. et al. (2023). *Judging LLM-as-a-judge with MT-Bench and Chatbot Arena.* NeurIPS 2023. arXiv:2306.05685.
- Zhou, X. et al. (2026). *Cognitive biases in LLM-assisted software development.* ICSE 2026 Research Track. arXiv:2601.08045 (accessed 2026-08-07 15:40).




```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```



# Index

Term and page number, alphabetical, generated against the compiled manuscript PDF (395 pages, built 2026-08-07). Page numbers refer to that PDF. They will need regenerating once Taylor & Francis typesets the book, since the typeset pagination will not match this one; the term list itself is what carries over.

| Term | Page Number(s) |
|---|---|
| **A** | |
| agent evaluation | 191, 193 |
| agentic AI | 157, 158, 160, 177, 185, 188, 261, 292, 314 |
| AGENTS.md | 128, 141, 202, 256, 257, 261, 356 |
| Airflow | 215 |
| Alembic | 228 |
| Ansible | 81, 82, 314, 354 |
| Anthropic | 94, 136, 138, 141, 170, 173, 174, 178, 179, 182, 188, 273, 275 |
| API gateway | 111, 114, 170, 208, 217 |
| Arch Linux | 46 |
| attention (transformers) | 144-147, 149, 151, 152, 171, 192, 253, 254, 274, 306, 321 |
| authentication | 27, 69, 72, 93, 98, 109-111, 170, 254, 294, 299 |
| authorization scope | 179, 180 |
| automation bias | 273 |
| Avro | 54, 216 |
| awk | 48, 50-53, 57, 346 |
| **B** | |
| backups | 61, 87, 94, 180, 278, 279, 289 |
| bash | 37, 48, 53, 59-63 |
| behavior-driven development (BDD) | 189 |
| Big-O complexity | 103, 106 |
| **C** | |
| CAP theorem | 205, 208, 209 |
| Celery | 231-235, 245 |
| CI/CD | 14, 244, 248, 249, 251, 263, 264, 289, 341 |
| CIPFE | 161, 165-167, 298, 317-320, 323, 341 |
| circuit breaker | 217, 219, 222, 264 |
| CLAUDE.md | 128, 134, 135, 155, 202, 255, 257, 321, 356, 358 |
| CO-STAR | 164, 317, 318 |
| code review | 130, 254, 322 |
| cognitive offloading | 273, 275 |
| composition over inheritance | 102 |
| container | 12, 14, 22, 40, 41, 74-77, 79-82, 84, 101, 107, 116, 124, 181, 244-249, 251, 252, 259, 300, 353, 354 |
| context engineering | 128, 137, 138, 140, 141 |
| context window | 134, 136, 147, 170, 254, 257 |
| CONTEXT.md | 128-134, 136, 140, 198, 202, 253-257, 259, 299, 341 |
| copyleft | 282, 284, 286, 329 |
| copyright | 282, 283, 286 |
| CRISPE | 164, 317 |
| cron | 12, 22, 28, 81, 87-89, 132, 134, 135, 278, 340, 353 |
| CRUD | 7, 158, 223-225, 255 |
| Cursor | 93, 94, 98, 112, 116, 128, 129, 173, 179, 180, 185-187, 198-200, 202, 257, 289, 291, 295, 324, 328 |
| **D** | |
| daemon | 25, 44, 246, 251 |
| DataOps | 215, 216 |
| Debian | 20, 21, 25, 33-35, 38, 44, 46, 346, 349 |
| denormalization | 225 |
| dependency injection | 333 |
| Devin | 129, 155, 198-200 |
| DevOps | 53, 81, 82, 249-251 |
| distributed tracing | 238 |
| DNS | 65-69, 71, 73, 237, 239, 241, 289, 352 |
| Docker | 14, 41, 75-78, 80, 107, 222, 244-246, 248, 251, 252, 300, 306, 312, 340, 343, 353 |
| Dockerfile | 12, 14, 74, 76-80, 245, 246, 248, 251, 300, 329 |
| document store | 134, 232, 325 |
| DRY | 100-102, 106, 107 |
| **E** | |
| ElasticSearch | 211 |
| embeddings | 50, 144, 145, 211, 218, 335, 337, 339 |
| encryption at rest | 113, 353 |
| encryption in transit | 113, 353 |
| environment variables | 78, 278 |
| **F** | |
| FastAPI | 201, 319, 333 |
| few-shot prompting | 132 |
| firewall | 71, 73, 115 |
| Flask | 97, 114, 119, 122, 201, 223-225, 229, 232, 233, 245-248, 333 |
| **G** | |
| Gentoo | 36, 46 |
| Git | 19, 20, 24, 79, 90, 94-97, 104, 108, 116, 119, 124-126, 134, 184, 224, 228, 249, 256, 259, 297, 322, 329, 356, 358, 359, 366 |
| GitOps | 113, 119, 124, 249, 322 |
| God Directory | 123, 126, 321, 322, 326 |
| GPU | 83, 85, 86, 147, 153, 170 |
| Grafana | 237, 238 |
| GRUB | 29, 38, 39, 348, 349 |
| **H** | |
| hallucination | 145, 147, 148, 152, 188, 240, 241, 295, 331, 336 |
| hash map | 100, 104 |
| health check | 53, 79, 80, 229, 235, 247 |
| HTMX | 231-233, 334 |
| HTTP | 57, 65-68, 223, 224 |
| Hugging Face | 179, 180, 185, 187, 285, 286, 291, 295, 328 |
| hypervisor | 74-76 |
| **I** | |
| idempotency | 217, 222, 320 |
| Incus | 75, 80, 248, 353 |
| index (database) | 211, 213, 214, 239, 305, 335, 361 |
| inference | 86, 102, 138, 140, 147, 150, 153, 171, 177, 178, 218, 259, 338 |
| initramfs | 29, 38, 39, 348 |
| **J** | |
| journalctl | 25, 37, 44, 87, 353 |
| JSONB | 232, 235, 325 |
| JWT | 111, 112, 118 |
| **K** | |
| Kali Linux | 21, 35 |
| kernel | 3, 5, 14, 19, 23, 24, 26, 28, 29, 32, 37-43, 46, 53, 74-76, 80, 84, 104, 108, 113, 246, 252, 314, 345, 348-350, 354 |
| knowledge graph | 5, 145, 149, 215, 303, 306, 312, 337, 338, 341 |
| Kubernetes | 14, 79, 81, 82, 222, 244, 246-248, 250-252, 306, 312, 314, 354 |
| **L** | |
| large language model (LLM) | 6, 109, 112, 118, 139-141, 144, 145, 147, 153, 167, 181, 189, 192, 193, 202, 203, 217, 239-241, 273-275, 295, 306, 311, 314, 322, 339, 369 |
| Law of Demeter | 102 |
| linked list | 100, 105 |
| Linux | 3-8, 12-15, 18-24, 26, 29, 31, 33, 35-40, 44, 46, 48, 49, 56, 72, 75, 76, 80, 84, 87, 104, 113, 115, 144, 197, 257, 261, 272, 303, 305, 311, 313, 314, 345, 349, 351, 353, 354, 362, 365 |
| LLM-as-a-judge | 189, 192, 193 |
| LLMOps | 241, 308, 309 |
| load balancer | 177, 201, 262, 264 |
| load testing | 262, 265, 266 |
| logging | 29, 44, 185, 206, 238, 242, 255, 258, 259, 263, 289, 291 |
| loop engineering | 135, 161, 163, 164, 332 |
| LXC | 74, 75, 80, 248, 353 |
| LXD | 75, 80 |
| **M** | |
| MCP (Model Context Protocol) | 131, 135, 136, 141, 364, 365 |
| MEMORY.md | 128, 129, 131-136, 140, 198, 202, 255-257, 322, 341 |
| METR | 154-157, 159 |
| microservices | 56, 101, 102, 111, 205, 207, 217, 240, 264, 297, 325, 341 |
| migrations | 122, 224, 228, 232-234 |
| monolith | 56, 101, 102, 135, 205-208, 221, 222, 263, 264, 297, 325, 341 |
| **N** | |
| N+1 query | 234 |
| namespace | 41, 76, 246 |
| nginx | 44, 71 |
| **O** | |
| observability | 185, 191, 216-218, 237-241, 262-265, 339 |
| Ollama | 149, 158, 169, 172, 174, 339 |
| ontology | 183, 215, 331, 337, 338 |
| OpenTelemetry | 237-240 |
| orchestration | 12, 22, 81, 82, 120, 172, 216, 249, 306, 354 |
| OWASP Top 10 | 109, 110, 181, 314, 322 |
| **P** | |
| package manager | 25, 27, 33, 34, 37, 38, 45, 136 |
| pandas | 57, 214 |
| parametric memory | 132, 134 |
| permissions (Linux) | 14, 25, 31, 32, 37, 40, 44, 45, 60, 94, 110, 111, 116, 134-137, 155, 180-182, 184, 186, 206, 266, 278, 296, 322, 324, 346, 365 |
| PostgreSQL | 68, 89 |
| prefill | 147, 148, 153, 171, 177 |
| Prometheus | 237-239, 242 |
| prompt engineering | 317 |
| prompt injection | 109, 181 |
| property-based testing | 189, 190, 330 |
| pytest | 228 |
| Python | 53, 55, 57, 59, 62, 63, 76-78, 100, 113, 120, 123, 125, 135, 163, 165, 226, 229, 232, 273, 324, 331-333, 345, 366 |
| **Q** | |
| quantization | 149, 337 |
| **R** | |
| RAG (retrieval-augmented generation) | 138, 218, 240, 331, 335-338 |
| rate limiting | 93, 98, 110, 114, 115, 117, 201, 294, 328, 330 |
| React | 40, 115, 119, 122, 161, 163, 167, 223, 224, 227, 229, 231, 233, 245, 334 |
| Red Hat | 21, 25, 33-35, 39, 44, 46, 346, 347, 349 |
| Redis | 68, 211, 235, 265, 335 |
| reverse proxy | 71, 73 |
| RISEN | 164, 317-319 |
| RTF | 164, 317, 318 |
| rule file | 77, 128-131, 133, 134, 136, 138-140, 155, 159, 198, 202, 203, 313, 317, 320, 321, 341, 355-358, 360, 364, 365 |
| Rule of Three | 100, 103, 108 |
| Rust | 332 |
| **S** | |
| sandboxing | 115, 181 |
| scaling | 81, 151, 207, 210, 219, 245, 248, 250, 262-264, 266, 297, 325 |
| sed | 48, 50-53, 57, 62, 346 |
| semantic layer | 216 |
| Sergeyuk | 157, 159 |
| shell script | 15, 45, 55, 59, 63, 135, 340 |
| skill file | 130, 131, 317, 321 |
| SLM (small language model) | 149, 157, 160, 174, 177 |
| slop code | 100, 103 |
| SOLID | 100, 102, 104, 106-108, 322, 341 |
| SPIFFE | 365 |
| SQL injection | 112, 327 |
| SSH | 44, 65-73, 87, 95, 340, 351 |
| Strangler Fig | 205, 207, 208, 222 |
| structured logging | 238, 242 |
| systemctl | 25, 29, 38, 44, 348, 353 |
| systemd | 3, 14, 37, 38, 44, 75, 81, 87, 88, 340, 348 |
| **T** | |
| Tailscale | 70-73 |
| technical debt | 192 |
| telemetry | 12, 14, 15, 157 |
| Terraform | 82, 354 |
| test-driven development (TDD) | 189 |
| throughput | 86 |
| token | 54, 55, 58, 94, 97, 111, 114, 116, 118, 120, 125, 136, 141, 144-153, 169-178, 180, 218, 240, 241, 290, 324, 362, 369 |
| TOON | 54, 58 |
| TOP500 | 14, 24 |
| transformer | 149, 151, 177, 178 |
| **U** | |
| Ubuntu | 20-22, 24, 33-35, 37, 38, 75, 82, 345, 346, 349, 353 |
| Unix philosophy | 12, 22, 56, 102 |
| **V** | |
| vector database | 218, 335, 336, 339 |
| Vercel | 276, 278, 281 |
| virtual machine | 12, 14, 23, 41, 69, 74, 76, 80, 82, 83, 116 |
| VPN | 70-72 |
| **W** | |
| WireGuard | 70, 72 |
| Wireshark | 237, 239, 241 |
| **Y** | |
| YAGNI | 100-102, 106-108, 123, 125, 158, 169, 170, 297, 322, 341 |
