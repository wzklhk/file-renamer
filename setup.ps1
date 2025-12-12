#!/usr/bin/env pwsh
<#
Audio Renamer - PowerShell environment setup
Usage: Run this in PowerShell (may require Administrator to change execution policy)
#>

Set-StrictMode -Version Latest

Write-Host "Audio Renamer - PowerShell Setup"

# Ensure Python is available
try {
    $py = & python --version 2>$null
}
catch {
    try { $py = & python3 --version 2>$null } catch { $py = $null }
}

if (-not $py) {
    Write-Error "Python not found. Install Python 3.6+ and add to PATH."
    exit 1
}

Write-Host "Detected: $py"

# Create virtual environment if missing
if (-not (Test-Path -Path .venv)) {
    Write-Host "Creating virtual environment .venv..."
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        Write-Error "Failed to create virtual environment"
        exit 1
    }
}
else {
    Write-Host ".venv already exists, skipping creation"
}

Write-Host "Installing dependencies..."
# Activate temporarily in this script and install
& .\.venv\Scripts\Activate.ps1
if ($LASTEXITCODE -ne 0) {
    Write-Warning "Failed to run Activate.ps1; dependencies will be installed directly into venv via pip path"
    .\.venv\Scripts\pip.exe install -r requirements.txt
}
else {
    pip install -r requirements.txt
}

if ($LASTEXITCODE -ne 0) {
    Write-Warning "Some dependencies may have failed to install. You can run: .\\.venv\\Scripts\\Activate.ps1; pip install -r requirements.txt"
}

Write-Host "Setup complete. To use the environment run:`n    . .\.venv\Scripts\Activate.ps1`"
