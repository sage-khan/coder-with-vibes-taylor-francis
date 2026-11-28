# Coder with Vibes, Not a Vibe Coder
### How to Do *Your* Work Using AI Without Outsourcing Your Mind and Soul

By Dan "Sage" Khan, Rahim Ali, and Syeda Ayesha Zeeshan; Rahim Ali in memoriam.

## What this book is

AI can write code faster than any of us. That's not in question. What's in question is whether the person doing the prompting still understands what got built, can defend it in a code review, can debug it at 2am, and hasn't quietly let a decade of hard-won engineering judgment atrophy in exchange for velocity. This book is about staying the engineer in the loop: using AI as a genuine force multiplier on top of real skill, not as a replacement for it.

The book teaches from first principles: Linux and the command line, version control, the shape of a well-organized codebase, and the security fundamentals every engineer needs, before it ever hands you an AI tool. From there it moves through prompt engineering, agentic coding workflows, choosing and evaluating models, building real production systems with an AI collaborator, and the harder questions around AI governance, security, ethics, and what a career actually looks like once the tools get this good. It's written for the working developer, the student who wants to start right instead of relearning fundamentals later, and the technical lead trying to figure out how to bring AI into a team without losing the thing that made the team good in the first place.

## Structure

Five parts, 32 chapters, front matter, a postlogue, and six appendices. Chapter titles map real technical and philosophical content onto pop-culture references throughout, deliberately: the book takes engineering seriously without taking itself too seriously.

| Part | Chapters |
| --- | --- |
| **Part I: The Forge** | 1. The Foundation of All Coders with Vibes · 2. Speak, Friend, and Enter · 3. Be Water, My Friend · 4. The Sorcerer's Apprentice · 5. The Palantír Problem · 6. The Pym Particle Principle · 7. Rise of the Machines |
| **Part II: The Oath** | 8. The Obstacle Is the Way · 9. The Pillars of the Kings · 10. This Message Will Self-Destruct · 11. The Room of Requirement · 12. The Pensieve |
| **Part III: The Oracle** | 13. Do You Dream? · 14. Meet Your KITT · 15. Words Matter · 16. Selecting and Assembling the Avengers · 17. The Ultron Problem · 18. What We Do in Life Echoes in Eternity |
| **Part IV: To Arms!** | 19. Choose Your Fellowship · 20. I Am the Architect · 21. The First Quest · 22. Django Unchained · 23. In God We Trust, Rest All We Track · 24. Meet Your Helmsman · 25. The Holocron · 26. The Kessel Run |
| **Part V: Who Watches the Watchmen** | 27. The First Law · 28. The Empire Strikes Back · 29. With Great Power · 30. What If...? · 31. The Disease and the Cure · 32. The Road Goes Ever On and On |

Six appendices round the book out: **A, The Spellbook** (prompt engineering, from first principles through a full prompt library); **B, The Shield Wall** (security checklists); **C, The Toolbox** (tool and technique reference, including RAG); **D, Build Your Legend** (career and personal-branding guidance); **E, The Field Manual** (Linux quick reference); **F, The Utility Belt** (real, worked examples of the book's own methods applied to messy real-world problems: legal casework, research, writing).

The full outline, with the rationale behind the structure, lives at `Concept drafts/Coder With Vibes - Revised Master Outline (2026).md`.

## Repository layout

```
manuscript/                       # the book itself
├── front-matter/                 # dedication, preface, how to use this book
├── part-01-the-forge/            # Chapters 1-7, plus the part's own opener
├── part-02-the-oath/             # Chapters 8-12
├── part-03-the-oracle/           # Chapters 13-18
├── part-04-to-arms/              # Chapters 19-26
├── part-05-who-watches-the-watchmen/  # Chapters 27-32
├── postlogue/
├── appendices/                   # Appendix A through F
└── figures/                      # diagrams and illustrative art, by chapter

coder-with-vibes-companion/       # the companion repository: prompt library, security
                                   #   checklists, rule-file templates, 65 full project
                                   #   tutorials, notebooks, and both Part IV walkthrough
                                   #   apps in starter and solution form. Start at its own
                                   #   companion-guide.md.

references/                       # research notes, bibliography, and the literature catalogue
Concept drafts/                   # the master outline and the curated research/reading list
Proposals/                        # the original Taylor & Francis, Packt, and Wiley proposals
Contract/                         # the signed Taylor & Francis contract
Book cover concepts/              # cover art exploration
```

`CONTEXT.md` has a current-state snapshot (what's complete, what's genuinely still open) and `CHANGELOG.md` has the dated history of how the manuscript got here, if you want either without digging through the manuscript itself.

## Contract

Contracted to Taylor & Francis, ISBN 978-1-041-25622-9 (hardback; eBook 978-1-003-74757-4), Auerbach Publications imprint, eBook published 24 March 2027 ([Taylor & Francis book page](https://www.taylorfrancis.com/books/mono/10.1201/9781003747574/coder-vibes-dan-sage-khan-rahim-ali-syeda-ayesha-zeeshan)), under the working title *Coder With Vibes: How to Work With AI Without Outsourcing Your Brain and Soul*. Target length 100,000 words, due 31 August 2026, with stated flexibility on both from the publisher.
