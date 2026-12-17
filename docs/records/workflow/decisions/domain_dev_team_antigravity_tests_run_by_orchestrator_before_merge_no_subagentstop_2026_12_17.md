type: domain
topic: workflow
perspective: agent
created: 1797540658.080157
cue: I am changing the test hook, or running dev-team in a harness that has no SubagentStop.
---

Decision: Antigravity has no SubagentStop, and its Stop payload does not name the agent type, so the test hook cannot fire when a coder stops. The orchestrator runs coder_tests.py --run <workspace> before each merge instead, with the same sha256 approval gate. A checkout outside the trusted roots is accepted only if `git worktree list`, run in a trusted checkout, names it (git never runs in the candidate first), and then only the main checkout's declaration counts. On red the output goes once to the same coder via send_message, then to the user.
Why: Without the stop event there is no hook point, so the run moves to the orchestrator. The gate stays unchanged, so no unapproved command runs. send_message resume was verified live by the Antigravity agent: the coder resumes in the same worktree and branch.
Scope: hooks/coder_tests.py (run, _listed_worktree), CLAUDE.md "The test hook". Extends the hook decision; Claude Code still uses SubagentStop.

## Edges

- related: [domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01](domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01.md)
- related: [domain_dev_team_two_harnesses_the_coder_source_is_antigravity_claude_copy_generated_2026_12_17](domain_dev_team_two_harnesses_the_coder_source_is_antigravity_claude_copy_generated_2026_12_17.md)
