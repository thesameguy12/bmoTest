#!/usr/bin/env bash
# Starts BMO if he isn't running, closes him if he is. Bind this to a keyboard shortcut.
# Only the GUI starts/stops: Ollama keeps running as its own service with the model loaded.
DIR="$(cd "$(dirname "$0")/.." && pwd)"
PIDFILE="${XDG_RUNTIME_DIR:-/tmp}/bmo.pid"
LOG="${XDG_RUNTIME_DIR:-/tmp}/bmo.log"

if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
    kill "$(cat "$PIDFILE")"          # BMO closes cleanly on SIGTERM
    rm -f "$PIDFILE"
    exit 0
fi

PY="python3"
for v in venv .venv; do                                          # use the venv if there is one
    [ -x "$DIR/$v/bin/python" ] && PY="$DIR/$v/bin/python" && break
done
export DISPLAY="${DISPLAY:-:0}"       # show on the PC's own screen, also when started over SSH

cd "$DIR" || exit 1
nohup "$PY" main.py >> "$LOG" 2>&1 &
echo $! > "$PIDFILE"
