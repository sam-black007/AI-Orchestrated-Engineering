# Architecture

## What this is

A packaged, working **OpenCode** multi-agent setup: a Master Orchestrator
(primary agent) plus 25 role-specialist subagents, 7 slash commands and 4
skills, installed into your OpenCode config directory. It reproduces the
author's day-to-day workflow: decompose a goal, run specialists in parallel,
talk to any one of them directly, and verify outputs before merge.

There is no separate runtime to learn: OpenCode itself is the runtime, and
your terminal/editor session is the interface. See
`docs/agent-management.md` for exactly which per-agent controls OpenCode
supports natively and which are cooperative.

## How parallel execution actually works

```
You --> Master Orchestrator (primary agent, agents/orchestrator.md)
          |  decomposes goal, identifies dependencies + file ownership
          +-> Frontend Developer -- session A --> ui files (sole writer)
          +-> Backend Developer  -- session B --> service files (sole writer)
          +-> CAD Designer       -- session C --> cad files (sole writer)
          +-> Tester             -- session D --> verifies combined output
          ^
          +-- direct chat: continue any one session (A/B/C/D) yourself
```

```mermaid
sequenceDiagram
    actor You
    participant O as Master Orchestrator
    participant A as Specialists (parallel)
    participant T as Tester
    You->>O: /orchestrate goal
    O->>O: decompose + assign file ownership
    par parallel sessions
        O->>A: frontend task (sole writer: ui/)
        O->>A: backend task (sole writer: api/)
        O->>A: CAD task (sole writer: cad/)
    end
    You->>A: direct chat / extra instruction
    A-->>O: results + outputs
    O->>T: verify combined output
    T-->>You: consolidated result
```

- **Parallelism is real**: the orchestrator emits all independent subagent
  calls in one turn; OpenCode runs them as separate background sessions.
- **Each subagent has its own session** with its own conversation history and
  task context. Continuing a session is how you chat with that agent directly,
  give mid-task instructions, or ask for progress — without going through the
  orchestrator.
- **Shared context** travels through workspace files (specs, notes, outputs)
  and through the orchestrator, which sees every subagent's result. Agents
  keep per-agent context lean and write shared facts to files instead of
  duplicating large context everywhere.
- **File safety** comes from task ownership + version control: the
  orchestrator assigns each file a single owner agent; conflicts are
  dependencies to sequence, not races to win. Git in your project workspace
  is the recovery net if anything goes wrong.

## Components

| Piece | In this repo | Installed to |
|---|---|---|
| Global orchestrator protocol | `opencode/AGENTS.md` | `~/.config/opencode/AGENTS.md` |
| 25 agent definitions | `opencode/agents/*.md` | `~/.config/opencode/agents/` |
| 7 commands (`/orchestrate`, ...) | `opencode/commands/*.md` | `~/.config/opencode/commands/` |
| 4 skills | `opencode/skills/*/SKILL.md` | `~/.config/opencode/skills/` |
| Config template (no secrets) | `opencode/configuration/opencode.json.example` | `~/.config/opencode/opencode.json` |

(Windows: `%USERPROFILE%\.config\opencode` instead of `~/.config/opencode`.)

## Design rules (from the author's AGENTS.md)

1. Small task -> do it directly. Multi-file/domain task -> delegate to the
   named specialist(s), in parallel when independent.
2. Skills load on demand per domain; the routing table in `AGENTS.md` maps
   domain -> agent + skill.
3. Verify before reporting: typecheck/lint/tests or an explicit smoke check.
4. Never log or commit `.env` files, API keys or credentials.

Mechanism detail lives in `orchestration/` (orchestrator, parallel execution,
task management, agent communication, lifecycle) — each file points at the
real config that implements it.
