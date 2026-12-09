# Installation

Goal: from a fresh clone to a running multi-agent OpenCode setup, in order.
If an upstream installer changes, follow https://opencode.ai/docs for that step.

## Prerequisites

- Git
- Node.js/npm **or** your OS's OpenCode installer route (step 2)
- Python 3.9+ (only for the validation script and packaging tests)
- An API key for a provider **you** choose (details: `docs/configuration.md`)

## 1. Clone

```bash
git clone https://github.com/<username>/AI-Orchestrated-Engineering.git
cd AI-Orchestrated-Engineering
```

## 2. Install OpenCode

```bash
# Windows (PowerShell)
.\scripts\install\install-opencode.ps1
# Linux / macOS
bash scripts/install/install-opencode.sh
```

(Or follow the official installer at https://opencode.ai/docs directly.)
Verify: `opencode --version`

## 3. Install the framework config

```bash
# Windows (PowerShell)
.\scripts\setup\setup.ps1
# Linux / macOS
bash scripts/setup/setup.sh
```

This backs up any existing `~/.config/opencode` (Windows:
`%USERPROFILE%\.config\opencode`) to a timestamped sibling folder, then
installs the 25 agents, 5 commands, 4 skills and global `AGENTS.md`. It does
**not** overwrite your existing `opencode.json` unless you pass `-Force` /
`--force` (your previous file is kept as `opencode.json.bak`).

## 4. Configure your provider + API key

See `docs/configuration.md`. Short version: export `AIE_API_KEY` in your shell
environment, set your provider's `baseURL` and a model id in
`~/.config/opencode/opencode.json`. Never commit a real key — the shipped
template references `{env:AIE_API_KEY}` only.

## 5. Launch and try it

```bash
cd <your-project>
opencode
```

Then run `/orchestrate <a multi-part objective>` — the Master Orchestrator
decomposes it and launches specialists in parallel. Talk to any one agent by
continuing its session directly (see `docs/agent-management.md`).

## 6. Validate the install

```bash
python scripts/validation/validate.py   # secret scan + structure checks
python -m pip install pytest            # once, for the packaging tests
python -m pytest tests -q               # includes a fresh-install setup rehearsal (Windows)
```
