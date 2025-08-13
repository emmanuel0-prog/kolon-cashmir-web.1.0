#!/usr/bin/env bash
set -euo pipefail
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
[ -f .env ] || cp .env.example .env
python manage.py migrate || true
cd ../frontend
npm ci || npm install
[ -f .env ] || cp .env.example .env
echo '✅ Dev environment ready. Use: make dev'
