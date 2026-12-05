type: domain
topic: workflow
perspective: agent
created: 1793904421.30391
cue: I am changing the chunk-plan or dev-team skills, or resuming a chunk plan after the context was lost.
---

Decision: A dev-team plan is a file, <area>/docs/plans/<slug>/chunks.md (plus brief.md if the briefing interviewer wrote one), with Status and Base per chunk. The planner returns only the path, one line per chunk and a [retro]. Only the orchestrator writes progress; coders read the plan by absolute main-checkout path and never edit it.
Why: Fabrica plan P5b. Subagents in worktrees cannot write the main checkout, and a plan on disk survives context loss: it is resumed at the first chunk not done. This realises the earlier backlog item "chunk-plan writes plan to docs", via docs/plans/<slug>/ instead of docs/plan_<topic>.md.
Scope: dev-team/skills/chunk-plan/SKILL.md "Output" and dev-team/skills/dev-team/SKILL.md. Source: a Fabrica review (agent).

## Edges

- related: [domain_chunk_plan_carries_all_boundary_anchors_2026_10_12](domain_chunk_plan_carries_all_boundary_anchors_2026_10_12.md)
- related: [domain_dev_team_reflect_timing_batches_not_per_chunk_2026_11_05](domain_dev_team_reflect_timing_batches_not_per_chunk_2026_11_05.md)
- related: [domain_dev_team_reflects_once_after_final_review_no_archivist_spawn_2026_12_05](domain_dev_team_reflects_once_after_final_review_no_archivist_spawn_2026_12_05.md)
- related: [domain_dev_team_run_closes_with_one_docs_only_commit_by_orchestrator_2026_12_05](domain_dev_team_run_closes_with_one_docs_only_commit_by_orchestrator_2026_12_05.md)
