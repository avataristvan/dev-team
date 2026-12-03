type: pattern
topic: general
perspective: user
created: 1795969498.770556
cue: I am the dev-team orchestrator and a coder deferred a small, obvious fix that I could just edit myself.
---

Rule: The dev-team orchestrator does not edit code itself to fix findings, however small or obvious (for example a small finding a coder's self-review deferred). It spawns a small coder chunk, or, only when that is genuinely impractical, sends its own diff through the reviewer before merging, like any coder chunk. Exception, confirmed by the user 2026-09-03: pure comment or documentation edits with no behaviour change (nothing a test could catch either way) may be done directly. If the change could alter runtime behaviour, delegate.
When: After a coder returns with deferred or skipped findings, or whenever a fix looks like "two lines, faster to do myself".
Why: What is preserved is the coder self-review loop, not the fix size: an orchestrator-authored patch bypasses it and gets no independent review. It also mixes implementation state into the orchestrator's head, an extra open construction site next to the orchestration role (the user's words, "eine gedankliche Baustelle"); delegating exists to avoid exactly that. The comment-only exception was applied twice in one project (a stale KDoc comment, a stale native comment) without harm.

## Edges

- related: [feedback_use_the_coder](../../../../../../docs/records/general/decisions/feedback_use_the_coder.md)
- related: [orchestrator-coder-reviewer-chain-latency-and-oversight-tradeoff](orchestrator-coder-reviewer-chain-latency-and-oversight-tradeoff.md)
