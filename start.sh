#!/bin/bash
# Simple startup script for J-Lite + Ollama

set -e

JLITE_PATH="$HOME/Documents/aistuff/JACQUELINE_LITE"
LOG_DIR="$HOME/.cache/jlite"

mkdir -p "$LOG_DIR"

echo "🚀 Starting JACQUELINE_LITE..."
echo ""

# Check if Ollama is running
if ! nc -z localhost 11434 2>/dev/null; then
    echo "⏳ Ollama not running, starting it..."
    
    # Try to start Ollama in background
    if command -v ollama &> /dev/null; then
        nohup ollama serve > "$LOG_DIR/ollama.log" 2>&1 &
        OLLAMA_PID=$!
        echo "✓ Ollama started (PID: $OLLAMA_PID)"
        
        # Wait for Ollama to be ready
        echo "⏳ Waiting for Ollama to be ready..."
        for i in {1..30}; do
            if nc -z localhost 11434 2>/dev/null; then
                echo "✓ Ollama is ready"
                break
            fi
            echo "  Attempt $i/30..."
            sleep 1
        done
    else
        echo "❌ Ollama not found. Install it with: curl https://ollama.ai/install.sh | sh"
        exit 1
    fi
else
    echo "✓ Ollama already running"
fi

# Check if model is available
echo ""
echo "⏳ Checking for tinyllama model..."
if ! ollama list 2>/dev/null | grep -q tinyllama; then
    echo "📥 Pulling tinyllama (this may take a minute)..."
    ollama pull tinyllama
    echo "✓ tinyllama ready"
else
    echo "✓ tinyllama model available"
fi

# Start J-Lite
echo ""
echo "⏳ Starting J-Lite..."
cd "$JLITE_PATH"

# Run directly (not in background)
python3 main.py

# On exit, ask if we should stop Ollama
trap 'echo "J-Lite stopped. Keep Ollama running? (y/n)"; read -r ans; [ "$ans" = "n" ] && killall ollama 2>/dev/null || true' EXIT
