type: domain
topic: workflow
perspective: user
created: 1791928683.810579
cue: I am deciding which plugin a dev-team agent, skill or command belongs in
---

Decision: dev-team becomes its own plugin (home ~/workspace/ai-architecture) with dev-team, chunk-plan, the-coder and `dev-team:review`. ai-mem ships only the record-facing parts (`ai-mem:anchor-lint`, librarian, archivist, handoff-protocol, reflect). dev-team depends on ai-mem, never the reverse. Interim: `dev-team-review` as a global user skill under ~/.claude/skills/; the plugin packaging repoints it to `ai-mem:anchor-lint`.
Why: Plugin namespaces make the split readable. Split out of the ai-mem record [domain_dev_team_own_plugin_ai_mem_ships_record_parts_2026_10_12](../../../../../fabrica/docs/records/architecture/decisions/domain_dev_team_own_plugin_ai_mem_ships_record_parts_2026_10_12.md), which keeps only ai-mem's side.
Scope: plugin packaging of the user's dev team. The interim name rests on an unverified assumption, see todo_verify_local_skills_can_have_namespace_2026_10_12.

## Edges

- derived_from: [domain_review_is_skill_in_dev_team_2026_10_13](domain_review_is_skill_in_dev_team_2026_10_13.md)
- related: [domain_briefing_interviewer_own_plugin_optional_ai_mem_2026_10_21](../../../../../briefing-interviewer/docs/records/interviewer/decisions/domain_briefing_interviewer_own_plugin_optional_ai_mem_2026_10_21.md)
- related: [domain_plugin_renamed_fabrica_package_and_cli_keep_names_2026_10_31](../../../../../fabrica/docs/records/architecture/decisions/domain_plugin_renamed_fabrica_package_and_cli_keep_names_2026_10_31.md)
- related: [domain_dev_team_requires_fabrica_no_reduced_team_2026_11_01](domain_dev_team_requires_fabrica_no_reduced_team_2026_11_01.md)
- related: [domain_dev_team_two_harnesses_the_coder_source_is_antigravity_claude_copy_generated_2026_12_17](domain_dev_team_two_harnesses_the_coder_source_is_antigravity_claude_copy_generated_2026_12_17.md)
