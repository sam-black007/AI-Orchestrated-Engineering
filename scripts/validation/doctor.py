"""Doctor: check a machine is ready to run this framework. Read-only.

Run:  python scripts/validation/doctor.py
Checks OpenCode on PATH, the OpenCode config dir + packaged counts, git,
and whether AIE_API_KEY is set (prints SET/not-set only — never the value store).
Exit 0 = ready, 1 = something core is missing.
"""

import os
import shutil
import sys
from pathlib import Path


def config_dir() -> Path:
    env = os.environ.get("OPENCODE_CONFIG_DIR")
    if env:
        return Path(env).expanduser()
    return Path.home() / ".config" / "opencode"


def main() -> int:
    problems = 0
    print("AI-Orchestrated Engineering — doctor")
    print("=" * 44)

    # Python (only needed for validation tooling, state it honestly)
    print(
        f"[{'ok' if sys.version_info >= (3, 9) else 'MISSING'}] Python {sys.version.split()[0]} (validation tooling)"
    )

    # OpenCode binary
    exe = shutil.which("opencode")
    if exe:
        print(f"[ok] opencode found: {exe}")
    else:
        problems += 1
        print("[MISSING] opencode not on PATH — run scripts/install/install-opencode.*")

    # Config dir + packaged content
    cfg = config_dir()
    if cfg.is_dir():
        agents = (
            len(list((cfg / "agents").glob("*.md"))) if (cfg / "agents").is_dir() else 0
        )
        commands = (
            len(list((cfg / "commands").glob("*.md")))
            if (cfg / "commands").is_dir()
            else 0
        )
        skills = (
            len(list((cfg / "skills").glob("*/SKILL.md")))
            if (cfg / "skills").is_dir()
            else 0
        )
        ok = agents > 0 and (cfg / "AGENTS.md").is_file()
        if not ok:
            problems += 1
        print(
            f"[{'ok' if ok else 'MISSING'}] config dir {cfg}: agents={agents} commands={commands} skills={skills}"
        )
        if agents == 0:
            print(
                "      -> run scripts/setup/setup.* to install this framework's config"
            )
    else:
        problems += 1
        print(f"[MISSING] config dir not found: {cfg}")
        print("      -> run scripts/setup/setup.* to install this framework's config")

    # API key presence (value never printed)
    if os.environ.get("AIE_API_KEY"):
        print("[ok] AIE_API_KEY is set (value hidden)")
    else:
        print(
            "[--] AIE_API_KEY not set — only needed for providers that require a key; see docs/free-providers.md for keyless options"
        )

    # Git (recommended recovery net for file ownership)
    git = shutil.which("git")
    print(
        f"[{'ok' if git else 'warn'}] git {'found' if git else 'not found — recommended for per-agent worktrees and recovery'}"
    )

    print("=" * 44)
    if problems:
        print(f"Not ready yet ({problems} core check(s) failed). See INSTALLATION.md.")
        return 1
    print("Ready. Launch:  opencode   then try  /orchestrate <your objective>")
    return 0


if __name__ == "__main__":
    sys.exit(main())
