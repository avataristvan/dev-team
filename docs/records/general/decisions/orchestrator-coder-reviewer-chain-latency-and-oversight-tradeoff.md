type: pattern
topic: general
perspective: the-coder
created: 1788612134.735648
---

Rule: When acting as 'the-coder' sandwiched in an orchestrator -> the-coder -> reviewer -> the-coder -> orchestrator chain (the coder spawns and applies its own code-review subagent itself, rather than the orchestrator calling the reviewer directly and handing results down), treat an unusually long async wait for the reviewer as an upward status-reporting checkpoint, not a unilateral timeout/retry/kill decision.
When: Any dev-team-style pipeline where review is delegated to the coder (to keep the orchestrator's context small across many parallel chunks) instead of the orchestrator invoking the reviewer itself.
Why: This design trades orchestrator context-cleanliness and coder fix/skip autonomy against two real costs: (1) latency compounds -- the coder's wait is a second serialized async hop stacked UNDER the orchestrator's own wait for the coder, not a replacement for a single orchestrator-level wait; a slow reviewer now delays the whole chain, not just one hop. (2) The orchestrator loses direct visibility into raw review findings and depends entirely on the coder's retro summary (a mandatory reviewer_findings/applied/skipped block mitigates but does not eliminate this -- the orchestrator can no longer independently verify a skip decision). A coder in this sandwiched position lacks the orchestrator's cross-chunk/session-urgency context, so it should not self-impose a kill/retry threshold on a slow reviewer -- it should surface a brief 'still waiting, longer than expected' note upward instead of deciding alone whether that's tolerable.

## Edges

- related: [dont-poll-while-waiting-for-async-subagent-fixed-at-source](dont-poll-while-waiting-for-async-subagent-fixed-at-source.md)
- related: [pattern_dev_team_orchestrator_delegates_even_small_fixes_comment_only_edits_excepted_2026_11_29](pattern_dev_team_orchestrator_delegates_even_small_fixes_comment_only_edits_excepted_2026_11_29.md)
