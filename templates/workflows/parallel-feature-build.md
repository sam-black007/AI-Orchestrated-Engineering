# Example workflow: parallel feature build

Goal: add a feature that touches frontend, backend, tests and docs, with no
file owned by two agents at once.

1. Run `/orchestrate add <feature>: frontend in <ui>, API in <service>, tests, docs`.
2. The orchestrator decomposes it and launches independent specialists **in the
   same turn** (e.g. Frontend Developer + Backend Developer in parallel).
3. Each agent works in its own OpenCode subagent session with its own history.
   File ownership rule: one writer per file at a time (see
   `docs/agent-management.md`).
4. Talk to one agent directly by continuing its session — you do not have to
   route everything through the orchestrator.
5. Tester and Code Reviewer verify the combined diff before you merge.

Adapt: replace the example paths with your project layout, add/remove agents
in `opencode/agents/`, and pin models per agent if a task needs a stronger
model (see `docs/configuration.md`).
