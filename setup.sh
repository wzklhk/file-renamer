#!/usr/bin/env bash
# Audio Renamer - POSIX setup script (Linux / macOS)
set -euo pipefail

echo "Audio Renamer - Setup"

PY_CMD=python3
if ! command -v $PY_CMD >/dev/null 2>&1; then
  if command -v python >/dev/null 2>&1; then
    PY_CMD=python
  else
    echo "Python 3 not found. Install Python 3.6+ and retry." >&2
    exit 1
  fi
fi

echo "Using: $($PY_CMD) --version"

if [ ! -d .venv ]; then
  echo "Creating virtual environment .venv..."
  $PY_CMD -m venv .venv
else
  echo ".venv already exists, skipping creation"
fi

echo "Activating virtual environment and installing dependencies..."
. .venv/bin/activate
pip install -r requirements.txt || {
  echo "Warning: pip install failed. You can retry inside the venv: source .venv/bin/activate; pip install -r requirements.txt" >&2
}

echo "Setup complete. To activate: source .venv/bin/activate"
