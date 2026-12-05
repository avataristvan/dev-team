type: domain
topic: workflow
perspective: user
created: 1796498527.9091
cue: I am changing when a dev-team run hands record candidates to the archivist or runs /fabrica:reflect.
---

Decision: A dev-team run reflects once, after the final review. Per chunk the orchestrator only collects candidates into chunks.md, in reflect's candidate format. The dev-team spawns no archivist itself, neither per chunk nor per batch. Mid-plan reflect only when the session will not continue the plan. The user agreed to this joint proposal of dev-team, Fabrica and dev-team orchestrator sessions.
Why: The final review can still refute a chunk's decision, and reverted chunks drop out. The archivist dedupes across chunks (in one project run it merged three candidates from two chunks into one record). Records written mid-run dirty the main checkout that the base check wants clean. Weighed and rejected: a direct archivist call per chunk (the user would have been fine with it; it spreads the work and attributes evidence better) and the former optional call after a batch of parallel chunks. Open tension: an earlier learning credits a reflect after every chunk with holding a large plan.
Scope: the dev-team plugin. Evidence: skills/dev-team/SKILL.md "Closing the run".

## Edges

- supersedes: [domain_dev_team_reflect_timing_batches_not_per_chunk_2026_11_05](domain_dev_team_reflect_timing_batches_not_per_chunk_2026_11_05.md)
- related: [domain_dev_team_plan_is_file_in_docs_plans_orchestrator_writes_progress_2026_11_05](domain_dev_team_plan_is_file_in_docs_plans_orchestrator_writes_progress_2026_11_05.md)
- related: [learning_large_chunk_plan_held_over_one_weekend_2026_10_12](../../../../../docs/records/workflow/learnings/learning_large_chunk_plan_held_over_one_weekend_2026_10_12.md)
