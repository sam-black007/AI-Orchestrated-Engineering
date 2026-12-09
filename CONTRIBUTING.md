# Contributing

Contributions that keep the framework domain-neutral and secret-free are
welcome.

## Ground rules

- **No credentials, ever.** Keys, tokens, personal absolute paths and private
  endpoints must not enter the repo. Use env-var placeholders
  (`{env:AIE_API_KEY}`, `your-api-key-here`) and relative paths. Run
  `python scripts/validation/validate.py` before pushing — it enforces this.
- **Domain-neutral core.** No project-specific agents/prompts (e.g. no
  UAV-specific content) in `opencode/`; put application examples in
  `examples/` or `templates/` instead.
- **Honest capabilities.** Don't document a control (pause/stop/restart…)
  as working unless you tested the real runtime path behind it; say
  "cooperative" or "partial" when that's the truth.
- **Smallest complete change.** Reuse the packaged patterns; keep diffs focused.

## Adding an agent

1. Copy `templates/agents/new-agent.md` into `opencode/agents/<my-agent>.md`.
2. Fill frontmatter: `name`, `description` (what + when to route), `mode`.
   Leave `model:` commented unless pinning is the point of the change.
3. Add routing examples in the body, and add a row to the Specialist Routing
   Table in `opencode/AGENTS.md` if it's a primary route.
4. Run the validator + tests.

## Adding a command or skill

- Commands: `opencode/commands/<name>.md` with `description` frontmatter
  (see existing commands for shape).
- Skills: `opencode/skills/<name>/SKILL.md` with `name` + `description`
  frontmatter; keep it a checklist an agent can act on, not an essay.

## Before opening a PR

```bash
python scripts/validation/validate.py
python -m pytest tests -q
```

Describe what you actually ran and saw — implemented vs tested matters here.
