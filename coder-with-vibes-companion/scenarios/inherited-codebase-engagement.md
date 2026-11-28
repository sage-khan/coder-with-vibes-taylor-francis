# Scenario: The Inherited Codebase

A staged, three-part engagement spanning Chapters 9 through 11, meant to be run as one continuous client relationship rather than three disconnected exercises. Referenced from those chapters' DRILL boxes for readers who want the fuller, multi-step version rather than the chapter's own single-session drill.

## The brief

A small business owner emails you. Their previous developer, who built their internal inventory-tracking tool eighteen months ago and then left the country, is unreachable. The tool mostly works, is starting to throw occasional errors nobody can explain, and they want someone to take it over, fix what's broken, and make it maintainable going forward. This is presented to you exactly as a real freelance client would present it: no architecture diagram, no clean requirements document, just a working (barely) application and a business owner who is not technical enough to answer most of your questions precisely.

## Stage one (pairs with Chapter 9): the architecture audit

Set up or obtain a small, deliberately over-engineered sample application (a few services, an unnecessary message queue, at least one clear SOLID violation) to stand in for the inherited codebase. Your job is not to fix anything yet. It's to produce the audit document a real client would actually receive: what's over-built relative to the business's actual scale, what SOLID violations exist and what they'll cost the business if left alone, and a plain-English (not jargon-heavy) summary a non-technical owner could read and trust enough to approve your next stage.

## Stage two (pairs with Chapter 11): the restructuring and git discipline pass

Using your stage-one audit as the mandate, actually restructure the codebase: consolidate scattered concerns, flatten unnecessary nesting, reduce the over-built architecture down to what the business's real scale justifies. Set up proper git discipline as part of the same engagement, branch protection, a PR template, validation gates, since a client paying for a "maintainable" codebase is paying for this as much as for the code itself. Produce a handoff document explaining, for a future developer who isn't you, what the structure now looks like and why.

## Stage three (pairs with Chapter 10): the hardening pass

The "occasional errors nobody can explain" from the original brief turn out, in this scenario, to be exactly the kind of security gaps Chapter 8's real incidents describe, no rate limiting, a query vulnerable to injection, a secret sitting in plain text. Run the full Chapter 10 checklist against your now-restructured codebase, patch what you find, and write the final report: what was found, what was fixed, and what ongoing practice (secret rotation, automated scanning in CI) prevents this from recurring.

## What this scenario is actually testing

Not whether you can complete any single technical task in isolation, every one of those is already covered by its home chapter's own DRILL. This scenario tests whether you can carry a real client relationship, incomplete information, a non-technical stakeholder, a business's actual constraints, across three connected stages without losing the thread, which is a genuinely different and harder skill than executing one well-specified exercise at a time.
