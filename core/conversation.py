"""
Conversation history and memory management
Stores full conversations for context and learning
"""
import json
import datetime
from adaptation.engine import load_memory, save_memory

def add_to_history(user_message, ai_response):
    """Add conversation exchange to history"""
    mem = load_memory()
    
    exchange = {
        "timestamp": datetime.datetime.now().isoformat(),
        "user": user_message,
        "ai": ai_response,
        "mood": detect_conversation_mood(user_message),
        "topics": extract_topics(user_message)
    }
    
    history = mem.get("adaptation_engine", {}).get("conversation_history", [])
    history.append(exchange)
    
    # Keep last 100 exchanges
    if len(history) > 100:
        history = history[-100:]
    
    mem["adaptation_engine"]["conversation_history"] = history
    save_memory(mem)

def get_conversation_context(num_exchanges=5):
    """Get recent conversation for context"""
    mem = load_memory()
    history = mem.get("adaptation_engine", {}).get("conversation_history", [])
    
    if not history:
        return "No previous conversations"
    
    recent = history[-num_exchanges:]
    context = "Recent conversation context:\n"
    
    for ex in recent:
        context += f"\nYou: {ex['user'][:100]}\n"
        context += f"AI: {ex['ai'][:100]}\n"
    
    return context

def get_last_conversation_gap():
    """Get time since last conversation"""
    mem = load_memory()
    history = mem.get("adaptation_engine", {}).get("conversation_history", [])
    
    if not history:
        return None
    
    last = history[-1]["timestamp"]
    last_time = datetime.datetime.fromisoformat(last)
    now = datetime.datetime.now()
    gap = (now - last_time).total_seconds()
    
    if gap < 60:
        return f"{int(gap)} seconds ago"
    elif gap < 3600:
        return f"{int(gap/60)} minutes ago"
    elif gap < 86400:
        return f"{int(gap/3600)} hours ago"
    else:
        return f"{int(gap/86400)} days ago"

def detect_conversation_mood(user_message):
    """Detect mood from message"""
    mem = load_memory()
    stress_words = mem.get("behavioral_patterns", {}).get("stress_indicators", [])
    procrastination = mem.get("behavioral_patterns", {}).get("procrastination_markers", [])
    
    msg_lower = user_message.lower()
    
    if any(word in msg_lower for word in stress_words):
        return "stressed"
    if any(word in msg_lower for word in procrastination):
        return "procrastinating"
    return "normal"

def extract_topics(user_message):
    """Simple topic extraction"""
    keywords = {
        "reverse_engineering": ["reverse", "binary", "assembly", "disass", "ghidra", "ida"],
        "malware": ["malware", "virus", "trojan", "exploit"],
        "networking": ["network", "packet", "protocol", "tcp", "udp"],
        "cryptography": ["crypto", "encrypt", "hash", "rsa", "aes"],
        "learning": ["learn", "teach", "explain", "how to", "tutorial"],
        "debugging": ["debug", "gdb", "crash", "core dump"],
        "coding": ["code", "python", "rust", "c++", "script"]
    }
    
    topics = []
    msg_lower = user_message.lower()
    
    for topic, keywords_list in keywords.items():
        if any(kw in msg_lower for kw in keywords_list):
            topics.append(topic)
    
    return topics[:3]  # Top 3 topics

def get_conversation_summary():
    """Get summary of conversation history"""
    mem = load_memory()
    history = mem.get("adaptation_engine", {}).get("conversation_history", [])
    
    if not history:
        return {
            "total_exchanges": 0,
            "topics": [],
            "moods": {"normal": 0, "stressed": 0, "procrastinating": 0}
        }
    
    moods = {"normal": 0, "stressed": 0, "procrastinating": 0}
    topics_count = {}
    
    for ex in history:
        mood = ex.get("mood", "normal")
        moods[mood] = moods.get(mood, 0) + 1
        
        for topic in ex.get("topics", []):
            topics_count[topic] = topics_count.get(topic, 0) + 1
    
    return {
        "total_exchanges": len(history),
        "topics": sorted(topics_count.items(), key=lambda x: x[1], reverse=True),
        "moods": moods,
        "first_message": history[0]["user"] if history else None,
        "last_message": history[-1]["user"] if history else None
    }

def has_talked_about(topic):
    """Check if we've discussed a topic before"""
    summary = get_conversation_summary()
    topics = [t[0] for t in summary["topics"]]
    return topic in topics
