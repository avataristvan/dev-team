type: learning
topic: general
perspective: the-coder
created: 1795222774.089994
cue: You write grep-based exit criteria for a refactoring chunk (e.g. "no tone import left").
---

Observed: Grep exit criteria on common words (`tone`, `delegator`, `infrastructure`) matched `toneParam`, "semitones", unrelated comments, string literals and unrelated hyphenated names.
Cause: the patterns were bare words, not import syntax; seen in a DDD refactoring run in another project (tech lead + the-coder). The chunk plan that held the criteria was deleted after the run.
Evidence: the run's retro, 2026-11-21. Instead anchor greps on import syntax or paths, and run them against the base first. Same family, other case: [the-coder_grep_single_char_false_positives](../../../../../../docs/records/general/decisions/the-coder_grep_single_char_false_positives.md) (renames, not exit criteria).

## Edges

- related: [the-coder_grep_single_char_false_positives](../../../../../../docs/records/general/decisions/the-coder_grep_single_char_false_positives.md)
