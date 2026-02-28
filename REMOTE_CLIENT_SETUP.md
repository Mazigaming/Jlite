# Remote Client Setup - Talk to J-Lite from Arch Box

## How It Works

1. **Windows laptop**: Runs `server.py` (REST API server on port 5000)
2. **Arch laptop**: Runs `client.py` (sends chat requests over network)
3. **Shared memory**: Both access same `memory.json`, so conversation is continuous

## Setup

### Step 1: Install Flask on Windows
```powershell
pip install flask requests
```

### Step 2: Start J-Lite Server on Windows
```powershell
cd C:\Users\[YourUsername]\Documents\JACQUELINE_LITE
python server.py
```

You should see:
```
🚀 J-Lite REST API Server
Listening on http://0.0.0.0:5000
```

### Step 3: Get Windows Laptop IP
On Windows, open PowerShell:
```powershell
ipconfig
```

Look for "IPv4 Address" on your WiFi adapter. Example: `192.168.1.105`

### Step 4: Update client.py on Arch Box
Edit the IP address in `client.py`:
```python
WINDOWS_IP = "192.168.1.105"  # Change to your Windows laptop IP
```

### Step 5: Install requests on Arch Box
```bash
pip install requests
```

### Step 6: Run Client from Arch Box
```bash
cd ~/Documents/aistuff/JACQUELINE_LITE
python3 client.py
```

You should see:
```
✅ J-Lite Online
  Name: J-Lite
  Emotion: curious
  Session: 13/25
```

Then you can chat!

## Usage

### Interactive Chat
```
>> how are you feeling?
J-Lite: I'm curious about what you're building...
[Emotion: curious, Session: 13/25]

>> exit
```

### Special Commands
```
avatar          # Display avatar
status          # Check J-Lite status
exit            # Disconnect
```

## How the Network Works

```
Arch Laptop         WiFi Network         Windows Laptop
   (client)                                  (server)
   
/client.py  -----> HTTP POST 5000  ----> /server.py
   |                                          |
   |                                    /main.py (LLM)
   |                                          |
   |<---- JSON response (chat + emotion) <---
   |
[display response]
```

Both laptops share the same `memory.json` file (if in same folder), so:
- Conversation history is shared
- Personality evolution is shared
- Session counter is shared
- Everything is continuous

## Networking Tips

### Find Windows IP
```powershell
# On Windows
ipconfig | findstr IPv4

# On Arch
ping -c 1 [HOSTNAME]  # If Windows hostname is shared
```

### Test Connection Before Running
```bash
# On Arch, test if Windows is reachable
ping 192.168.1.105

# Test if port 5000 is open
curl http://192.168.1.105:5000/api/status
```

### If Connection Fails

1. **Both on same WiFi?**
   - Windows must be on same network as Arch

2. **Firewall blocking?**
   - Windows: Allow Python through firewall
   - Arch: Should be fine

3. **Wrong IP?**
   - Make sure you got Windows IP from `ipconfig`
   - Not the Arch laptop IP

4. **server.py not running?**
   - Must be running on Windows BEFORE you start client

## Architecture Benefits

✅ **Separation**: Server (Windows) and Client (Arch) are separate
✅ **Scalable**: Could add multiple clients (phone, tablet, etc)
✅ **Shared Memory**: All devices update same J-Lite
✅ **Persistent**: Conversation continues across devices
✅ **Easy**: Just HTTP requests, no complex protocols

## Future Expansions

With this API, you could also:
- Add a web UI (Flask + HTML/CSS)
- Build a mobile app (send HTTP requests)
- Create a Discord bot (relay messages)
- Add authentication (API keys)
- Log all conversations to database

But for now, it's just Arch ↔ Windows remote chat.

## Troubleshooting

### "Connection refused"
- Windows server not running
- Wrong IP address
- Firewall blocking port 5000

### "Request timeout"
- J-Lite is thinking (waiting for LLM response)
- Client timeout is 120 seconds, so be patient

### "Cannot reach server"
```bash
# From Arch, debug:
ping 192.168.1.105          # Is Windows reachable?
telnet 192.168.1.105 5000   # Is port 5000 open?
curl http://192.168.1.105:5000/api/status  # API responding?
```

### "Connection reset by peer"
- Windows server crashed
- Restart `server.py` on Windows

## That's It

Now you can chat with J-Lite from your Arch laptop while the actual AI runs on your Windows laptop with the i7-6820HK.

The beauty: J-Lite runs where hardware is good (Windows), but you can interact from wherever (Arch).
