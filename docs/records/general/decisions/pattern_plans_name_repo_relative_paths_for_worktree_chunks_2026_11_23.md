type: pattern
topic: general
perspective: tech-lead
created: 1795389984.542866
cue: You write a chunk plan or coder prompt for a worktree-isolated agent and are about to name files by absolute path.
---

Rule: Plans for worktree chunks name files by repo-relative path, never by the main checkout's absolute path.
When: Writing dev-team plans or prompts for isolation: "worktree" agents.
Why: A scope naming a main-checkout absolute path makes the agent edit the main checkout, and the edit slips past the worktree's diff-stat check. Related guard behaviour seen in Chunk 5: the worktree guard refuses a whole Bash command if any part has `git -C <main checkout>`.