# Parallel execution example

Run `/orchestrate` with an objective that has independent parts, for example:

> Build a small dashboard page for the service in `./service`: UI in
> `./service/ui`, API endpoint in `./service/api`, tests in `./service/tests`.
> Keep file ownership separate per agent.

Expected behaviour (this is the author's daily workflow):

1. The Master Orchestrator decomposes the objective and identifies
   dependencies (tests depend on the API shape; UI and API can proceed in
   parallel once the contract is fixed).
2. Frontend Developer and Backend Developer are launched **in the same turn**
   as separate subagent sessions — genuinely concurrently, each the sole
   writer of its files.
3. You can open either agent's session and chat with it directly (progress,
   extra instructions) without disturbing the other.
4. Tester verifies the combined result; Code Reviewer reviews the diff.

If a part turns out to depend on another's output, the orchestrator sequences
it instead of letting two agents race on the same files. See
`docs/agent-management.md` for pause/stop/restart semantics per layer.
