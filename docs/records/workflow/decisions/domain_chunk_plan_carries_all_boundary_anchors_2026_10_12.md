type: domain
topic: workflow
perspective: user
created: 1791788120.578081
cue: I am writing a chunk-plan entry and listing which decisions or todos the coder must respect
---

Decision: Chunk-plan entries carry every anchor that draws a boundary for the chunk (decisions, restricting todos, patterns that apply while working), gathered from the librarian at planning time. At agent level records act like a linter: deterministic, fire on a concrete violation, never push content.
Why: An agent in a fresh session is blind; everything happens for the first time. In one chunk the plan's "Decisions:" line missed the anchors that actually guided the coder; only the orchestrator's librarian call supplied them. This is distinct from the retired content push ([arch_decision_pretool_push_removed_2026_09_12](../../../../../fabrica/docs/records/architecture/decisions/arch_decision_pretool_push_removed_2026_09_12.md)): the anchors travel in the plan, nothing is injected at tool time.
Scope: /chunk-plan (spec lists all anchors, not only decisions), the-coder chunk start, and the anchor list the reviewer checks ([domain_review_is_skill_with_anchor_lint_agent_2026_10_12](../../../../../fabrica/docs/records/workflow/decisions/domain_review_is_skill_with_anchor_lint_agent_2026_10_12.md)). Extends [domain_why_travels_with_chunk_spec_2026_10_10](../../../../../fabrica/docs/records/architecture/decisions/domain_why_travels_with_chunk_spec_2026_10_10.md) from decisions to all anchors.

## Edges

- related: [learning_large_chunk_plan_held_over_one_weekend_2026_10_12](../../../../../docs/records/workflow/learnings/learning_large_chunk_plan_held_over_one_weekend_2026_10_12.md)
- related: [domain_why_travels_with_chunk_spec_2026_10_10](../../../../../fabrica/docs/records/architecture/decisions/domain_why_travels_with_chunk_spec_2026_10_10.md)
- related: [domain_dev_team_plan_is_file_in_docs_plans_orchestrator_writes_progress_2026_11_05](domain_dev_team_plan_is_file_in_docs_plans_orchestrator_writes_progress_2026_11_05.md)
