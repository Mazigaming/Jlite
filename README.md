# JACQUELINE_LITE - Fast AI Assistant

A lightweight, optimized personal AI assistant that runs locally on your machine using Ollama.

## Quick Start

### 1. Ensure Ollama is Running
```bash
ollama serve
```

### 2. Run J-Lite
```bash
cd JACQUELINE_LITE
./run.sh
```

### 3. Start Chatting
```
J-Lite Online | Use 'help' for commands
>> hello
Hi there! What can I help you with today?

>> help
J-Lite Commands:
  help       - Show this help
  scan       - Scan for process anomalies
  cache      - Show cache statistics
  clear      - Clear response cache
  exit       - Exit the program
```

## Features

### Performance
- **Response Caching**: Repeated questions answered instantly
- **Optimized Model**: tinyllama (0.6GB) for speed
- **Smart Prompts**: Compact context injection
- **Memory Caching**: Zero disk I/O overhead
- **Connection Pooling**: Reused HTTP connections

### Functionality
- **Chat**: Natural conversation with personality
- **Process Monitor**: Detect anomalies (`scan` command)
- **Cache Stats**: View performance metrics
- **Graceful Exit**: Clean shutdown handling

## Performance

```
First query (cold):    ~19 seconds
Cached query:          < 1 millisecond
Typical speedup:       5-10x with caching
```

## System Requirements

- Python 3.10+
- Ollama (http://localhost:11434)
- 2+ CPU cores
- 100MB RAM free
- 1GB+ disk (for models)

## Configuration

Edit `config.py` to customize:
- LLM model (tinyllama/neural-chat)
- Temperature (creativity vs focus)
- Max tokens (response length)
- Response cache size
- Connection timeout

## Files

- `main.py` - Main interactive loop
- `config.py` - All configuration
- `core/llm.py` - LLM interface with caching
- `adaptation/engine.py` - Context injection & memory
- `monitoring/process_monitor.py` - Process anomaly detection
- `memory/memory.json` - Persistent operator profile
- `venv/` - Python environment with dependencies
- `run.sh` - Fast-start script

## Advanced Usage

### Run Benchmark
```bash
./venv/bin/python benchmark.py
```

### Direct Python API
```python
from core.llm import ask_llm, get_cache_stats
from adaptation.engine import inject_context

# Get a response
response = ask_llm("hello")

# Check cache
stats = get_cache_stats()
print(f"Cached: {stats['cached_responses']}/{stats['cache_size']}")

# Inject operator context
prompt = inject_context("what should I do?")
```

### Non-Interactive Mode
```bash
echo "hello" | ./venv/bin/python main.py
echo -e "what is rust?\nexit" | ./venv/bin/python main.py
```

## Optimization Tips

1. **Keep J-Lite Running**: First query loads model (~15s), subsequent queries are faster
2. **Use Cache**: Repeat similar questions for instant answers
3. **Short Prompts**: Faster processing ("code this" vs "please write a complete program that...")
4. **Monitor Cache**: Check stats with `cache` command
5. **Close Other Apps**: Ollama needs RAM for model

## Troubleshooting

**"Connection error"**
- Make sure Ollama is running: `ollama serve`
- Check port: `lsof -i :11434`

**"Very slow responses"**
- First query loads model (normal, ~15s)
- Use `cache` command to see if hits are working
- Try `neural-chat` model for better quality (slower)

**"Out of memory"**
- Close unnecessary applications
- Reduce cache size in config.py
- Switch to neural-chat or increase timeout

## Model Options

- **tinyllama** (0.6GB) - Fastest, good for quick answers
- **neural-chat** (4.1GB) - Slower, better quality

## Architecture

```
User Input → Cache Check → Cached? → Yes → Instant Response
                           ↓ No
                    Inject Context → LLM Query → Cache Result → Response
```

## Memory Profile

- Base runtime: ~80MB
- With cache (100 responses): +5-10MB
- Total stable: ~100MB

## Author Notes

This is an optimized personal AI with:
- Fast response caching for repeated queries
- Process monitoring for system health
- Personality based on operator mood
- Efficient memory management
- Local-only execution (no cloud)

Fully functional and ready for daily use!
