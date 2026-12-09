# Examples

## Parallel execution (`parallel-execution/`)

One objective, several independent agents at once. The orchestrator emits all
independent subagent calls in a single turn instead of waiting task-by-task.

## Multi-agent workflow (`multi-agent-workflow/`)

A dependent chain: research/explore → implement → test → review, where each
stage consumes the previous stage's output through the shared workspace files.

Both examples are prompts/workflows for *your* OpenCode setup — no extra
runtime is required. See `docs/architecture.md` for how sessions, direct chat
and file ownership actually work.
