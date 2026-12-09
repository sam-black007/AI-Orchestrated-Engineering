# Task management

- **Decomposition:** Master Orchestrator breaks the objective into subtasks,
  marks dependencies, and names the owning specialist per subtask using the
  routing table in `opencode/AGENTS.md`.
- **Ownership:** every file has exactly one writer at a time. Assignment
  happens before launch; a needed file owned by a busy agent becomes a
  sequenced handoff (with a checkpoint file), never a simultaneous race.
- **Tracking:** each subagent session is the living task record — its
  history shows assigned work, progress and outputs. Shared state that must
  outlive a session lives in workspace files (`notes/shared-context.md`,
  per-agent checkpoint files), not duplicated into every context.
- **Validation:** Tester runs the suite, Code Reviewer checks the diff;
  failures return to the owning agent's own session for fixes.

See `docs/agent-management.md` for per-agent views (tasks/outputs/history).
