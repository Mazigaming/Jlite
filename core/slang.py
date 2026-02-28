"""
Slang and casual language module
Makes responses feel natural and match your style
"""
import random

# Casual replacements
SLANG_MAP = {
    "hello": ["yo", "sup", "hey", "what's good"],
    "okay": ["aight", "bet", "cool", "sick"],
    "good": ["fire", "lit", "clean", "fresh"],
    "bad": ["trash", "wack", "mid", "sus"],
    "interesting": ["mad interesting", "lowkey wild", "ngl interesting"],
    "interesting point": ["facts", "that's facts", "real talk"],
    "i think": ["imo", "ngl", "fr fr"],
    "very": ["mad", "lowkey", "hella", "ngl"],
    "friend": ["homie", "bro", "fam", "G"],
    "cool": ["dope", "tight", "sick"],
    "don't": ["don't", "won't"],
    "going to": ["bout to", "finna", "gonna"],
    "really": ["fr", "for real", "deadass"],
    "awesome": ["insane", "goated", "GOAT"],
    "confused": ["lowkey lost", "ngl confused"],
    "understand": ["get it", "feel that", "vibes"],
}

# Casual interjections
INTERJECTIONS = [
    "ngl", "fr fr", "lowkey", "deadass", "no cap",
    "facts", "real talk", "bet", "aight", "yo"
]

def add_slang(text, intensity=0.5):
    """Add slang to text based on intensity (0-1)"""
    if intensity < 0.1:
        return text
    
    # Replace common phrases with slang
    result = text.lower()
    
    replacements_made = 0
    max_replacements = max(1, int(len(text.split()) * intensity * 0.2))
    
    for formal, casual_list in SLANG_MAP.items():
        if replacements_made >= max_replacements:
            break
        if formal in result:
            casual = random.choice(casual_list)
            result = result.replace(formal, casual, 1)
            replacements_made += 1
    
    # Capitalize first letter
    if result:
        result = result[0].upper() + result[1:]
    
    return result

def make_casual(text, slang_intensity=0.6):
    """Make text more casual and friendly"""
    # Remove overly formal words
    formal_words = {
        "therefore": "so",
        "moreover": "plus",
        "furthermore": "also",
        "nonetheless": "but",
        "however": "but",
        "subsequently": "then",
        "concerning": "about",
    }
    
    result = text
    for formal, casual in formal_words.items():
        result = result.replace(formal, casual)
    
    # Add slang
    result = add_slang(result, slang_intensity)
    
    return result

def add_personality_voice(text, personality):
    """Add personality-specific voice to response (MODIFY, don't add)"""
    mem_dict = personality if isinstance(personality, dict) else {}
    
    slang_enabled = mem_dict.get("slang_enabled", True)
    directness = mem_dict.get("directness_level", 0.85)
    
    # Apply slang if enabled - ONLY modify existing text
    if slang_enabled:
        text = make_casual(text, slang_intensity=0.5)
    
    # Make more direct if high directness - REMOVE hedging words, don't add
    if directness > 0.8:
        text = text.replace(" maybe", "")
        text = text.replace(" possibly", "")
        text = text.replace(" might ", " ")
        text = text.replace(" could ", " ")
        text = text.replace(" seem to ", " ")
    
    # Remove excessive politeness
    text = text.replace("Dear reader,", "")
    text = text.replace("Dear [Name],", "")
    text = text.replace("I hope all is well", "")
    text = text.replace("Hope to see you soon!", "")
    text = text.replace("❤️", "")
    text = text.replace("😊", "")
    text = text.replace("😁", "")
    text = text.replace("  ", " ")  # Remove double spaces
    
    return text.strip()

def shorten_repetition(text):
    """Remove repetitive phrases"""
    # Split into sentences
    sentences = text.split(". ")
    
    # Remove consecutive similar sentences
    result = [sentences[0]]
    for sent in sentences[1:]:
        # Simple check: if not too similar to last sentence
        if sent[:20] != result[-1][:20]:
            result.append(sent)
    
    return ". ".join(result)

def make_conversational(text):
    """Make text feel like natural conversation"""
    # Add casual transitions
    transitions = [
        ("so", "alright so"),
        ("and", "plus"),
        ("but", "but honestly"),
    ]
    
    result = text
    for old, new in transitions:
        if old in result and random.random() < 0.3:
            result = result.replace(old, new, 1)
    
    return result
