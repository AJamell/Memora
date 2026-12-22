#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."

PYTHONPATH=src .venv/bin/flask --app "memora.app:create_app" run --debug