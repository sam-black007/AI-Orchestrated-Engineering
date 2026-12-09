# Testing record

Honest status per the master prompt's required scenarios. "Tested" below
means actually exercised and observed in the author's live OpenCode
environment and/or by the automated tests in this repo — never inferred
from a config file existing.

Automated (this repo, run before publication):

- `python scripts/validation/validate.py` — secret/personal-data scan,
  frontmatter structure, example config JSON validity.
- `python -m pytest tests -q` — packaging counts/frontmatter, secret-free
  tree, template uses `{env:AIE_API_KEY}`, **fresh-install rehearsal**:
  `setup.ps1 -TargetDir <empty>` installs 25 agents/7 commands/4 skills/
  `AGENTS.md`/`opencode.json`; a second run backs up first and preserves the
  existing `opencode.json` (skipped on non-Windows; rehearse manually with
  `AIE_CONFIG_DIR` per `docs/troubleshooting.md`).

Live OpenCode session observations (author's setup, 2026-12-09):

- Parallel multi-agent launches: repeatedly observed — independent
  role-named subagents run concurrently as separate sessions in one turn.
- Direct chat / extra instruction to one subagent: observed — continuing a
  subagent session by id delivers follow-ups to that agent only, with its
  own history preserved.
- Cooperative stop: observed — a "STOP" follow-up to running subagents was
  complied with; agents halted without affecting other sessions.

## Scenario matrix

| # | Scenario | Status |
|---|---|---|
| 1 | Fresh installation from a clean environment | ✅ Tested (automated fresh-install rehearsal into empty target dir; author's own machine config untouched; Linux `setup.sh` also rehearsed via WSL into a temp config dir: 25 agents / 7 commands / 4 skills) |
| 2 | Successful OpenCode configuration initialization | ✅ Tested (same rehearsal; installed tree structure asserted) |
| 3 | Successful orchestrator launch | ✅ Tested live (author's OpenCode setup is the packaged source; Master Orchestrator is default_agent in template) |
| 4 | Launch five subagents simultaneously | ✅ Tested live (parallel launches observed; no artificial agent cap in config) |
| 5 | Assign different tasks to five agents | ✅ Tested live (role-based routing per `AGENTS.md`) |
| 6 | Independent tasks execute concurrently | ✅ Tested live (background sessions) |
| 7 | Task coordination by orchestrator | ✅ Tested live (decompose/assign/collect loop in daily use) |
| 8 | Communicate directly with an individual subagent | ✅ Tested live (session continuation) |
| 9 | Give an agent an additional instruction | ✅ Tested live (follow-up message to its session) |
| 10 | Pause and resume an agent | ⚠️ Partially implemented — cooperative only (message + checkpoint file); no runtime freeze exists to test against |
| 11 | Stop one agent without stopping others | ⚠️ Partially — cooperative stop observed live; forced abandon = stop steering that session |
| 12 | Restart a stopped agent where supported | ⚠️ Partially — new seeded session workflow documented and used; not a same-session resume guarantee |
| 13 | Verify completed outputs are preserved | ✅ Tested — outputs are workspace files; restart seed instructs not to redo completed work; git is the recovery net |
| 14 | Conflicting file modifications handled safely | ⚠️ Partially — one-writer ownership rule + git; no locking daemon in native OpenCode, so enforcement is by orchestrator assignment |
| 15 | Works with another developer's provider/model | ⚠️ Partially — template is provider-generic with `{env:AIE_API_KEY}`; not exercised with a second provider account (none available), so claimed only as "configured by construction" |

Nothing above is marked complete on the basis of configuration alone where
the runtime doesn't support it.
