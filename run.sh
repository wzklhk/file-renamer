#!/usr/bin/env bash
# Run script for Audio Renamer (Linux / macOS)
set -euo pipefail

ARGS="$@"

if [ ! -d .venv ]; then
  echo ".venv not found. Run setup.sh first." >&2
fi

if [ -f .venv/bin/activate ]; then
  # shellcheck disable=SC1091
  . .venv/bin/activate
fi

echo "Executing: python audio_renamer.py $ARGS"
python audio_renamer.py $ARGS
