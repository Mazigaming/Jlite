#!/bin/bash
# JACQUELINE_LITE Daemon Auto-Launcher
# Add this to ~/.config/hypr/hyprland.conf to auto-start J-Lite

JLITE_PATH="$HOME/Documents/aistuff/JACQUELINE_LITE"
JLITE_PID_FILE="/tmp/jlite.pid"
LOG_FILE="$HOME/.config/jlite/daemon.log"

# Create log directory
mkdir -p "$HOME/.config/jlite"

# Check if already running
if [ -f "$JLITE_PID_FILE" ]; then
    OLD_PID=$(cat "$JLITE_PID_FILE")
    if kill -0 "$OLD_PID" 2>/dev/null; then
        echo "J-Lite is already running (PID: $OLD_PID)"
        exit 0
    fi
fi

# Start J-Lite
cd "$JLITE_PATH"
nohup ./venv/bin/python main.py >> "$LOG_FILE" 2>&1 &
PID=$!

# Save PID
echo $PID > "$JLITE_PID_FILE"

echo "J-Lite started (PID: $PID)"
echo "Logs available at: $LOG_FILE"
