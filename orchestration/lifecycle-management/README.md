# Lifecycle management

Per-agent controls in native OpenCode (full table + recipes in
`docs/agent-management.md`):

- **Direct chat / instructions / progress:** continue the agent's session. ✅ native
- **Pause:** cooperative — instruct the agent to finish its current step,
  write a checkpoint file, and wait. There is no runtime freeze switch. ⚠️
- **Resume:** message the same session to continue from its checkpoint. ✅
- **Graceful stop:** finish current step → checkpoint → stop; ownership
  returns to the orchestrator. ⚠️ cooperative
- **Forced termination:** abandon the session (stop steering it). Distinct
  from graceful stop; an in-flight tool call may finish/abort per runtime —
  inspect its files before reassigning ownership. ⚠️ partial
- **Restart:** new session for the same role, seeded with the checkpoint
  file + completed outputs (which are preserved, never redone). ✅
- **Stopped agents** cannot keep modifying shared files: once a session is
  stopped/abandoned it receives no further steering, and its owned files are
  treated as frozen until a single new owner is assigned.

We do not claim stronger lifecycle guarantees than the runtime provides.
