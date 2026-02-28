#!/usr/bin/env python3
"""
J-Lite Client - Connect to remote J-Lite server on Windows
Run from your Arch Linux laptop
"""

import requests
import sys
import json

# Configuration
WINDOWS_IP = "192.168.1.X"  # Change this to your Windows laptop IP
SERVER_URL = f"http://{WINDOWS_IP}:5000"

def chat(message):
    """Send message to J-Lite"""
    try:
        response = requests.post(
            f"{SERVER_URL}/api/chat",
            json={"message": message},
            timeout=120  # 2 minute timeout
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"\nJ-Lite: {data['response']}")
            print(f"[Emotion: {data['emotion']}, Session: {data['session']}/25]\n")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to {SERVER_URL}")
        print(f"Make sure:")
        print(f"  1. Windows laptop is on same network")
        print(f"  2. server.py is running on Windows")
        print(f"  3. Windows IP is correct: {WINDOWS_IP}")
    except requests.exceptions.Timeout:
        print("❌ Request timeout (J-Lite is thinking...)")
    except Exception as e:
        print(f"❌ Error: {e}")

def get_status():
    """Check if J-Lite is online"""
    try:
        response = requests.get(f"{SERVER_URL}/api/status", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"\n✅ J-Lite Online")
            print(f"  Name: {data['name']}")
            print(f"  Emotion: {data['emotion']}")
            print(f"  Session: {data['session']}/25\n")
            return True
    except:
        return False

def get_avatar():
    """Display avatar"""
    try:
        response = requests.get(f"{SERVER_URL}/api/avatar", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(data['avatar'])
            print(data['description'])
    except:
        print("Cannot reach server")

def main():
    print("╔════════════════════════════════════════════════════════╗")
    print("║  J-Lite Remote Client                                 ║")
    print("║  Connected to Windows laptop at " + WINDOWS_IP + "    ║")
    print("╚════════════════════════════════════════════════════════╝\n")
    
    # Check connection
    if not get_status():
        print("❌ Cannot connect to J-Lite server")
        print(f"\nMake sure server.py is running on Windows at {WINDOWS_IP}:5000")
        sys.exit(1)
    
    # Interactive chat
    while True:
        try:
            user_input = input(">> ").strip()
            
            if not user_input:
                print("Tell me something!")
                continue
            
            if user_input.lower() == "exit":
                print("J-Lite: See you next time!")
                break
            
            if user_input.lower() == "avatar":
                get_avatar()
                continue
            
            if user_input.lower() == "status":
                get_status()
                continue
            
            chat(user_input)
        
        except KeyboardInterrupt:
            print("\n\nJ-Lite: Got it, heading out. Catch you later!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
