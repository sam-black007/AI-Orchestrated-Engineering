---
description: Write a checkpoint/handoff file for an agent so its work can be paused, stopped, or resumed in a fresh session.
agent: Master Orchestrator
subtask: false
---
Write a checkpoint file for the agent named in $ARGUMENTS (or, if none/the
current agent is meant, state which agent you mean before writing).

Save it to `.opencode/handoffs/<agent-slug>.md` in the project with:
- Agent name and original task
- Status: done steps, current step, what is blocked and why
- Files created/modified (exact paths) and their current state
- Key decisions and instructions from the user that must not be lost
- Exact next steps for a fresh session to continue this work

Keep it factual and compact. This file is the resume point: after writing it,
confirm the path and summarise what a restarted session needs to know.
