# Agent management: controlling individual agents in OpenCode

Every specialist runs as its own OpenCode session. Use that session directly —
you never have to route everything through the Master Orchestrator.

## Capability table (honest)

| Capability | Support | How it actually works |
|---|---|---|
| Run many agents in parallel | ✅ Native | Orchestrator launches independent subagents in the same turn (`/orchestrate`) |
| Direct chat with one agent | ✅ Native | Continue that agent's session; it keeps its own history and task context |
| Send additional instructions | ✅ Native | Follow-up message to that session; no workflow restart |
| Request progress update | ✅ Native | Ask the session "status so far"; it reports from its own context |
| Pause | ⚠️ Cooperative | Message the agent: pause after current step and write a checkpoint note. OpenCode has no external freeze switch, so this relies on the agent complying at the next step boundary |
| Resume | ✅ (after cooperative pause) | Message the same session "continue" — context is intact |
| Graceful stop | ⚠️ Cooperative | Instruct: finish current step, checkpoint to a file (task state, done, next), stop. Current tool call may complete first |
| Forced termination | ⚠️ Partial | No external kill in the chat tool. Distinguish deliberately: *graceful stop* = agent checkpoints then stops; *forced abandon* = you stop steering that session (in-flight tool call finishes or aborts per runtime). Never claim a hard kill you didn't observe |
| Restart | ✅ New seeded session | Start a fresh session for the same role with a seed prompt (below). Completed outputs on disk are preserved |
| View assigned tasks | ✅ | The session's own history + the orchestrator's task breakdown |
| View generated outputs | ✅ | Workspace files the agent produced (its assigned files) |
| View execution history | ✅ | That session's conversation/tool history |

## Recipes

**Pause / resume one agent (others unaffected)**

> To <Agent>: pause after your current step. Write `notes/checkpoint-<agent>.md`
> with: task, completed items, current step, next step, open questions. Then stop
> and wait.

Resume by continuing the same session: "continue from checkpoint".

**Graceful stop**

> Finish your current step only. Update the checkpoint file, list files you
> own that are incomplete, then stop. Do not start new work.

**Forced termination (abandon)**

Stop using that session. Tell the orchestrator the agent is abandoned and
which files it owned, so ownership can be reassigned. Inspect its partial
edits before the next owner touches them — a stopped agent cannot continue
modifying files once you stop steering it, but do not assume a mid-write
tool call left files clean; check with `git status`/`git diff`.

**Restart with preserved work**

New session, seed prompt:

> You are taking over the <role> task. Read `notes/checkpoint-<agent>.md` and
> the files listed there. Completed work is done — do not redo it. Continue
> from "next step".

## Direct instructions vs orchestrator instructions

Your direct instruction to an agent goes to its session only. If it affects
shared files, dependencies or other agents' work, say so in the message (or
the agent surfaces it) and the orchestrator gets that update via its
notifications/results — but the orchestrator never silently overwrites your
direct instruction. Shared facts belong in workspace files
(e.g. `notes/shared-context.md`) that every agent reads, not in duplicated
paste-everywhere context.

## File ownership (conflict prevention)

1. Orchestrator assigns each file one owner agent before work starts.
2. Only the owner edits its files; others read or request changes through
   the orchestrator.
3. Dependent edits are sequenced handoffs, ideally with a checkpoint file
   between owners, and your project should be under git so any mistake is
   recoverable (`git diff`, `git checkout -- <file>`).

### Lifecycle at a glance

```mermaid
stateDiagram-v2
    [*] --> Running: task assigned
    Running --> Paused: cooperative pause + checkpoint
    Paused --> Running: resume message
    Running --> Stopped: cooperative stop (finish step, checkpoint)
    Stopped --> Running: restart: new session seeded from checkpoint
    Running --> Abandoned: forced termination (stop steering session)
    Abandoned --> Running: new session from checkpoint
    Running --> Completed: task done
    Completed --> [*]
```

### Advanced: one git worktree per agent

For heavy parallel work on the same repo, give each agent its own
[git worktree](https://git-scm.com/docs/git-worktree) so edits can never
collide on disk:

```bash
git worktree add ../wt-frontend -b agent/frontend
git worktree add ../wt-backend  -b agent/backend
# point each agent session at its worktree, merge its branch when done
git worktree remove ../wt-frontend
```

Combine with the one-writer rule above: worktrees isolate *where* agents
write, ownership still decides *what* they may change. Clean up worktrees
when the branch is merged (`git worktree list` shows active ones).
