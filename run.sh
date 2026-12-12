#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
PY=python3
[ -x .venv/bin/python ] && PY=.venv/bin/python
[ -x /root/venv/bin/python ] && [ "$PY" = "python3" ] && PY=/root/venv/bin/python
exec "$PY" main.py
