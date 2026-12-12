---
paths:
  - "**/*.md"
  - "**/*.tex"
  - "**/*.bib"
  - "**/*.txt"
  - "**/*.html"
  - "**/*.ipynb"
  - "**/drafts/**"
  - "**/emails/**"
  - "**/email/**"
  - "**/email-trail/**"
  - "**/correspondence/**"
  - "**/*email*"
  - "**/*comment*"
  - "**/*review*"
---

# AI Tells: Full Catalogue, Genre Notes and Self-Check (path-scoped part of `ai-tells.md`)

**Standing instruction of 2026-12-08 (Dan).** Read this before writing or editing any prose, email, comment, review reply
or post as Dan, also when the text is written in Chrome or Overleaf and no matching file is touched. The always-on rules
are in `ai-tells.md`; the research behind them, with every source saved in `project-veritas/misc/`, is in
`project-veritas/docs/guides/ai-tells-and-slop-writing.md`.

Mirrored as `.claude/rules/ai-tells.md` and `.claude/rules/ai-tells-detail.md` in project-veritas, project-cogtwins,
agenticai-polyglot-dataops-security (and its worktrees aps-ontology-poisoning-review and aps-study5), trustrouter,
VKG4SCADA-Wind, inverse-GNN-attack-defence, a2a-mcp-pqc, ontology-extraction-llm-pdf, trustworthy-lnp-cryoem-xai,
memoryless-LLM-reasoning-phases, SLM-wsp4sparql, wsp-unlearning-tofu, wind-blade-damage-classifier-shapbpt,
fca-guided-ontology-gen-llms, symphysis-ai-research-survey-engine, subskill-subrules,
ai-enhanced-nanoparticle-design-optimization, vkg-agentic-wind-qa, ec-council, sage-blogs, training and
coder-with-vibes-taylor-francis. The detail file is identical everywhere; only the genre line (rule 8) of the core
differs. Change all together.

## Why These Count as Tells

- Words. Kobak et al. found an unprecedented excess of style words in 15.1 million PubMed abstracts in 2024 (delves 28
  times, underscores 13.8, showcasing 10.7), at least 13.5% of 2024 abstracts processed by an LLM; 66% of the excess style
  words were verbs. Liang et al. found realm, intricate, showcasing and pivotal surging in arXiv abstracts, and in ICLR
  2024 peer reviews commendable, meticulous and intricate became 9.8, 34.7 and 11.2 times more likely. Sources are
  Delving into LLM-assisted writing, Kobak et al., 2025, doi:10.1126/sciadv.adt3813; Mapping the Increasing Use of LLMs
  in Scientific Papers, Liang et al., 2024, arXiv:2404.01268 (preprint); Monitoring AI-Modified Content at Scale, Liang
  et al., 2024, arXiv:2403.07183.
- Synonyms rise together. Galpin et al. show whole synonym clusters of "crucial" climbing while plain "important" fell,
  so a thesaurus swap keeps the tell (Exploring the Structure of AI-Induced Language Change, Galpin et al., 2025,
  arXiv:2506.21817).
- Grammar. Instruction-tuned models use present participial clauses at two to five times the human rate and
  nominalisations at 1.5 to 2 times, in a dense, noun-heavy style whatever the genre (Do LLMs Write Like Humans?,
  Reinhart et al., 2025, doi:10.1073/pnas.2422455122).
- Readers. Frequent ChatGPT users spot AI text almost perfectly, by AI vocabulary, formulaic sentences and structure
  ("not only ... but also", lists of three, upbeat vague conclusions), low originality and same-sounding quotes, and
  paraphrasing tools do not hide these (People Who Frequently Use ChatGPT ... Are Accurate and Robust Detectors, Russell
  et al., 2025, arXiv:2501.15654).
- Slop. Superficial competence, asymmetric effort and mass producibility mark it (Why Slop Matters, Kommers et al., 2026,
  doi:10.1145/3786777). Models regress to the mean, so specific facts turn into generic praise (Wikipedia:Signs of AI
  writing, guidance only, never cited in a paper).
- Moving target. Word lists change with each model; mid-2026 models are reported to favour challenge, clearer,
  dependable, foster, leverage, matters, multifaceted, practical, prioritize, quietly and steady, in 8 to 20 word
  sentences with commas and full stops only (weakly sourced on Wikipedia, treat as a watch list).

## Catalogue With Rewrites

Each item gives an AI-like line and a rewrite. Many more are in the research note.

Vocabulary (replace the evaluation with the fact, or delete it):

- "We delve into ontology poisoning." becomes "We study how ontology poisoning works."
- "These results underscore the importance of the guard." becomes "Without the guard, F1 fell from 0.91 to 0.62."
- "Table 3 showcases the model's performance." becomes "Table 3 gives accuracy per model."
- "Data quality plays a pivotal role." becomes "Bad timestamps broke 14 of the 48 queries."
- "the intricate landscape of industrial DataOps" becomes "industrial DataOps, where five teams own the data".
- "a comprehensive, robust framework offering valuable insights" becomes "a framework that covers the three sites we
  tested".
- "Additionally, ... Notably, ... Furthermore, ..." at sentence starts becomes a sentence that starts with its subject.
- "fosters trust and enhances transparency" becomes "each answer links to the row it came from".

Sentence patterns:

- Negative parallelism. "This is not merely a tool but a paradigm shift." becomes "The tool cuts mapping time from two
  days to an hour."
- Corrective framing of 2026 models. "The figure should be treated as indicative rather than definitive." becomes "The
  figure comes from one site, so it may not hold elsewhere."
- Reflexive triads. "fast, scalable and reliable" becomes "fast enough for hourly SCADA data".
- Significance tails. "..., highlighting the need for governance." is cut at the comma, or the need gets its own sentence
  with its reason.
- Copula avoidance. "The archive serves as the main source and boasts 12 tables." becomes "The archive is the main source
  and has 12 tables."
- Nominalisation stacks. "the implementation of the evaluation of the mapping" becomes "we evaluated the mapping".
- Vague association. "X is associated with leadership of the project" becomes "X led the project from 2021 to 2023".
- Elegant variation. "the model ... the system ... the framework" for one object becomes one name kept throughout.
  Names of things stay fixed; ordinary words still vary, none more than twice in a row (`ai-tells.md`, rule 5).

Structure:

- Summary closers ("In summary", "Overall", "In conclusion") are cut; the piece ends on its last real point or next step.
- "Despite its strengths, X faces several challenges ... the future lies in its ability to adapt" becomes the two limits
  found, each with its number.
- "These findings pave the way for a more trustworthy future" becomes the concrete next step and its date.
- Bold-label bullets ("**Scalability:** scales well") become plain bullets or a sentence that says how far it scaled.
- Two-row tables of three facts become one sentence. A finding stated in four sections is stated once.

Tone:

- Puffery ("marking a pivotal moment in wind analytics") becomes what changed and for whom.
- Vague attribution ("experts argue") becomes a named source or our own finding.
- Service register ("Great question!", "I hope this helps", "Let me know if you need anything else") is deleted.
- Over-hedging ("may potentially help to somewhat improve") becomes the claim with its size.
- Announced honesty ("To be clear", "I want to be transparent") is deleted; the qualifier shrinks to a few words.
- Formulaic commitment and process boasting ("I have carefully reviewed and preserved all key information") become what
  changed.

Formatting and punctuation:

- Em dashes and " -- " connectors, colons as connectors and "Label: point" frames (see the repo's writing-style rules).
- Curly quotes pasted into LaTeX or plain text, emoji bullets, Markdown bold inside emails or Overleaf comments, Title
  Case headings outside papers, bold sprinkled for emphasis. Papers keep Title Caps headings, as Dan's paper-presentation
  rule says, because journals use them.

## Genre Notes

Papers and theses:

- Abstract formula ("In this paper, we delve into ... a novel, comprehensive framework ... extensive experiments
  demonstrate ... paving the way for ...") is rewritten clause by clause as facts with numbers.
- Related work says what each source did and lacked, without praise ("seminal", "meticulous").
- Consecutive paragraphs never open with Moreover, Furthermore or Additionally in turn; Discussion does not restate
  Results; limitations are not written as reassurance.
- Every reference is checked against its DOI or arXiv record. An invented or misattributed citation is the worst slop.

Emails and letters:

- No "I hope this email finds you well", "I am writing to", "Please do not hesitate to reach out", "Thank you for your
  time and consideration", no restating the reader's message, no apology for "any inconvenience".
- Open with the purpose in Dan's way, plain paragraphs, one clear ask (`email-and-updates.md` or the repo's email rule).

Review comments, reviewer replies and Overleaf comments:

- No single frame repeated ("A reviewer will ...", "Consider ...", "It might be worth ...", "We thank the reviewer for
  this insightful comment").
- No praise adjectives from the peer-review study (commendable, meticulous, intricate, innovative, notable, versatile).
- No overjustified suggestion ("this would significantly enhance the clarity and overall impact") and no comment that
  would fit any paper ("the methodology could be clarified further").
- Each comment is anchored on its object (a sentence, a number, a table) and is as long as its point.

Blogs, social posts, course and book text:

- No hook formulas ("Let's dive in", "Here's the thing", "In today's fast-paced world"), no "game-changer", "unlock",
  "supercharge", "navigate the complexities", "ever-evolving landscape", no aphorism closer, no bold "Key takeaways", no
  emoji bullets.
- Learner-facing text says what the learner will be able to do, never what they will "delve into" or that a topic "plays
  a crucial role".
- The repo's own voice and banned lists stay in force (in sage-blogs `humanized-social-voice.md` and the
  `writing-style-*.md` set). Since 2026-12-08 those rules ask for variation (no word or frame more than twice in a row)
  and never a fixed rotation; flagged words such as highlighted or underscored stay out whatever the variety.

## Variation in Repeated Moves (Dan, 2026-12-08)

A set of short items written in one sitting (twenty comments on one draft, ten replies to a referee, a run of bullet
notes) is where repeated frames show most. Ways to raise a point, to be mixed and often dropped altogether:

- A plain statement of the fault: "Table 2 gives 190 questions; Section 4 says 192."
- A direct question: "Which model produced the Kelmarsh column?"
- A suggested edit: "Shorter as 'the guard stops 9 of 10 attacks'."
- The reader's angle, worded afresh each time: "we can be asked why only one site", "we will be questioned on the sample
  size", "this is where an editor stops reading".
- A proposal with its reason: "we can consider cutting this paragraph, since Table 3 already says it", "we can add the
  seed count", "we can express this as a rate".
- A scenario and its answer: "a possible scenario is a referee rerunning on Penmanshiel, which we can address by
  releasing the mapping".
- An opinion in the first person where it is Dan's call: "I would drop the second figure."
- One word where one word is enough: "Units?"

Limits that stop this list from becoming the next template:

- No word, frame, opening or punctuation mark comes more than twice in a row, and no two neighbouring comments or
  paragraphs open the same way.
- Variation is not rotation. Stepping through the options above in a fixed order is predictable, the same fault again.
- A point is made once; two comments that say the same thing are merged.
- Length follows the point.

## Self-Check Before Anything Goes Out

1. Search the draft for the flagged words and patterns. A helpful case-insensitive search is
   `grep -n -i -E "\bdelv|underscor|showcas|pivotal|crucial|intricat|tapestry|realm|testament|meticulous|commendable|seamless|robust|comprehensive|foster|leverag|landscape|not only|not just|rather than|serves as|stands as|in summary|additionally,|notably,|—| -- " <file>`.
   A hit is a prompt to look ("robust statistics" can be right), not an automatic error.
2. List the first three words of every paragraph or comment; rewrite repeated openers.
3. Cut ", -ing ..." tails that only add significance.
4. Check that each claim names a number, a source, an object or a person.
5. Read a passage aloud; if every sentence has the same length and comma rhythm, break it.
6. Verify every reference against its record before the text leaves the repo.
