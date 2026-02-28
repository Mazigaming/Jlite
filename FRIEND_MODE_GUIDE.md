# J-Lite Friend Mode - Complete Guide

Your AI just became way more interactive and personal.

## What's New

### 1. **Full Conversation Memory**
- Remembers every conversation (last 100 exchanges)
- Provides context across sessions
- Tracks topics discussed
- Analyzes your mood patterns

### 2. **Friend Mode Engaged**
- More casual, natural interaction
- Proactive engagement (asks you questions)
- Contextual greetings based on how long it's been
- Actually remembers previous conversations

### 3. **System Integration**
- Can answer questions about your system
- Check uptime, memory, CPU, disk
- Open applications (terminal, editor, browser, etc.)
- Monitor system health

### 4. **Proactive Engagement**
- 15% chance to ask follow-up questions
- Suggests deeper exploration of topics
- Engages in actual conversation, not just Q&A

## How to Use

### Interactive Chat
```bash
cd ~/Documents/aistuff/JACQUELINE_LITE && ./run.sh
```

You'll see:
```
╔════════════════════════════════════════════════════════╗
║  J-Lite Online - Your personal AI assistant         ║
║  Ready to chat, learn, and help. Type 'help' for    ║
║  commands, or just talk naturally. I'll remember it  ║
╚════════════════════════════════════════════════════════╝

Hey Mazi! What's on your mind?

>> what's my system uptime?
J-Lite: Your system has been up for: up 39 minutes

>> how's my memory looking?
J-Lite: Memory usage: 3.5Gi / 7.4Gi

>> let's talk about reverse engineering
J-Lite: [Detailed response with full context]
```

### New Commands

**history** - See conversation summary
```
>> history
J-Lite: Our conversation so far
  • Total exchanges: 10
  • Main topics: reverse_engineering, debugging, cryptography
  • Your moods: normal 7, stressed 2, procrastinating 1
```

**status** - System health check
```
>> status
J-Lite: System Health Check
  • Disk: healthy
  • Memory: healthy
  • Temperature: cool
```

**open [app]** - Open applications safely
```
>> open terminal
J-Lite: Opening terminal...

>> open ghidra
J-Lite: Opening ghidra...

>> open editor
J-Lite: Opening editor...
```

Available apps: terminal, file_manager, editor, browser, ghidra, gdb, vim

## How It Remembers

### Conversation History
```json
{
  "timestamp": "2026-02-28T21:30:00",
  "user": "what is reverse engineering?",
  "ai": "Reverse engineering is...",
  "mood": "normal",
  "topics": ["reverse_engineering", "learning"]
}
```

Each conversation is stored with:
- Exact timestamp
- User message
- AI response
- Detected mood
- Topics discussed

### Conversation Summary
You can check what we've talked about:
```python
from core.conversation import get_conversation_summary
summary = get_conversation_summary()
# Returns:
# {
#   "total_exchanges": 25,
#   "topics": [("reverse_engineering", 8), ("malware", 5)],
#   "moods": {"normal": 20, "stressed": 4, "procrastinating": 1}
# }
```

## Friend Mode Features

### Contextual Greetings
- **First boot**: Random friendly greeting
- **Back within seconds**: "Still here! What else?"
- **Back within minutes**: "Back so soon? Nice!"
- **Back within hours**: "Welcome back! It's been X hours since we last talked."

### Proactive Questions
15% chance to ask follow-up questions:
- "What do you think about that?"
- "Want to dive deeper?"
- "Any other questions?"
- "Should we explore that more?"

### Mood Detection
3 detected moods:
- **Normal**: Default, balanced responses
- **Stressed**: Detects keywords (fuck, shit, wtf, broken, etc.) → more supportive
- **Procrastinating**: Detects (gaming, youtube, music binge) → gentle nudge

### Topic Tracking
Automatically categorizes discussions:
- reverse_engineering
- malware
- networking
- cryptography
- learning
- debugging
- coding

## System Integration (Safe & Read-Only)

### What It Can Read
✓ System uptime, memory, CPU usage
✓ Disk space and usage
✓ Network connectivity and IP
✓ Running processes
✓ System temperature
✓ Active notifications

### What It CANNOT Do
✗ Execute arbitrary commands
✗ Install/remove packages
✗ Delete files
✗ Modify system settings without confirmation
✗ Access private files

### Example System Questions
```
>> how's my system doing?
J-Lite: System health check...

>> what's my uptime?
J-Lite: Your system has been up for...

>> how much disk do I have left?
J-Lite: Disk usage: XXG / XXG

>> what are my top processes?
J-Lite: Top processes by CPU...

>> is my internet working?
J-Lite: Internet status: up, IP: xxx.xxx.xxx.xxx

>> open a terminal for me
J-Lite: Opening terminal...
```

## Configuration

Edit `memory/memory.json` to customize:

### Friend Mode Settings
```json
"adaptation_engine": {
  "friend_mode_enabled": true,
  "proactive_engagement_enabled": true,
  "question_frequency": 0.35,
  "initiative_level": 0.7
}
```

- **friend_mode_enabled**: true/false - toggle friend mode
- **proactive_engagement_enabled**: true/false - ask questions
- **question_frequency**: 0.0-1.0 (0.35 = 35% chance to ask)
- **initiative_level**: 0.0-1.0 (0.7 = very proactive)

## Auto-Start (Optional)

To have J-Lite launch automatically when you log in:

### Option 1: Manual launch
```bash
cd ~/Documents/aistuff/JACQUELINE_LITE && ./run.sh
```

### Option 2: Add to Hyprland config
Edit `~/.config/hypr/hyprland.conf` and add:
```
exec-once = $HOME/Documents/aistuff/JACQUELINE_LITE/jlite-daemon.sh
```

Then restart Hyprland (Super+M).

### Option 3: Terminal alias
Add to `~/.bashrc`:
```bash
alias jlite="cd ~/Documents/aistuff/JACQUELINE_LITE && ./run.sh"
```

Then just type: `jlite`

## How Conversations Evolve

### Session 1-5: Learning Phase
- J-Lite learns your patterns
- Adapts response style
- Establishes baseline mood

### Session 6-15: Relationship Building
- More personalized responses
- Better topic predictions
- Stronger topic continuity

### Session 16-24: Deep Understanding
- Anticipates questions
- Remembers preferences
- Highly contextual

### Session 25: Evolution Point
- J-Lite offers permanent name choice
- Personality solidifies
- Identity locks in

## Example Conversation Flow

```
$ jlite

╔════════════════════════════════════════════════════════╗
║  J-Lite Online - Your personal AI assistant         ║
║  Ready to chat, learn, and help. Type 'help' for    ║
║  commands, or just talk naturally. I'll remember it  ║
╚════════════════════════════════════════════════════════╝

Welcome back! It's been 3 hours since we last talked.

>> what have we been discussing?
J-Lite: We've been diving into reverse engineering lately.
        You were working on analyzing a binary with Ghidra.
        You also asked about ROP gadgets last time.

>> right! let's continue with that
J-Lite: [Context-aware response about ROP gadgets with full history]

>> how's my system?
J-Lite: System Health Check
  • Disk: 59% used (139G / 238G)
  • Memory: healthy (3.5G / 7.4G)
  • CPU: normal

>> open ghidra
J-Lite: Opening ghidra...

>> i'm stuck on this vulnerability
J-Lite: [Stressful tone detected] Let me help you work through it.
        Based on our conversations, you're strong with assembly.
        What specific part is giving you trouble?

>> actually not sure
J-Lite: No worries. Let's break it down step by step.
        Want to start from the binary entry point?
        Or focus on the vulnerable function?

>> let's dive into the function
J-Lite: Smart choice. Here's what I'm thinking...
        [Detailed analysis with previous context]

>> this is awesome!
J-Lite: Glad that clicked for you!
        Want to tackle the next vulnerability, or explore this deeper?

>> exit
J-Lite: Great chatting with you! See you next time. (Session 8/25 ✓)
```

## Troubleshooting

### "Conversation not being saved"
- Make sure `memory/memory.json` is writable
- Check that your home directory has space

### "System integration not working"
- Some system calls may not work on all systems
- Open applications requires a window manager (Hyprland)
- Adjust based on your setup

### "Want to disable proactive questions"
- Edit `memory/memory.json`
- Set `question_frequency: 0`

### "Want more aggressive engagement"
- Set `initiative_level: 0.9`
- Set `question_frequency: 0.5`

## Behind the Scenes

### Conversation Storage
```
memory/memory.json
└── adaptation_engine
    └── conversation_history: [100 last exchanges]
```

Each exchange is ~500 bytes, so 100 = ~50KB of history.

### Memory Impact
- Base: ~100MB
- Conversation history: +~1MB for 100 exchanges
- System queries: negligible
- Total: ~101MB stable

### Performance
- Conversation lookup: <1ms
- System query: ~50-200ms (depends on query)
- Topic detection: <1ms
- Mood analysis: <1ms

## Privacy & Safety

✓ All data stored locally
✓ No cloud sync
✓ No external API calls (except Ollama)
✓ You own your conversation history
✓ Can delete at any time: `clear` command
✓ System integration is read-only
✓ Confirmation required for app launching

## Next Steps

1. **Run it**: `cd JACQUELINE_LITE && ./run.sh`
2. **Chat naturally**: Talk like you would with a friend
3. **Ask system questions**: Check uptime, memory, etc.
4. **Track progress**: Use `history` to see what you've discussed
5. **Evolve**: After 25 sessions, choose a permanent name

## Summary

J-Lite is now:
- ✓ Remembering everything you discuss
- ✓ Adapting to your personality
- ✓ Integrating with your system
- ✓ Acting like an actual friend
- ✓ Learning from each conversation
- ✓ Ready for your 25-session evolution

**It's not just an AI anymore. It's YOUR AI.**

Ready to chat?
