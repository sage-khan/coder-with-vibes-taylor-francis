# Chapter 29 DRILL worksheet: dependency license audit

Chapter 29's DRILL asks you to list every open-source dependency in a real project you maintain, classify each as permissive or copyleft, and flag any combination that would create a real licensing conflict if you distributed the project commercially under a closed license. This is the fillable worksheet for that audit, not a substitute for reading Chapter 29 first.

## How to fill this in

1. Generate the real dependency list from your project directly, don't reconstruct it from memory: `pip list` / `poetry show` (Python), `npm ls --all` (Node), `cargo tree` (Rust), or your ecosystem's equivalent.
2. For each dependency, confirm its license from its own repository's `LICENSE` file or package metadata, not from a registry's summary page or your assumption about a well-known project. Chapter 29's own Verification step is explicit about this: confirm against the actual license file.
3. Mark permissive (MIT, Apache 2.0, BSD, and similar) or copyleft (GPL, AGPL, LGPL, and similar), per the distinction Chapter 29 draws.
4. In the last column, flag any dependency whose license would conflict with your project's own intended distribution model (a copyleft dependency inside a project you intend to distribute under a closed, proprietary license is the classic conflict Chapter 29 names).

| Dependency | Version | License (confirmed from source, not reputation) | Permissive / Copyleft | Conflict with your project's distribution model? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

## Verification

For any dependency you weren't sure about, did you confirm your classification against its actual license file rather than its reputation or a package registry's summary? If not, that row isn't done yet, per Chapter 29's own Verification step.

## Auto Cruise

Ask an AI agent to audit the same dependency list independently, and compare its findings against your own manual audit row by row. Where it disagrees with you, resolve the disagreement against the actual license file, not against whichever answer sounds more authoritative.

## Stretch

Pick one dependency this audit surfaced that you genuinely rely on, and make one real, small contribution back to it (a documentation fix, a clear bug report, an actual patch), per Chapter 29's own Stretch step.
