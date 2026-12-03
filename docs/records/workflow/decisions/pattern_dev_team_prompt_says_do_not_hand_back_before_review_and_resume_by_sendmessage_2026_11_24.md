type: pattern
topic: workflow
perspective: agent
created: 1795497592.282331
cue: You write the spawn prompt for a dev-team coder chunk, or a coder stopped mid-chunk (handback too early, usage limit).
---

Rule: the coder's prompt carries the line "Do not hand back before the review has run". A coder that handed back early, or stopped on a usage limit, is resumed with SendMessage to the same agent ("run the review before merging", "check git status, do not redo finished parts"), never respawned.
When: every dev-team chunk spawn; every interrupted chunk.
Why: Chunk 1 handed back before its dev-team:review loop (the review then found 13 findings, 7 applied); with the explicit line it did not recur in Chunks 2-7. A usage-limit stop in Chunk 6 was recovered by SendMessage after the reset with no work lost. Holds the lesson of [antipattern_agent_respawn_instead_of_sendmessage](../../../../../../docs/records/general/decisions/antipattern_agent_respawn_instead_of_sendmessage.md) again.
Evidence: a dev-team run on an app project (its chunk plan is not published).

## Edges

- related: [learning_finished_coder_worktrees_stay_locked_remove_only_after_merge_check_2026_11_24](../../../../../docs/records/workflow/learnings/learning_finished_coder_worktrees_stay_locked_remove_only_after_merge_check_2026_11_24.md)
- confirms: [antipattern_agent_respawn_instead_of_sendmessage](../../../../../../docs/records/general/decisions/antipattern_agent_respawn_instead_of_sendmessage.md)
