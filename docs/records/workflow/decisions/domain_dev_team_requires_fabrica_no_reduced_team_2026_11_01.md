type: domain
topic: workflow
perspective: user
created: 1793560924.750345
cue: I am deciding whether the dev-team plugin may run without Fabrica (no librarian, no anchor-lint) as a reduced team.
---

Decision: The dev-team plugin (github.com/avataristvan/dev-team, repo ~/workspace/ai-architecture/dev-team) requires Fabrica. Without fabrica:librarian / fabrica:anchor-lint the orchestrator stops instead of running a reduced team. Names now: dev-team:dev-team, dev-team:chunk-plan, dev-team:review, dev-team:the-coder; the global copies in ~/.claude are removed.
Why: Memory, the anchor check and the hard stop on contradictions are what the team is built around; a review without them only checks code quality. The decision went optional -> required once: the business briefing said optional, the user reversed it.
Scope: dev-team plugin dependencies. Evidence: dev-team commit 2fd672c. Records that still name ai-mem:anchor-lint should read fabrica:anchor-lint.

## Edges

- confirms: [domain_dev_team_own_plugin_packaging_2026_10_13](domain_dev_team_own_plugin_packaging_2026_10_13.md)
- related: [domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01](domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01.md)
- related: [domain_dev_team_own_plugin_ai_mem_ships_record_parts_2026_10_12](../../../../../fabrica/docs/records/architecture/decisions/domain_dev_team_own_plugin_ai_mem_ships_record_parts_2026_10_12.md)
