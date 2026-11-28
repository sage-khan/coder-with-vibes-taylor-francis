# Case/Document Rule File (template)

## What this project is

[One paragraph: the matter, its jurisdiction if applicable, and the actual document being worked toward.]

## Required clauses / risk flags (fill in for your domain)

- [e.g. specific clauses a contract in this jurisdiction must contain]
- [e.g. specific risk flags to surface automatically, a missing signature date, an expired certification referenced as current]

## Non-negotiable: traceability

Every factual claim in any draft must trace back to a specific row in `catalogue.csv`, document and page. Anything a draft wants to assert that isn't traceable to a cataloged source gets flagged back to the human, never quietly asserted. An invented fact here is a categorically worse failure than an invented fact in ordinary prose.

## Review pass

Before anything is signed off, run a review skill that checks the draft against this rule file's own required clauses and risk flags, not just a general read-through.

## Standing reminder

This is a starting point for a human domain expert to take over, not a filed or submitted document on its own. The agent's job is making sure the human's time gets spent on judgment calls, not on reconstructing what a pile of paper actually says.
