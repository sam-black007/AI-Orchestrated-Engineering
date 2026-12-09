#!/usr/bin/env bash
# Install the packaged OpenCode framework config into your OpenCode config dir.
# Default target: ~/.config/opencode  (override with AIE_CONFIG_DIR for testing).
# Safe by default: backs up any existing config first, never overwrites opencode.json
# unless --force is given, and never writes real secrets (placeholders only).
set -euo pipefail

FORCE=0
[ "${1:-}" = "--force" ] && FORCE=1

REPO="$(cd "$(dirname "$0")/../.." && pwd)"
SRC="$REPO/opencode"
CFG="${AIE_CONFIG_DIR:-$HOME/.config/opencode}"

if [ -d "$CFG" ]; then
  BACKUP="$CFG.backup-$(date +%Y%m%d-%H%M%S)-$$"
  cp -R "$CFG" "$BACKUP"
  [ -d "$BACKUP" ] || { echo "Backup failed, aborting: $BACKUP" >&2; exit 1; }
  echo "Backup of existing config: $BACKUP"
fi

for dir in agents commands skills; do
  mkdir -p "$CFG/$dir"
  cp -R "$SRC/$dir/." "$CFG/$dir/"
  echo "Installed $dir -> $CFG/$dir"
done
cp "$SRC/AGENTS.md" "$CFG/AGENTS.md"
echo "Installed AGENTS.md (global orchestrator protocol)"

if [ ! -f "$CFG/opencode.json" ]; then
  cp "$SRC/configuration/opencode.json.example" "$CFG/opencode.json"
  echo "Created opencode.json from example. Now set YOUR provider + API key (see docs/configuration.md)."
elif [ "$FORCE" = 1 ]; then
  cp "$CFG/opencode.json" "$CFG/opencode.json.bak"
  cp "$SRC/configuration/opencode.json.example" "$CFG/opencode.json"
  echo "opencode.json replaced (--force); previous version saved as opencode.json.bak"
else
  echo "SKIPPED opencode.json (already exists; your provider settings kept). Use --force to replace."
fi

if [ ! -f "$REPO/.env" ]; then
  cp "$REPO/.env.example" "$REPO/.env"
  echo "Created .env from .env.example (placeholders). Fill in YOUR OWN values; .env is git-ignored."
fi

echo ""
echo "Done. Next steps:"
echo "  1. Set your API key env var (see docs/configuration.md) - never commit it."
echo "  2. Launch OpenCode in your project:  opencode"
echo "  3. Try the /orchestrate command with a multi-part objective."
