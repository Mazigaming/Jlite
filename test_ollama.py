#!/usr/bin/env python3
"""Quick test to see if Ollama is actually reachable"""

import urllib.request
import json
import sys

host = "127.0.0.1"
port = 11434

print(f"Testing Ollama connection to {host}:{port}")
print("-" * 50)

# Test 1: Basic socket connection
print("\n1. Socket connection test...")
import socket
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2)
    result = sock.connect_ex((host, port))
    sock.close()
    
    if result == 0:
        print(f"   ✅ Socket connection successful")
    else:
        print(f"   ❌ Socket connection failed (error code: {result})")
        print(f"   Make sure: ollama serve is running")
        sys.exit(1)
except Exception as e:
    print(f"   ❌ Socket error: {e}")
    sys.exit(1)

# Test 2: HTTP connection
print("\n2. HTTP connection test...")
url = f"http://{host}:{port}/api/tags"
try:
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=5) as response:
        data = json.loads(response.read().decode())
        print(f"   ✅ HTTP connection successful")
        print(f"   Available models: {[m['name'] for m in data.get('models', [])]}")
except urllib.error.URLError as e:
    print(f"   ❌ URL Error: {e.reason}")
    sys.exit(1)
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

# Test 3: Generate request
print("\n3. LLM generation test...")
url = f"http://{host}:{port}/api/generate"
data = {
    "model": "tinyllama:latest",
    "prompt": "Say 'Hello, World!'",
    "stream": False,
}

try:
    json_data = json.dumps(data).encode('utf-8')
    req = urllib.request.Request(
        url,
        data=json_data,
        headers={'Content-Type': 'application/json'},
        method='POST'
    )
    
    with urllib.request.urlopen(req, timeout=60) as response:
        result = ""
        for line in response:
            chunk = json.loads(line.decode('utf-8'))
            result += chunk.get("response", "")
        
        print(f"   ✅ Generation successful")
        print(f"   Response: {result[:100]}")
except urllib.error.URLError as e:
    print(f"   ❌ URL Error: {e.reason}")
    sys.exit(1)
except Exception as e:
    print(f"   ❌ Error: {type(e).__name__}: {e}")
    sys.exit(1)

print("\n" + "=" * 50)
print("✅ All tests passed! Ollama is working correctly.")
print("\nNow run J-Lite:")
print("  cd /home/mazito/Documents/aistuff/JACQUELINE_LITE")
print("  python3 main.py")
