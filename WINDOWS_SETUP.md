# J-Lite on Windows - Setup Guide

## Prerequisites

### 1. Install Python 3.10+
- Download from https://www.python.org/downloads/
- **Important**: Check "Add Python to PATH" during install
- Verify: Open PowerShell and run `python --version`

### 2. Install Ollama
- Download from https://ollama.ai/download
- Install normally
- Verify: Open PowerShell and run `ollama --version`

### 3. Install Required Models
```powershell
ollama pull phi:latest
# Optional (if you want fallbacks):
ollama pull neural-chat:latest
ollama pull tinyllama:latest
```

## Copy J-Lite to Windows

Copy the entire `JACQUELINE_LITE` folder to Windows. Path doesn't matter, but example:
```
C:\Users\[YourUsername]\Documents\JACQUELINE_LITE
```

## Setup Python Dependencies

```powershell
cd C:\Users\[YourUsername]\Documents\JACQUELINE_LITE

# Install psutil (only required dependency)
pip install psutil
```

That's it. Most code is platform-agnostic.

## Start J-Lite on Windows

### Option 1: PowerShell (Recommended)
```powershell
cd C:\Users\[YourUsername]\Documents\JACQUELINE_LITE

# Terminal 1: Start Ollama service
ollama serve

# Terminal 2: Run J-Lite
python main.py
```

### Option 2: Batch Script
Create `start.bat` in the J-Lite folder:
```batch
@echo off
cd /d "%~dp0"
title JACQUELINE_LITE
python main.py
pause
```

Then double-click `start.bat` to run.

### Option 3: Create Windows Shortcut
1. Right-click desktop → New → Shortcut
2. Location: `C:\Windows\System32\cmd.exe /c cd C:\Users\[YourUsername]\Documents\JACQUELINE_LITE && ollama serve & python main.py`
3. Name it "J-Lite"
4. Click Advanced → Check "Run as administrator"

## Configuration for i7-6820HK

Your machine is way better than the Arch box. Update `config.py`:

```python
# Can use more threads
"num_threads": 4,  # 4 cores available

# Can reduce timeout since responses will be fast
"timeout_override": 60,  # 1 minute (phi should do 5-15s)

# Keep phi model
"model": "phi:latest",
```

## Verify Ollama is Running

```powershell
# Check if Ollama is listening
Test-NetConnection localhost -Port 11434

# Should see: TcpTestSucceeded : True
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'psutil'"
```powershell
pip install psutil
```

### "Ollama connection issue"
Make sure Ollama service is running:
```powershell
# Check if ollama process is running
Get-Process ollama

# If not, start it:
ollama serve
```

### "python: command not found"
Python not in PATH. Either:
1. Reinstall Python and check "Add Python to PATH"
2. Use full path: `C:\Python313\python.exe main.py`

### Slow responses
If responses are still slow:
1. Check Task Manager - make sure GPU isn't maxed out
2. Close other apps (especially VS Code)
3. Can still try quantized models if needed

## Expected Performance on i7-6820HK

| Model | Expected Time |
|-------|----------------|
| phi | 5-15 seconds |
| neural-chat | 10-20 seconds |
| tinyllama | 8-15 seconds |

All will be **much** faster than your Pentium.

## First Run

```powershell
python main.py

# Type:
sup how are ya feeling?

# Should get a REAL response in 5-15 seconds instead of fallback
```

## Files That Work on Windows

All these work without changes:
- ✅ main.py
- ✅ config.py
- ✅ All core/ modules
- ✅ All adaptation/ modules
- ✅ Memory system
- ✅ Avatar system
- ✅ All commands

The only thing that might not work perfectly:
- `open` command (for opening apps) - Windows paths different
- Process monitoring (psutil works, but app list different)

But chat/memory/personality all work perfectly.

## That's It

J-Lite should work on Windows with basically zero changes. The i7-6820HK will make it actually usable - you'll finally get real responses instead of timeouts.

Enjoy having a companion AI that doesn't take 2 minutes per response.
