type: pattern
topic: general
perspective: the-coder
created: 1788611255.371229
cue: I spawned a subagent (reviewer, planner) asynchronously and am tempted to sleep or ping while it runs.
---

Update: the async-polling anti-pattern (see dont-poll-while-waiting-for-async-subagent) is fixed at the source in the dev-team plugin, not just noted as a lesson. `agents/the-coder.md` has a "Spawning Sub-Agents" section (applies whenever the coder invokes the reviewer or any other Agent-tool sub-call): spawn, then STOP, no sleep/Bash wait loops, no status pings; react only to the real task-notification. `skills/dev-team/SKILL.md` repeats it in the coder prompt template (review step) and for the planner spawn. The plugin is the one source; edit it there, not in deployed copies.
