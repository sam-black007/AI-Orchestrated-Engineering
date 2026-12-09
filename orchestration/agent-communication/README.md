# Agent communication

Three channels, deliberately separated:

1. **User <-> one agent (direct chat):** continue that subagent's session.
   It has its own history/context; instructions and feedback land there
   directly, no orchestrator relay and no workflow restart.
2. **User <-> orchestrator:** goals, priorities, and anything affecting
   shared requirements. Direct instructions to an agent that touch shared
   files/dependencies are surfaced to the orchestrator — but never silently
   overwritten by it.
3. **Agent <-> agent:** through workspace files only (specs, shared-context
   notes, outputs, checkpoints), coordinated by the orchestrator. This
   keeps each context lean and makes handoffs inspectable/recoverable in git.

Skills are loaded on demand per domain (routing table in `AGENTS.md`) rather
than preloaded into every session.
