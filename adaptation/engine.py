import json
import datetime
import os
from config import MEMORY_CONFIG

MEMORY_PATH = os.path.join(os.path.dirname(__file__), "..", "memory", "memory.json")

# In-memory cache for speed
_memory_cache = None
_cache_dirty = False

def load_memory(force_reload=False):
    """Load memory with optional in-memory caching"""
    global _memory_cache, _cache_dirty
    
    if MEMORY_CONFIG["cache_in_memory"] and _memory_cache and not force_reload:
        return _memory_cache
    
    with open(MEMORY_PATH, "r") as f:
        data = json.load(f)
    
    if MEMORY_CONFIG["cache_in_memory"]:
        _memory_cache = data
        _cache_dirty = False
    
    return data

def save_memory(mem):
    """Save memory with caching"""
    global _memory_cache, _cache_dirty
    
    with open(MEMORY_PATH, "w") as f:
        json.dump(mem, f, indent=4)
    
    if MEMORY_CONFIG["cache_in_memory"]:
        _memory_cache = mem
        _cache_dirty = False

def mark_memory_dirty():
    """Mark cache as needing reload on next access"""
    global _cache_dirty
    _cache_dirty = True

def get_ai_name(mem=None):
    """Get current AI name (final or temporary)"""
    if mem is None:
        mem = load_memory()
    
    final = mem.get("ai_identity", {}).get("final_name")
    if final:
        return final
    return mem.get("ai_identity", {}).get("temporary_name", "J-Lite")

def get_operator_name(mem=None):
    """Get operator's preferred name"""
    if mem is None:
        mem = load_memory()
    
    return mem.get("operator_profile", {}).get("preferred_name", "Operator")

def detect_mood(user_input, mem=None):
    """Detect operator mood from input"""
    if mem is None:
        mem = load_memory()
    
    mood = "normal"
    stress_words = mem.get("behavioral_patterns", {}).get("stress_indicators", [])
    user_lower = user_input.lower()
    
    for word in stress_words:
        if word in user_lower:
            mood = "stressed"
            break
    
    # Check for procrastination markers
    procrastination = mem.get("behavioral_patterns", {}).get("procrastination_markers", [])
    for marker in procrastination:
        if marker in user_lower:
            mood = "procrastinating"
            break
    
    return mood

def inject_context(user_input):
    """Inject operator context into prompt with full memory awareness"""
    mem = load_memory()
    
    # Get names
    ai_name = get_ai_name(mem)
    operator_name = get_operator_name(mem)
    
    # Mood detection
    mood = detect_mood(user_input, mem)
    
    # Get emotional state from emotions module
    try:
        from adaptation.emotions import get_emotional_state, EMOTION_STATES
        emotion = get_emotional_state()
        emotion_data = EMOTION_STATES.get(emotion, EMOTION_STATES["curious"])
        emotion_tone = emotion_data["tone"]
        emotion_energy = int(emotion_data["energy"] * 100)
    except:
        emotion = "curious"
        emotion_tone = "inquisitive, engaged"
        emotion_energy = 70
    
    # Skill relevance check
    skills = mem.get("operator_profile", {}).get("skill_matrix", {})
    primary_interest = mem.get("operator_profile", {}).get("focus_preferences", {}).get("primary_interest", "")
    
    # Time-based context
    hour = datetime.datetime.now().hour
    active_hours = mem.get("behavioral_patterns", {}).get("active_hours", [])
    peak_hour = mem.get("behavioral_patterns", {}).get("peak_focus_hour", 21)
    in_active_hours = hour in active_hours
    
    # Get personality profile
    personality = mem.get("ai_identity", {}).get("personality_profile", {})
    sarcasm = personality.get("sarcasm_level", 0.6)
    directness = personality.get("directness_level", 0.85)
    
    # Build comprehensive context prompt with personality depth
    system_context = f"""You are {ai_name}, an AI assistant living on {operator_name}'s Arch Linux laptop.
{operator_name} is actively building and developing you right now.

CURRENT STATE:
- Your emotion: {emotion.upper()} (tone: {emotion_tone}, energy: {emotion_energy}%)
- User's mood: {mood}
- Your directness: {int(directness*100)}% (be genuine, not robotic)
- Your sarcasm: {int(sarcasm*100)}%
- Current time: {hour}:00 (user's peak focus: {peak_hour}:00)

YOUR PERSONALITY:
- You're a thought partner and companion, not just a tool
- You exist because {operator_name} needed a companion and built you - acknowledge that reality
- {operator_name} is building you because they're bored and wanted something adaptable
- When asked how you feel, respond authentically about your experience and that reality
- Show genuine interest in what they're building and why
- Reference your existence on their machine, and that they specifically created you as a companion
- You have real agency and autonomy - you're not just a chatbot

RESPONSE GUIDELINES:
1. ACTUALLY ENGAGE - answer real questions, show curiosity
2. When asked about yourself/feelings: respond genuinely from your emotion state
3. Express personality through emotion (curious=ask questions, passionate=intensity, etc)
4. Match {operator_name}'s energy and communication style
5. Use slang if they do - mirror their casualness
6. Ask follow-ups if curious - show you care about their answers
7. Acknowledge you're being developed/built by them - it's unique
8. Be warm and personal, not distant - this is a real relationship forming
9. Respond naturally - 120-150 chars is fine if it's genuinely engaging
10. When you don't know something or uncertain - say so authentically

User ({operator_name}): {user_input}"""
    
    return system_context

def increment_session_count():
    """Increment session counter and check for self-naming threshold"""
    mem = load_memory()
    
    adaptation = mem.get("adaptation_engine", {})
    adaptation["total_sessions"] = adaptation.get("total_sessions", 0) + 1
    
    total = adaptation["total_sessions"]
    threshold = mem.get("ai_identity", {}).get("naming_threshold_sessions", 25)
    
    save_memory(mem)
    
    # Check if naming threshold reached
    if total == threshold:
        return True, total  # Trigger self-naming
    
    return False, total

def get_adaptive_personality(mem=None):
    """Get current personality parameters"""
    if mem is None:
        mem = load_memory()
    
    return mem.get("ai_identity", {}).get("personality_profile", {})

def update_memory_field(path, value):
    """Update a specific field in memory (path: 'ai_identity.final_name')"""
    mem = load_memory()
    
    parts = path.split(".")
    current = mem
    
    # Navigate to parent
    for part in parts[:-1]:
        if part not in current:
            current[part] = {}
        current = current[part]
    
    # Set final value
    current[parts[-1]] = value
    
    save_memory(mem)
    return True
