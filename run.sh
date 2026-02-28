#!/bin/bash
# Fast-start script for JACQUELINE_LITE with optimizations

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}Starting JACQUELINE_LITE (Optimized)${NC}"

# Check if Ollama is running
if ! nc -z 127.0.0.1 11434 2>/dev/null; then
    echo "WARNING: Ollama not running on port 11434"
    echo "Start with: ollama serve"
fi

# Run with optimizations
PYTHONUNBUFFERED=1 exec ./venv/bin/python main.py
