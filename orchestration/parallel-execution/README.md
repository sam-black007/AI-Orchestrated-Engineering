# Parallel execution

OpenCode runs each subagent as its own background session. The mechanism is
simple and is the core rule in `opencode/AGENTS.md`: **emit all independent
`subagent` calls in the same turn** (never one-by-one sequentially), with
disjoint file ownership per agent.

- Independent tasks (disjoint files) → launch together, genuinely concurrent.
- Dependent tasks → sequenced by the orchestrator; the later agent starts
  from the earlier agent's outputs/checkpoint file.
- No artificial cap on agent count in this framework. Practical limits are
  your provider's rate/concurrency limits and your machine — documented
  honestly rather than hidden.

Walkthrough: `examples/parallel-execution/`.
