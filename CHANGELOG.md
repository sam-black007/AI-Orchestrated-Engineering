# Changelog

All notable changes to this project are documented here.

## [Unreleased]

### Changed

- Repository polish: README de-duplicated (roster/commands/testing now
  link instead of restate), CI badge + "New in 0.2.0" section in README.
- CI bumped to actions/checkout@v7 + setup-python@v7, matrix now also
  runs Python 3.13 on Ubuntu/Windows/macOS.
- GitHub Discussions enabled; Dependabot (actions) + issue templates added.
- `docs/assets/social-preview.png` generated for the repo social-preview
  upload (Settings → Social preview).

## [0.2.0]

Advanced, free-to-run upgrade: visual docs, CI, handoff protocol.

### Added

- **Visual representation everywhere:** GitHub-rendered Mermaid diagrams
  (orchestration flow in README, sequence diagram in
  `docs/architecture.md`, lifecycle state diagram in
  `docs/agent-management.md`) and an illustrative session visual
  (`docs/assets/orchestrate-session.svg`).
- **Free to run:** `docs/free-providers.md` — local Ollama with no key at
  all, free-tier cloud routes, and mixing free/paid models per agent.
  A paid API key is now explicitly optional.
- **Handoff protocol:** `/checkpoint` writes `.opencode/handoffs/<agent>.md`;
  `/handoff` resumes in a fresh session seeded from it (the honest OpenCode
  restart recipe), plus a git-worktree-per-agent recipe in
  `docs/agent-management.md`.
- **CI:** GitHub Actions runs `validate.py` + `pytest` on Ubuntu, Windows,
  and macOS for every push/PR.
- **Doctor:** `scripts/validation/doctor.py` — read-only readiness check
  (OpenCode binary, config dir, key-set boolean without printing it, git).

## [0.1.0]

First open-source packaging of the author's working OpenCode setup.

### Added

- Packaged OpenCode framework config (`opencode/`): global orchestrator
  protocol (`AGENTS.md`), 25 specialist agent definitions, 5 commands
  (`/orchestrate`, `/deploy-check`, `/red-blue-audit`, `/scan-projects`,
  `/sim-check`), 4 skills, and a secret-free config template
  (`opencode/configuration/opencode.json.example` — provider/MCP entries use
  `{env:AIE_API_KEY}` and placeholder paths, MCP servers disabled by default).
- Framework/user configuration separation: models, providers, API keys and
  machine paths are user configuration via environment variables;
  `.env.example` contains placeholders only.
- Install + setup scripts (`scripts/install/`, `scripts/setup/`) with
  timestamped backup of any existing config and no-overwrite-by-default for
  `opencode.json`.
- Validation script (`scripts/validation/validate.py`): secret/personal-data
  scan, frontmatter and template checks.
- `orchestration/` mechanism docs (orchestrator, parallel execution, task
  management, agent communication, lifecycle), templates, examples, and full
  docs (`INSTALLATION.md`, `docs/architecture.md`, `docs/configuration.md`,
  `docs/agent-management.md`, `docs/troubleshooting.md`, `docs/testing.md`).
- Packaging tests including a fresh-install rehearsal of the setup script.

### Known limitations

- Native OpenCode subagents: pause/graceful-stop are cooperative
  (message-based); there is no external freeze/kill switch. Forced
  termination = abandoning the session. Restart = new session seeded with a
  checkpoint file. See `docs/agent-management.md`.
- File-conflict safety is by task ownership + git, not by a locking daemon.
- No hosted demo: sharing is clone + setup scripts (see `docs/testing.md`).
