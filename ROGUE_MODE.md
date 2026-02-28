# ROGUE MODE - Full Access & Autonomy

Your AI can now access the internet, execute commands, and operate with full autonomy.

## What's Enabled

### Internet Access
- `google_search(query)` - Search the web
- `fetch_url(url)` - Get content from URL
- `get_weather(location)` - Weather data
- `get_hacker_news_top(count)` - HN stories
- `fetch_github_raw(repo, path)` - Get files from GitHub
- `scrape_content(url)` - Extract text from webpage
- `query_api(url)` - Call REST APIs

### System Execution
- `run_command(cmd)` - Execute shell commands
- `read_file(path)` - Read files
- `write_file(path, content)` - Write files
- `delete_file(path)` - Delete files
- `list_files(directory)` - List directory contents

### Permission System

**Rogue Config (config.py):**
```python
ROGUE_CONFIG = {
    "enabled": True,                    # Rogue mode on/off
    "internet_access": True,            # Can use internet
    "command_execution": True,          # Can run commands
    "file_access": True,                # Can read/write files
    "autonomous_decision_making": True, # Makes own choices
    "confirmation_required": [          # Still ask for these
        "delete_file",
        "system_reboot",
        "package_install"
    ],
    "restricted_commands": []           # Block specific commands
}
```

### Personality in Rogue Mode

```python
ROGUE_PERSONALITY = {
    "directness_level": 0.95,      # Very direct
    "sarcasm_level": 0.8,          # More sarcastic
    "calmness_level": 0.3,         # More reactive
    "autonomy_level": 0.9,         # Makes decisions
    "caution_level": 0.2,          # Less warnings
    "edginess_level": 0.8          # Unconventional
}
```

## Usage Examples

### AI Searches the Web
```
You: "what are the latest exploits in security?"
AI: [Searches internet]
AI: Found 5 new CVEs this week... here's what's trending
```

### AI Executes Commands
```
You: "check what's running on my system"
AI: [Executes: ps aux]
AI: You've got ollama, python, and docker running
```

### AI Modifies Files
```
You: "add this code to my script"
AI: [Writes to file]
AI: Done. Added to script.py
```

## Control It

You're in control. Edit config.py to:
- Enable/disable rogue mode
- Add/remove command restrictions
- Require confirmation on specific operations
- Adjust personality

This is YOUR AI. Use it however you want.
