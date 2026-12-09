# Install OpenCode itself (if missing), then stop -- config setup is separate
# (scripts/setup/setup.ps1). Upstream installers change over time; this helper
# tries npm first and otherwise prints the official options.
$ErrorActionPreference = "Continue"

if (Get-Command opencode -ErrorAction SilentlyContinue) {
    Write-Host "OpenCode already installed: $(opencode --version)"
    exit 0
}
if (Get-Command npm -ErrorAction SilentlyContinue) {
    Write-Host "Installing OpenCode via npm (npm i -g opencode-ai) ..."
    npm i -g opencode-ai
    if (Get-Command opencode -ErrorAction SilentlyContinue) {
        Write-Host "Installed: $(opencode --version)"
        exit 0
    }
}
Write-Warning "Could not install via npm. Use the official installer for your OS: https://opencode.ai/docs"
Write-Host "Then run scripts/setup/setup.ps1 to install this framework's config."
