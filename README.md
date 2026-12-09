# AI-Orchestrated Engineering

> **One goal in. A whole team of specialists working in parallel.**
> A reusable [OpenCode](https://opencode.ai) multi-agent orchestration setup —
> a Master Orchestrator that decomposes your objective, runs specialist
> subagents concurrently, and lets you talk to, instruct, and control each
> agent directly.

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![OpenCode](https://img.shields.io/badge/Built%20for-OpenCode-blueviolet)
![Agents](https://img.shields.io/badge/Specialist%20agents-25-green)
![Version](https://img.shields.io/badge/Version-0.2.0-orange)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)
[![CI](https://github.com/sam-black007/AI-Orchestrated-Engineering/actions/workflows/ci.yml/badge.svg)](https://github.com/sam-black007/AI-Orchestrated-Engineering/actions/workflows/ci.yml)

---

## Why this exists

Working with AI on real engineering tasks hits a wall fast: one conversation
juggling frontend, backend, CAD, tests, and deployment — context gets muddy,
files get overwritten, and nothing runs in parallel.

This framework packages a **real, daily-used OpenCode setup** into a portable
repository, so another developer can reproduce the same workflow in minutes:

1. **Clone** the repo
2. **Install** OpenCode + this config (one script, automatic backup)
3. **Configure your own** provider, models, and API key (env var, never committed)
4. **Launch** the orchestrator and describe your goal
5. **Watch specialists work in parallel** — then chat with any of them directly

No credentials, personal paths, or machine-specific settings ship in this
repo — only placeholders. Send your own keys via environment variables.

> **Domain-neutral by design.** Engineering, CAD, robotics, software,
> research, electronics — no project-specific agents, no dependencies on
> other projects. Bring your domain; add your own agents.

---

## ✨ Features

| Feature | What you get |
|---|---|
| 🎼 **Master Orchestrator** | Breaks objectives into tasks, finds dependencies & file ownership, launches agents in parallel, collects and validates results |
| 👥 **25 specialist agents** | Frontend, backend, CAD, robotics, ROS 2, embedded, ML/CV, DevOps, security (red + blue), tester, reviewer, and more — add, remove, or re-role any of them |
| ⚡ **True parallel execution** | Independent specialists run concurrently as separate sessions — no artificial agent cap; real limits are your provider/runtime |
| 💬 **Direct agent chat** | Continue any agent's own session: ask questions, give instructions, request progress, review its work — without routing through the orchestrator or restarting the workflow |
| 🎛️ **Independent control** | Pause, resume, stop, restart, view tasks / outputs / history per agent — control one without interrupting the rest (honestly scoped, see [Agent management](docs/agent-management.md)) |
| 🔒 **Safe file coordination** | Per-agent task state + one-writer-per-file ownership assigned up front, shared facts in workspace files, git as the recovery net |
| 🧩 **Commands & skills** | `/orchestrate`, `/deploy-check`, `/red-blue-audit`, `/scan-projects`, `/sim-check`, `/checkpoint`, `/handoff` + quality skills for coding, ML/CV, robotics/simulation, web deployment |
| 🆓 **Free to run** | Local models (Ollama, no key at all) and free-tier cloud options documented — a paid key is optional, never required ([guide](docs/free-providers.md)) |
| 🛡️ **Credential-free by enforcement** | Placeholder-only secrets; `scripts/validation/validate.py` fails the build if a real key, personal path, or email ever slips in |
| 🔧 **Fully customisable** | Per-agent model pinning, new-agent template, workflow templates, project-level `AGENTS.md` — the roster is a starting point, not a cage |

---

## 🆕 New in 0.2.0

- **Free to run** — local Ollama or free-tier models; a paid key is optional ([guide](docs/free-providers.md))
- **`/checkpoint` + `/handoff`** — save and resume agent work across sessions, honestly scoped
- **CI on every push** — validation + tests on Ubuntu, Windows & macOS (badge above)
- **Visual docs** — architecture, sequence & lifecycle diagrams, plus a ready-to-run `doctor` check

Full notes: [`CHANGELOG.md`](CHANGELOG.md) · [GitHub release v0.2.0](https://github.com/sam-black007/AI-Orchestrated-Engineering/releases/tag/v0.2.0)

---

## 🚀 Quick start

```bash
git clone https://github.com/sam-black007/AI-Orchestrated-Engineering.git
cd AI-Orchestrated-Engineering

# 1. Install OpenCode
#    Windows (PowerShell):        .\scripts\install\install-opencode.ps1
#    Linux / macOS:               bash scripts/install/install-opencode.sh

# 2. Install this framework's config (backs up yours first — never overwrites
#    an existing opencode.json without -Force / --force)
#    Windows:                     .\scripts\setup\setup.ps1
#    Linux/macOS:                 bash scripts/setup/setup.sh

# 3. Configure YOUR provider + API key (environment variable, never committed)
#    See docs/configuration.md — or run fully free/local (no key) via
#    docs/free-providers.md

# 4. Launch in your own project
mkdir <your-project>
cd <your-project> && opencode
# Inside OpenCode:  /orchestrate <a multi-part objective>
```

Full walkthrough (prerequisites, providers, troubleshooting):
[`INSTALLATION.md`](INSTALLATION.md)

**Validate your install:**

```bash
python scripts/validation/validate.py   # secret scan + structure checks
python -m pytest tests -q               # packaging + fresh-install rehearsal
```

---

## 🧭 How it works

```mermaid
flowchart TD
    You(["You: describe the goal"]) --> Orch["Master Orchestrator<br/>decompose · dependencies · file ownership"]
    Orch --> FE["Frontend Developer"]
    Orch --> BE["Backend Developer"]
    Orch --> CAD["CAD Designer"]
    Orch --> ROB["Robotics Engineer"]
    FE --> T["Tester verifies"]
    BE --> T
    CAD --> T
    ROB --> T
    T --> Done(["Consolidated result"])
    You -.->|direct chat, extra instructions| FE
    You -.->|direct chat, extra instructions| BE
    You -.->|direct chat, extra instructions| CAD
    You -.->|direct chat, extra instructions| ROB
```

![Illustrative orchestration session](docs/assets/orchestrate-session.svg)

- **Orchestrator** (`opencode/agents/orchestrator.md` + `opencode/AGENTS.md`):
  understands the goal, breaks it into tasks, identifies dependencies and
  file ownership, launches independent specialists in parallel, collects and
  validates results.
- **Parallel subagents**: 25 packaged roles in `opencode/agents/`. Independent
  tasks run concurrently as separate sessions.
- **Direct communication**: every subagent keeps its own conversation history
  and task context. Instructions that affect shared work surface back to the
  orchestrator; yours are never overwritten.
- **Independent control — the honest version:** OpenCode has no external
  freeze/kill switch, so pause and graceful stop are cooperative (message +
  checkpoint file), forced termination means abandoning the session, and
  restart is a new session seeded from the checkpoint. We document exactly
  what the runtime can verify — see
  [`docs/agent-management.md`](docs/agent-management.md).
- **Context & files:** per-agent state/history/instructions, shared facts in
  workspace files, one-writer-per-file ownership, git as recovery. A
  stopped/abandoned agent stops being steered and cannot keep modifying
  shared files.

Deeper dive: [`docs/architecture.md`](docs/architecture.md) ·
mechanism notes in [`orchestration/`](orchestration/)

---

## 📁 What's inside

```
opencode/            the framework config (installed to ~/.config/opencode)
  AGENTS.md          global orchestrator protocol + specialist routing table
  agents/            25 agent definitions (orchestrator, explorer, reviewer, …)
  commands/          /orchestrate · /deploy-check · /red-blue-audit ·
                     /scan-projects · /sim-check · /checkpoint · /handoff
  skills/            coding-quality · ml-computer-vision ·
                     robotics-simulation · webpage-deployment
  configuration/     opencode.json.example (secret-free; {env:AIE_API_KEY})
orchestration/       how each mechanism works (parallel, tasks, comms, lifecycle)
templates/           new-agent template · workflow templates · project configs
scripts/             install/ (OpenCode) · setup/ (config + backup) · validation/
examples/            parallel-execution & multi-agent-workflow walkthroughs
docs/                architecture · configuration · free-providers ·
                     agent-management · troubleshooting · testing
tests/               packaging checks + fresh-install setup rehearsal
```

**Framework vs user configuration:** agents, commands, skills, and the
orchestrator protocol are shared framework config. Provider, models, API
keys, and machine paths are *yours* — via environment variables
(`AIE_API_KEY`) and your local `opencode.json`. The repo contains
placeholders only, never credentials (enforced by the validator).

---

## 👥 The specialist roster

A starting team you can reshape freely:

| Area | Agents |
|---|---|
| **Core** | Master Orchestrator · Codebase Explorer · Software Architect · Code Reviewer · Tester |
| **Software** | Frontend Developer · Backend Developer · Python Developer · C++ Developer · UI UX Designer · DevOps Engineer · Web Deployer |
| **Engineering & robotics** | CAD Designer · Mechanical Engineer · Electronics Engineer · Robotics Engineer · ROS 2 Developer · Control Systems Engineer · Embedded Firmware Engineer · MuJoCo Simulation · PX4 Simulation |
| **AI / security** | ML & CV Engineer · MLOps Engineer · Hacker Red Team · Hacker Blue Team |

Commands (`/orchestrate`, `/checkpoint`, `/handoff`, …) and skills live in
[`opencode/`](opencode/) — see [What's inside](#-whats-inside).

---

## 🔧 Customise it

- **New agent:** copy `templates/agents/new-agent.md` to
  `opencode/agents/<name>.md`, set `name` / `description` / `mode`, optionally
  pin `model:` per agent.
- **Different team:** delete unused agents, edit prompts and responsibilities —
  nothing is hard-coded to a fixed roster.
- **Cheaper/faster runs:** pin lightweight models to some agents and strong
  models to others in each agent's frontmatter.
- **Your project:** add a project-level `AGENTS.md` (template in
  `templates/project-configurations/`) instead of editing shared files.
- **Workflows:** adapt `templates/workflows/` and `examples/` to your domain.

See [`docs/configuration.md`](docs/configuration.md).

---

## 📚 Documentation

| Document | Contents |
|---|---|
| [`INSTALLATION.md`](INSTALLATION.md) | Prerequisites → install → configure → launch |
| [`docs/architecture.md`](docs/architecture.md) | How parallel execution, sessions, and file ownership actually work |
| [`docs/configuration.md`](docs/configuration.md) | Providers, models, API keys (`AIE_API_KEY`), per-agent pinning |
| [`docs/free-providers.md`](docs/free-providers.md) | Run it free: local Ollama + free-tier providers, mixing free/paid per agent |
| [`docs/agent-management.md`](docs/agent-management.md) | Per-agent chat & lifecycle controls — honestly scoped to what OpenCode verifies |
| [`docs/testing.md`](docs/testing.md) | 15-scenario test record: tested / partial / blocked, nothing oversold |
| [`docs/troubleshooting.md`](docs/troubleshooting.md) | Common failures and fixes |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to improve the framework |

---

## 🧪 Testing & honesty

This repo distinguishes **implemented**, **tested**, **partially
implemented**, and **blocked by runtime** in
[`docs/testing.md`](docs/testing.md) — including the cooperative nature of
pause/stop in OpenCode. Features are never marked complete from a config
file or a UI alone — every claim is graded in
[`docs/testing.md`](docs/testing.md), and you can re-run the same checks
yourself (`validate.py` + `pytest`, see Quick start).

---

## 📜 Licence

MIT — see [`LICENSE`](LICENSE). Contributions welcome:
[`CONTRIBUTING.md`](CONTRIBUTING.md).

---

<p align="center">
  <b>AI-Orchestrated Engineering</b> — describe the goal, let specialists run in parallel,<br>
  and talk to each one directly.<br>
  <sub>If this framework helps your workflow, a ⭐ on GitHub goes a long way.</sub>
</p>
