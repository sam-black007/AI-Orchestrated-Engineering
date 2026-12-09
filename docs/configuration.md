# Configuration: providers, models and API keys

This framework separates **framework configuration** (agents, commands, skills,
orchestrator protocol — shared, in this repo under `opencode/`) from **user
configuration** (your provider, models, API keys, paths — yours alone, never
committed).

## 1. Install the packaged framework config

```bash
# Windows (PowerShell)
.\scripts\setup\setup.ps1
# Linux / macOS
bash scripts/setup/setup.sh
```

The setup script backs up any existing `~/.config/opencode` first, installs the
25 agents / 5 commands / 4 skills / `AGENTS.md`, and creates `opencode.json`
from the example **only if you don't already have one** (use `-Force` /
`--force` to replace; your old file is saved as `.bak`).

## 2. Set your API key (your own — never commit it)

The packaged `opencode/configuration/opencode.json.example` references your
key **by environment variable name only**:

```jsonc
"settings": {
  "baseURL": "https://your-provider.example/v1",
  "apiKey": "{env:AIE_API_KEY}"
}
```

So:

1. Copy `.env.example` to `.env` in the repo root (git-ignored) **or** export
   the variable in your shell profile (simpler; nothing to accidentally commit):

   ```bash
   # macOS/Linux (~/.zshrc or ~/.bashrc)
   export AIE_API_KEY="paste-your-own-key-here"

   # Windows PowerShell ($PROFILE)
   $env:AIE_API_KEY = "paste-your-own-key-here"
   ```

2. Restart your terminal/OpenCode so the variable is picked up.

Rules that keep everyone's repo safe:

- **Never** paste a real key into `opencode.json`, agent files, docs or git.
  `{env:AIE_API_KEY}` is the placeholder pattern — keep it.
- `.env.example` contains placeholders only.
- Run `python scripts/validation/validate.py` before publishing — it fails if
  a real-looking key, token, email or absolute user path slips in.

Alternatively use OpenCode's own provider login (`opencode auth login`, see
the upstream docs at https://opencode.ai/docs) and delete the `apiKey` setting.

## 3. Choose your provider and models

In `~/.config/opencode/opencode.json` (created from the example template):

- `providers.<your-provider>.settings.baseURL` — your provider's base URL.
- `providers.<your-provider>.models` — at least one model id your provider
  serves, e.g. `"your-model-name"`.
- `default_agent` — leave as `"Master Orchestrator"` to keep the packaged
  orchestrator as the entry point.

The example keeps the author's provider *shape*; rename/replace it freely —
provider choice is user configuration.

## 4. Pin a model per agent (optional)

Every packaged agent ships framework-only frontmatter (`name`, `description`,
`mode`). To pin one to a specific model, uncomment its model line:

```yaml
# model: your-provider/your-model
```

Use stronger models for planning/review agents and cheaper models for bulk
execution agents. No agent is pinned by default, so your provider defaults
apply. Adjust parallel execution settings per agent the same way (the
`steps:` cap in frontmatter where present).

## 5. MCP servers and plugins (optional, disabled by default)

The example config carries the author's MCP server *entries* with placeholder
paths and `"enabled": false`. To use one: fix its `command`/`cwd` for your
machine and set `"enabled": true`. `plugins` ships empty — add your own if
you want them (the author's setup used a context-pruning plugin).

## 6. Customise agents and workflows

- Add/remove agents: drop files in `opencode/agents/` (start from
  `templates/agents/new-agent.md`); essentials only — keep the team yours.
- Change responsibilities/prompts: edit the agent file body; routing lives
  in the Specialist Routing Table in `opencode/AGENTS.md`.
- Project-specific instructions: put a project-level `AGENTS.md` in your
  project (template: `templates/project-configurations/`) rather than editing
  the shared framework files.
