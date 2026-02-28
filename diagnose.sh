#!/bin/bash
# Diagnose J-Lite and Ollama issues

echo "🔍 JACQUELINE_LITE Diagnostics"
echo "=============================="
echo ""

# Check Python
echo "1️⃣ Python:"
if command -v python3 &> /dev/null; then
    echo "   ✓ Python3 found: $(python3 --version)"
else
    echo "   ❌ Python3 not found"
    exit 1
fi

# Check Ollama
echo ""
echo "2️⃣ Ollama:"
if command -v ollama &> /dev/null; then
    echo "   ✓ Ollama installed: $(ollama --version 2>/dev/null || echo 'installed')"
else
    echo "   ❌ Ollama not installed"
    echo "   Install: curl https://ollama.ai/install.sh | sh"
fi

# Check if Ollama is running
echo ""
echo "3️⃣ Ollama Service:"
if nc -z localhost 11434 2>/dev/null; then
    echo "   ✓ Ollama is running on localhost:11434"
else
    echo "   ❌ Ollama not responding on localhost:11434"
    echo "   Start with: ollama serve"
fi

# Check tinyllama model
echo ""
echo "4️⃣ tinyllama Model:"
if command -v ollama &> /dev/null && ollama list 2>/dev/null | grep -q tinyllama; then
    echo "   ✓ tinyllama model available"
else
    echo "   ❌ tinyllama not found"
    echo "   Pull with: ollama pull tinyllama"
fi

# Check J-Lite files
echo ""
echo "5️⃣ J-Lite Files:"
JLITE_PATH="$HOME/Documents/aistuff/JACQUELINE_LITE"

if [ -f "$JLITE_PATH/main.py" ]; then
    echo "   ✓ main.py found"
else
    echo "   ❌ main.py not found at $JLITE_PATH"
fi

if [ -f "$JLITE_PATH/memory/memory.json" ]; then
    echo "   ✓ memory.json found"
else
    echo "   ❌ memory.json not found"
fi

if [ -f "$JLITE_PATH/config.py" ]; then
    echo "   ✓ config.py found"
else
    echo "   ❌ config.py not found"
fi

# Check Python imports
echo ""
echo "6️⃣ Python Dependencies:"
cd "$JLITE_PATH"

MISSING=0
for module in json urllib hashlib sys time socket; do
    if python3 -c "import $module" 2>/dev/null; then
        echo "   ✓ $module available"
    else
        echo "   ❌ $module missing"
        MISSING=1
    fi
done

if [ $MISSING -eq 0 ]; then
    echo "   ✓ All dependencies available"
fi

# Final status
echo ""
echo "=============================="
if nc -z localhost 11434 2>/dev/null && [ -f "$JLITE_PATH/main.py" ]; then
    echo "✅ System ready! Run: cd $JLITE_PATH && python3 main.py"
else
    echo "⚠️  Issues found above. Fix them first."
    echo ""
    echo "Quick fix:"
    echo "  1. ollama serve  (in terminal 1)"
    echo "  2. ollama pull tinyllama  (in terminal 2)"
    echo "  3. cd $JLITE_PATH && python3 main.py"
fi
