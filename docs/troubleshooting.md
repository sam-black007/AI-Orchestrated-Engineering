# Troubleshooting

**`opencode` command not found**
Run `scripts/install/install-opencode.ps1` (Windows) or
`scripts/install/install-opencode.sh` (Linux/macOS), then open a new terminal
so PATH refreshes. Verify with `opencode --version`. Official docs:
https://opencode.ai/docs

**Agents/commands don't appear after setup**
Confirm files landed in `~/.config/opencode/agents` (Windows:
`%USERPROFILE%\.config\opencode\agents`) and restart OpenCode so it rescans
config. The setup script prints every target path it wrote.

**Provider errors / 401 after setup**
Your `AIE_API_KEY` env var is missing, empty, or OpenCode was launched before
you exported it. Restart the terminal *and* OpenCode. Check shape only:
`opencode.json` should contain `"apiKey": "{env:AIE_API_KEY}"`, never a literal
key. If you use a repo-root `.env`, remember it is for your own reference —
OpenCode reads the exported environment variable.

**I overwrote my config — how do I get it back?**
The setup script copied your previous `~/.config/opencode` to
`opencode.backup-<timestamp>` next to it before changing anything (and
`-Force`/`--force` saves the old `opencode.json` as `.bak`). Copy that folder
back to recover.

**An agent won't pause/stop mid-task**
Native OpenCode sessions have no external pause/kill switch (see
`docs/agent-management.md`). Message the agent directly to finish its current
step, write a checkpoint file, and stop; for a hard stop, abandon that
session, tell the orchestrator which files it owned, and start a fresh
session seeded with its checkpoint. Other agents' sessions are unaffected.

**Two agents edited the same file**
The framework rule is one writer per file, assigned by the orchestrator up
front. If it still happens, treat the file as contested: check `git diff`,
keep both versions, have a single owner merge them, and record the
dependency so it isn't repeated.

**Validation script fails on a secret-scan hit**
Find the flagged file and replace the literal with its env-var placeholder
(`{env:AIE_API_KEY}`, `your-api-key-here`) or a relative path. If a real key
was ever committed, rotate it at your provider — removing it from HEAD is
not enough.

**Fresh-install test fails (tests)**
`test_setup_script_fresh_install_and_preserves_config` needs PowerShell (`pwsh`)
on Windows and is skipped elsewhere; the same steps on Linux/macOS are in
`INSTALLATION.md` step 3 — run `setup.sh` with `AIE_CONFIG_DIR` pointing at a
scratch folder to rehearse.
