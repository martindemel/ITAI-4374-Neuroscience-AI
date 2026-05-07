#!/usr/bin/env bash
# Bio-Inspired AI Audit · double-click launcher.
# Starts the local server on http://127.0.0.1:8181 and opens the dashboard.

set -e
cd "$(dirname "$0")"

PORT=8181
PY=$(command -v python3 || command -v python)
if [ -z "$PY" ]; then
  echo "python3 not found on PATH. Install Python 3 from https://www.python.org/downloads/"
  read -r -p "Press Enter to close..."
  exit 1
fi

# Free the port if a previous server is still running.
PIDS=$(lsof -ti tcp:"$PORT" 2>/dev/null || true)
if [ -n "$PIDS" ]; then
  echo "Releasing port $PORT (pids: $PIDS)..."
  kill -TERM $PIDS 2>/dev/null || true
  sleep 0.4
  kill -KILL $PIDS 2>/dev/null || true
  sleep 0.2
fi

echo "Starting Bio-Inspired AI Audit dashboard at http://127.0.0.1:$PORT/"
echo "(Press Ctrl+C in this window to stop the server.)"
exec "$PY" serve.py "$PORT"
