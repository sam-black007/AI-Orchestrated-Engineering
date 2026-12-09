---
description: Resume an agent from its checkpoint file in a new seeded session (OpenCode restart recipe).
agent: Master Orchestrator
subtask: false
---
Resume the agent from its checkpoint file `.opencode/handoffs/<agent-slug>.md`
(named in $ARGUMENTS; if no name is given, list the available checkpoint
files and ask which one).

1. Read the checkpoint file completely first.
2. Verify the files it lists still exist; report any that are missing before
   continuing.
3. Start a NEW session for the same specialist role, seeded with: the
   checkpoint contents, the original task, and the exact next steps.
   Completed steps are preserved — do not redo them.
4. Before modifying anything, confirm the one-writer file ownership from the
   checkpoint still holds.

Never claim the old session was frozen or revived: in OpenCode a restart is
a new session seeded from the checkpoint file. Say so plainly in your reply.
