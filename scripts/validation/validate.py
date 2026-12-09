"""Validate the packaged framework: secret scan + frontmatter + template JSON.

Run:  python scripts/validation/validate.py
Exit 0 = all checks pass. Prints only check names/counts, never secret values.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKIP_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    ".aie_data",
    ".pytest_cache",
    ".ruff_cache",
}
SKIP_SUFFIX = {".db", ".wal", ".shm", ".pyc"}

PATTERNS = {
    "user absolute path": re.compile(r"[A-Za-z]:\\Users\\samjo"),
    "sk- style key": re.compile(r"(?<![A-Za-z0-9_-])sk-[A-Za-z0-9_-]{8,}"),
    "github token": re.compile(r"(ghp_|github_pat_)[A-Za-z0-9_]{8,}"),
    "aws key id": re.compile(r"AKIA[A-Z0-9]{12,}"),
    "private key block": re.compile(r"BEGIN [A-Z ]*PRIVATE KEY"),
    "email address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
}
APIKEY_RE = re.compile(r'"apiKey"\s*:\s*"([^"]+)"')
ALLOWED_APIKEY_VALUES = {"{env:AIE_API_KEY}"}


def iter_files():
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix in SKIP_SUFFIX:
            continue
        yield path


def frontmatter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    fields = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if km:
            fields[km.group(1)] = km.group(2).strip()
    return fields


def main() -> int:
    failures: list[str] = []

    # 1. Secret / personal-data scan over the whole repo (tests/docs included).
    hits = 0
    for path in iter_files():
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for label, pat in PATTERNS.items():
            if pat.search(text):
                hits += 1
                failures.append(f"secret-scan[{label}]: {path.relative_to(ROOT)}")
        for m in APIKEY_RE.finditer(text):
            if m.group(1) not in ALLOWED_APIKEY_VALUES:
                hits += 1
                failures.append(f"secret-scan[apiKey value]: {path.relative_to(ROOT)}")
                break
    print(f"secret scan: {'OK' if hits == 0 else f'{hits} hit(s)'}")

    # 2. Packaged OpenCode config structure.
    oc = ROOT / "opencode"
    agents = sorted((oc / "agents").glob("*.md"))
    commands = sorted((oc / "commands").glob("*.md"))
    skills = sorted((oc / "skills").glob("*/SKILL.md"))
    print(f"agents={len(agents)} commands={len(commands)} skills={len(skills)}")
    if not agents:
        failures.append("no agent definitions packaged")
    for path in agents:
        fm = frontmatter(path.read_text(encoding="utf-8", errors="ignore"))
        if not fm.get("name") or not fm.get("description"):
            failures.append(f"agent frontmatter missing name/description: {path.name}")
    for path in commands:
        fm = frontmatter(path.read_text(encoding="utf-8", errors="ignore"))
        if not fm.get("description"):
            failures.append(f"command frontmatter missing description: {path.name}")
    for path in skills:
        fm = frontmatter(path.read_text(encoding="utf-8", errors="ignore"))
        if not fm.get("name") or not fm.get("description"):
            failures.append(
                f"skill frontmatter missing name/description: {path.parent.name}"
            )

    # 3. Example config parses as JSON.
    example = oc / "configuration" / "opencode.json.example"
    try:
        json.loads(example.read_text(encoding="utf-8"))
        print("opencode.json.example: valid JSON")
    except (OSError, json.JSONDecodeError) as exc:
        failures.append(f"opencode.json.example invalid: {exc.__class__.__name__}")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" -", f)
        return 1
    print("\nAll validation checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
