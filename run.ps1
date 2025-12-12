#!/usr/bin/env pwsh
<#
Run the audio_renamer tool inside the project's virtual environment.
Usage: .\run.ps1 --help or .\run.ps1 <path> [--dry-run] [--no-recursive] [--verbose]
#>

param(
    [Parameter(ValueFromRemainingArguments=$true)]
    [string[]]$Args
)

if (-not (Test-Path -Path ".venv")) {
    Write-Warning ".venv not found. Run setup.ps1 first to create and install dependencies."
}

if (Test-Path -Path .venv\Scripts\Activate.ps1) {
    Write-Host "Activating virtual environment..."
    . .\.venv\Scripts\Activate.ps1
}

Write-Host "Executing: python audio_renamer.py $($Args -join ' ')"
python audio_renamer.py @Args
