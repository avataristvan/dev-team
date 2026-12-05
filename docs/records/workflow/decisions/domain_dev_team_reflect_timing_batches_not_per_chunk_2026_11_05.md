type: domain
topic: workflow
perspective: user
created: 1793904422.060748
valid_until: 1796498542.852933
cue: I am deciding when a dev-team orchestrator hands record candidates to the archivist or runs /fabrica:reflect.
---

Decision: After each chunk the orchestrator only collects candidates into chunks.md (a reverted chunk's candidates are dropped). Optionally it spawns the archivist directly after a batch of parallel chunks. /fabrica:reflect runs at the end of the undertaking, mid-plan only when the session will not continue the plan (reflect writes FOCUS). Not per chunk.
Why: The archivist consolidates better over batches. The user's goal is that the orchestrator gets records written autonomously when it runs several chunks at once. The rule itself is Fabrica's (handoff protocol §4, added 2026-11-05, uncommitted there); dev-team points to it. Agent reading, unverified: in the 30-chunk weekend plan the effective part was the per-chunk gate, not the archivist run.
Scope: dev-team/skills/dev-team/SKILL.md "Handing candidates to the archivist".

## Edges

- related: [learning_large_chunk_plan_held_over_one_weekend_2026_10_12](../../../../../docs/records/workflow/learnings/learning_large_chunk_plan_held_over_one_weekend_2026_10_12.md)
- related: [domain_dev_team_plan_is_file_in_docs_plans_orchestrator_writes_progress_2026_11_05](domain_dev_team_plan_is_file_in_docs_plans_orchestrator_writes_progress_2026_11_05.md)
- related: [pattern_reflect_between_chunks](../../../../../fabrica/docs/records/general/decisions/pattern_reflect_between_chunks.md)
- superseded_by: [domain_dev_team_reflects_once_after_final_review_no_archivist_spawn_2026_12_05](domain_dev_team_reflects_once_after_final_review_no_archivist_spawn_2026_12_05.md)
