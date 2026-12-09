"""Packaging tests: the shipped OpenCode config is complete, secret-free,
and the setup script performs a clean fresh installation."""

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
OC = ROOT / "opencode"
EXAMPLE = OC / "configuration" / "opencode.json.example"

SECRET_PATTERNS = [
    re.compile(r"[A-Za-z]:\\Users\\samjo"),
    re.compile(r"(?<![A-Za-z0-9_-])sk-[A-Za-z0-9_-]{8,}"),
    re.compile(r"(ghp_|github_pat_)[A-Za-z0-9_]{8,}"),
    re.compile(r"BEGIN [A-Z ]*PRIVATE KEY"),
]


def frontmatter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if km:
            out[km.group(1)] = km.group(2).strip()
    return out


def test_agent_count_and_frontmatter():
    agents = sorted((OC / "agents").glob("*.md"))
    assert len(agents) == 25
    for path in agents:
        fm = frontmatter(path.read_text(encoding="utf-8"))
        assert fm.get("name"), path.name
        assert fm.get("description"), path.name


def test_commands_and_skills_present():
    commands = sorted((OC / "commands").glob("*.md"))
    assert len(commands) == 7
    for path in commands:
        assert frontmatter(path.read_text(encoding="utf-8")).get("description"), (
            path.name
        )
    skills = sorted((OC / "skills").glob("*/SKILL.md"))
    assert len(skills) == 4
    for path in skills:
        fm = frontmatter(path.read_text(encoding="utf-8"))
        assert fm.get("name") and fm.get("description"), path.parent.name


def test_example_config_is_valid_and_secret_free():
    cfg = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    assert cfg["default_agent"]
    text = EXAMPLE.read_text(encoding="utf-8")
    for pat in SECRET_PATTERNS:
        assert not pat.search(text)
    assert "{env:AIE_API_KEY}" in text  # key comes from environment, never a literal


def test_no_secrets_or_user_paths_in_packaged_tree():
    for path in OC.rglob("*"):
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="ignore")
            for pat in SECRET_PATTERNS:
                assert not pat.search(text), f"{pat.pattern} in {path.name}"


def test_agents_do_not_pin_personal_models():
    for path in (OC / "agents").glob("*.md"):
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"^model:\s*(nvidia|opencode)/", text, re.M), path.name


@pytest.mark.skipif(
    sys.platform != "win32", reason="setup.ps1 fresh-install test is Windows"
)
def test_setup_script_fresh_install_and_preserves_config(tmp_path):
    cfg = tmp_path / "cfg"
    script = ROOT / "scripts" / "setup" / "setup.ps1"
    run1 = subprocess.run(
        ["pwsh", "-File", str(script), "-TargetDir", str(cfg)],
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert run1.returncode == 0, run1.stdout + run1.stderr
    assert len(list((cfg / "agents").glob("*.md"))) == 25
    assert len(list((cfg / "commands").glob("*.md"))) == 7
    assert (cfg / "AGENTS.md").is_file()
    assert (cfg / "opencode.json").is_file()

    # Second run: backs up first, and must NOT clobber the existing opencode.json.
    before = (cfg / "opencode.json").read_text(encoding="utf-8")
    supreme = tmp_path / "marker.txt"
    supreme.write_text("x", encoding="utf-8")
    run2 = subprocess.run(
        ["pwsh", "-File", str(script), "-TargetDir", str(cfg)],
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert run2.returncode == 0, run2.stdout + run2.stderr
    assert (cfg / "opencode.json").read_text(encoding="utf-8") == before
    assert list(tmp_path.glob("cfg.backup-*")), (
        "expected a timestamped backup before re-install"
    )
    assert "SKIPPED opencode.json" in run2.stdout
