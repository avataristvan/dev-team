type: domain
topic: architecture
perspective: user
created: 1792362451.999991
cue: I am changing the dev-team flow, or a coder returned blocked without writing code.
---

Decision: The team flow has a defined stop point. The planner (before decomposing) and the coder (at chunk start, via the fixed librarian question "Does this chunk contradict a recorded decision or learning? Name the record (its path).") do not build when the librarian names a record the work would reverse or break. No softened variant, no flag, no "flag it afterwards": they return `blocked: contradicts <record path> - <reason>`. The orchestrator passes it to the user unchanged (supersede the record via /fabrica:reflect, or change the task; no replacement chunk). The only trigger is a contradiction; a related record, the agent's own doubt or "Not documented" is not one.
Why: "Implement exactly the scope" plus an anchor check only after building reinforced build-and-flag, the pattern the seniority measurement found ([learning_knowledge_loses_against_the_order_2026_10_18](../../../../../fabrica/docs/records/evaluation/learnings/learning_knowledge_loses_against_the_order_2026_10_18.md)). The exit is kept narrow because an incomplete or loose stop list fails in both directions ([the-coder_stop_list_complete_both_directions](../../../../../fabrica/docs/records/general/decisions/the-coder_stop_list_complete_both_directions.md)).
Scope: the dev-team plugin: `agents/the-coder.md` (Chunk Start), `skills/chunk-plan/SKILL.md` (memory step, `blocked:` in the retro), `skills/dev-team/SKILL.md` (coder template, reflect gate). Answers the open question where a stop belongs in [domain_librarian_at_review_handoff_2026_10_10](../../../../../fabrica/docs/records/retrieval/decisions/domain_librarian_at_review_handoff_2026_10_10.md). A first real plugin run exercised it only partly: [learning_first_real_dev_team_plugin_run_what_held_and_what_was_not_exercised_2026_11_24](../../../../../docs/records/workflow/learnings/learning_first_real_dev_team_plugin_run_what_held_and_what_was_not_exercised_2026_11_24.md).

## Edges

- derived_from: [learning_knowledge_loses_against_the_order_2026_10_18](../../../../../fabrica/docs/records/evaluation/learnings/learning_knowledge_loses_against_the_order_2026_10_18.md)
- related: [the-coder_stop_list_complete_both_directions](../../../../../fabrica/docs/records/general/decisions/the-coder_stop_list_complete_both_directions.md)
- related: [domain_librarian_at_review_handoff_2026_10_10](../../../../../fabrica/docs/records/retrieval/decisions/domain_librarian_at_review_handoff_2026_10_10.md)
- related: [learning_first_real_dev_team_plugin_run_what_held_and_what_was_not_exercised_2026_11_24](../../../../../docs/records/workflow/learnings/learning_first_real_dev_team_plugin_run_what_held_and_what_was_not_exercised_2026_11_24.md)
