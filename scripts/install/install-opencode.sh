#!/usr/bin/env bash
# Install OpenCode itself (if missing), then stop -- config setup is separate
# (scripts/setup/setup.sh). Upstream installers change over time; this helper
# tries npm first, then the official curl installer, and otherwise prints guidance.
set -u

if command -v opencode >/dev/null 2>&1; then
  echo "OpenCode already installed: $(opencode --version)"
  exit 0
fi
if command -v npm >/dev/null 2>&1; then
  echo "Installing OpenCode via npm (npm i -g opencode-ai) ..."
  npm i -g opencode-ai && command -v opencode >/dev/null 2>&1 && { echo "Installed: $(opencode --version)"; exit 0; }
fi
if command -v curl >/dev/null 2>&1; then
  echo "Trying official installer: curl -fsSL https://opencode.ai/install | bash"
  curl -fsSL https://opencode.ai/install | bash && command -v opencode >/dev/null 2>&1 && { echo "Installed: $(opencode --version)"; exit 0; }
fi
echo "Could not install automatically. Use the official installer for your OS: https://opencode.ai/docs" >&2
echo "Then run scripts/setup/setup.sh to install this framework's config." >&2
exit 1
