type: domain
topic: workflow
perspective: agent
created: 1797540657.681588
cue: I am editing the-coder, adding an agent to dev-team, or porting another plugin to Antigravity.
---

Decision: dev-team runs in two harnesses, Claude Code and Antigravity. agents/the-coder.md is the single source and uses Antigravity's frontmatter (tools: [...] with Antigravity's native tool names, claude-model, claude-color, subagent/mainAgent). scripts/sync_claude_agents.py generates claude-agents/the-coder.md for Claude Code, and .claude-plugin/plugin.json names it in "agents". The same pattern as Fabrica's.
Why: Antigravity loads agents only from agents/ and rejects unknown tool names at run time, not at validation, so the file cannot carry Claude Code's tool names. In Claude Code the "agents" manifest field replaces the default agents/ scan (plugins reference), so the Antigravity file is not loaded twice. The alternative, two hand-kept agent files, drifts (see the earlier dual-representation anti-pattern for the-coder).
Scope: every agent in the dev-team plugin; any plugin ported to Antigravity. Evidence: scripts/sync_claude_agents.py, .claude-plugin/plugin.json, CLAUDE.md "Two harnesses". The Antigravity side was checked live by the Antigravity agent working as stakeholder.

## Edges

- related: [domain_dev_team_own_plugin_packaging_2026_10_13](domain_dev_team_own_plugin_packaging_2026_10_13.md)
- related: [domain_dev_team_antigravity_isolation_checks_clean_main_checkout_not_baseref_2026_12_17](domain_dev_team_antigravity_isolation_checks_clean_main_checkout_not_baseref_2026_12_17.md)
- related: [domain_dev_team_antigravity_tests_run_by_orchestrator_before_merge_no_subagentstop_2026_12_17](domain_dev_team_antigravity_tests_run_by_orchestrator_before_merge_no_subagentstop_2026_12_17.md)
