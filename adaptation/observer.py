"""
Auto-observe user style and adapt AI personality in real-time
No questions, just watch and learn
"""
import re
from adaptation.engine import load_memory, save_memory

def analyze_user_message(message):
    """Analyze a user message to extract style markers"""
    style = {
        "message_length": len(message.split()),
        "uses_slang": False,
        "uses_abbreviations": False,
        "is_formal": False,
        "uses_questions": False,
        "use_exclamations": False,
        "emotional_intensity": 0.5,
        "directness": 0.5,
        "casualness": 0.5,
    }
    
    msg_lower = message.lower()
    
    # Detect slang
    slang_words = ["yo", "lit", "fire", "sick", "bet", "fr", "ngl", "lowkey", "deadass", "sus", "fam", "bro", "homie", "dope"]
    if any(word in msg_lower for word in slang_words):
        style["uses_slang"] = True
        style["casualness"] += 0.2
    
    # Detect abbreviations
    abbreviations = ["tbh", "ngl", "fr", "imo", "btw", "lol", "omg", "wtf", "lmao"]
    if any(abbr in msg_lower for abbr in abbreviations):
        style["uses_abbreviations"] = True
        style["casualness"] += 0.15
    
    # Detect formality (long words, complex sentences)
    if len(message.split()) > 15:
        style["is_formal"] = True
        style["casualness"] -= 0.2
    
    # Detect questions
    if "?" in message:
        style["uses_questions"] = True
        style["directness"] -= 0.1
    
    # Detect exclamations
    if "!" in message:
        style["use_exclamations"] = True
        style["emotional_intensity"] += 0.2
    
    # Punctuation analysis
    if message.count("...") > 0:
        style["casualness"] += 0.1
    
    # Curse words = casual/direct
    if any(word in msg_lower for word in ["fuck", "shit", "damn", "hell"]):
        style["directness"] += 0.2
        style["casualness"] += 0.3
    
    # Normalize values
    style["casualness"] = max(0, min(1, style["casualness"]))
    style["directness"] = max(0, min(1, style["directness"]))
    style["emotional_intensity"] = max(0, min(1, style["emotional_intensity"]))
    
    return style

def update_personality_from_observation(user_message):
    """Observe user message and adapt AI personality"""
    style = analyze_user_message(user_message)
    
    mem = load_memory()
    personality = mem.get("ai_identity", {}).get("personality_profile", {})
    
    # Smooth adaptation (don't change too drastically)
    adaptation_rate = 0.1  # 10% shift per message
    
    # Adapt sarcasm based on user's casualness
    current_sarcasm = personality.get("sarcasm_level", 0.6)
    target_sarcasm = style["casualness"] * 0.8  # Casual users = more sarcasm
    personality["sarcasm_level"] = current_sarcasm + (target_sarcasm - current_sarcasm) * adaptation_rate
    
    # Adapt directness based on user's directness
    current_directness = personality.get("directness_level", 0.85)
    target_directness = style["directness"]
    personality["directness_level"] = current_directness + (target_directness - current_directness) * adaptation_rate
    
    # Adapt verbosity based on user message length
    if style["message_length"] < 5:
        personality["verbosity_level"] = min(0.4, personality.get("verbosity_level", 0.6) - adaptation_rate * 0.2)
    elif style["message_length"] > 20:
        personality["verbosity_level"] = max(0.7, personality.get("verbosity_level", 0.6) + adaptation_rate * 0.1)
    
    # Enable slang if user uses it
    if style["uses_slang"] or style["uses_abbreviations"]:
        personality["slang_enabled"] = True
    
    # Increase emotional intensity if user is emotional
    if style["emotional_intensity"] > 0.7:
        personality["calmness_level"] = min(0.5, personality.get("calmness_level", 0.4) - adaptation_rate * 0.1)
    
    # Save back
    mem["ai_identity"]["personality_profile"] = personality
    
    # Track observation count
    observations = mem.get("adaptation_engine", {}).get("observation_count", 0)
    mem["adaptation_engine"]["observation_count"] = observations + 1
    
    # Track that we're using observation-based adaptation
    mem["adaptation_engine"]["using_observer"] = True
    
    save_memory(mem)
    
    return personality

def get_user_style_summary():
    """Get a summary of observed user style"""
    mem = load_memory()
    personality = mem.get("ai_identity", {}).get("personality_profile", {})
    observations = mem.get("adaptation_engine", {}).get("observation_count", 0)
    
    return {
        "observations": observations,
        "sarcasm": personality.get("sarcasm_level", 0.6),
        "directness": personality.get("directness_level", 0.85),
        "verbosity": personality.get("verbosity_level", 0.6),
        "uses_slang": personality.get("slang_enabled", False),
        "confidence": min(1.0, observations / 25)  # Full confidence after 25 messages
    }
