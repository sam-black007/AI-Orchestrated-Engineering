# AI-Orchestrated Engineering

A reusable **OpenCode** multi-agent orchestration setup: one Master
Orchestrator that decomposes your objective and runs specialist subagents
**in parallel**, each with its own session, responsibilities and files — and
each one you can talk to, instruct and control directly.

This repo packages a real, daily-used OpenCode setup (agents, commands,
skills, orchestrator protocol) so another developer can reproduce the same
workflow in minutes: clone, install OpenCode, run the setup script, add
**your own** provider/model/API key, launch.

> Domain-neutral by design: mechanical engineering, CAD, robotics, software,
> research, electronics — the framework ships no project-specific agents.
> It is independent of any single user's other projects.

## Quick start

```bash
git clone https://github.com/<username>/AI-Orchestrated-Engineering.git
cd AI-Orchestrated-Engineering

# Windows (PowerShell):        .\scripts\install\install-opencode.ps1
# Linux / macOS:               bash scripts/install/install-opencode.sh
# Then install this framework's config (backs up yours first):
# Windows:                     .\scripts\setup\setup.ps1
# Linux/macOS:                 bash scripts/setup/setup.sh

# Configure YOUR provider + API key (env var, never committed):
#   see docs/configuration.md  (AIE_API_KEY, {env:AIE_API_KEY} placeholder)

mkdir <your-project>   # your own project folder (setup only installs config)
cd <your-project> && opencode
# Inside OpenCode:  /orchestrate <a multi-part objective>
```

Full walkthrough: [`INSTALLATION.md`](INSTALLATION.md).

## How it works

```
You -> Master Orchestrator --+-> Frontend Developer (own session, own files)
                             +-> Backend Developer  (own session, own files)
                             +-> CAD Designer       (own session, own files)
                             +-> Tester -> verifies the combined result
          ^-- talk to any agent directly by continuing its session
```

- **Orchestrator** (`opencode/agents/orchestrator.md` + `opencode/AGENTS.md`):
  understands the goal, breaks it into tasks, identifies dependencies and
  file ownership, launches independent specialists in parallel, collects and
  validates results.
- **Parallel subagents**: each specialist is an OpenCode subagent definition
  in `opencode/agents/` (25 packaged roles; add/remove/pin-models freely).
  Independent tasks run concurrently as separate sessions — no artificial
  cap; real limits are your provider/runtime's.
- **Direct agent communication**: every subagent keeps its own conversation
  history and task context. Continue a session to ask questions, give extra
  instructions, request progress or review its work — no need to route
  through the orchestrator, and no workflow restart. Instructions that affect
  shared work surface back to the orchestrator; yours are never overwritten.
- **Independent control**: pause/resume/stop/restart/view tasks, outputs and
  history per agent. Honest detail — OpenCode has no external freeze/kill
  switch, so pause and graceful stop are cooperative (message + checkpoint
  file), forced termination means abandoning the session, and restart is a
  new session seeded from the checkpoint. The full capability table and
  recipes are in [`docs/agent-management.md`](docs/agent-management.md);
  we don't claim controls the runtime can't verify.
- **Context & files**: per-agent task state/history/instructions, shared
  facts in workspace files, one-writer-per-file ownership assigned up front,
  and git as the recovery net. A stopped/abandoned agent stops being
  steered and cannot keep modifying shared files.

## What's inside

```
opencode/            the framework config (installed to ~/.config/opencode)
  AGENTS.md          global orchestrator protocol + specialist routing table
  agents/            25 agent definitions (orchestrator, explorer, reviewer, ...)
  commands/          /orchestrate, /deploy-check, /red-blue-audit, /scan-projects, /sim-check
  skills/            coding-quality, ml-computer-vision, robotics-simulation, webpage-deployment
  configuration/     opencode.json.example (secret-free; {env:AIE_API_KEY} placeholder)
orchestration/       how each mechanism works (parallel, tasks, communication, lifecycle)
templates/           new-agent template, workflows, project configurations
scripts/             install/ (OpenCode), setup/ (config, with backup), validation/
examples/            parallel-execution and multi-agent-workflow walkthroughs
docs/                architecture, configuration, agent-management, troubleshooting, testing
tests/               packaging + fresh-install setup rehearsal
```

**Framework vs user configuration:** agents/commands/skills/protocol are
shared framework config. Provider, models, API keys and machine paths are
*yours* — supplied via environment variables (`AIE_API_KEY`) and your local
`opencode.json`; the repo contains placeholders only, never credentials
(enforced by `scripts/validation/validate.py`).

## Customise it

- **New agent:** copy `templates/agents/new-agent.md` to
  `opencode/agents/<name>.md`, set `name`/`description`/`mode`, optionally pin
  `model:` per agent.
- **Different team:** delete unused agents, edit prompts/responsibilities —
  nothing is hard-coded to a fixed roster.
- **Your project:** add a project-level `AGENTS.md` (template in
  `templates/project-configurations/`) instead of editing shared files.
- **Workflows:** adapt `templates/workflows/` and `examples/`.

See [`docs/configuration.md`](docs/configuration.md).

## Documentation

- [`INSTALLATION.md`](INSTALLATION.md) — prerequisites to running orchestrator
- [`docs/architecture.md`](docs/architecture.md) — how parallel execution,
  sessions and file ownership actually work
- [`docs/configuration.md`](docs/configuration.md) — providers, models, API keys
- [`docs/agent-management.md`](docs/agent-management.md) — per-agent chat and
  lifecycle controls, honestly scoped
- [`docs/troubleshooting.md`](docs/troubleshooting.md)
- [`docs/testing.md`](docs/testing.md) — what was tested, what is partial/blocked

## Validate your install

```bash
python scripts/validation/validate.py
python -m pytest tests -q
```

## Licence

MIT — see [`LICENSE`](LICENSE). Contributions: [`CONTRIBUTING.md`](CONTRIBUTING.md).
