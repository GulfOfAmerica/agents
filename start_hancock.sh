#!/bin/bash
# Hancock Agent Launcher
# Usage: ./start_hancock.sh [--mode MODE] [--server]

HANCOCK_DIR="/home/x/Hancock"
LOG_FILE="/home/x/agents/logs/Agent-Hancock-01.log"

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Starting Hancock Agent..." | tee -a "$LOG_FILE"

# Parse arguments
MODE_ARG=""
SERVER_MODE=""
for arg in "$@"; do
    case $arg in
        --server)
            SERVER_MODE="--server"
            ;;
        --mode)
            shift
            MODE_ARG="--mode $1"
            ;;
        *)
            ;;
    esac
done

# Start Hancock
cd "$HANCOCK_DIR" || exit 1

if [ -n "$SERVER_MODE" ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Starting Hancock in REST API server mode (port 5000)..." | tee -a "$LOG_FILE"
    python3 hancock_agent.py --server >> "$LOG_FILE" 2>&1 &
else
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Starting Hancock in interactive CLI mode..." | tee -a "$LOG_FILE"
    python3 hancock_agent.py $MODE_ARG
fi

HANCOCK_PID=$!
echo "[$(date '+%Y-%m-%d %H:%M:%S')] Hancock Agent started with PID: $HANCOCK_PID" | tee -a "$LOG_FILE"
