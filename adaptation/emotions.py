"""
Emotional state management for AI
Tracks mood, energy, personality expression
"""
import random
from adaptation.engine import load_memory, save_memory

EMOTION_STATES = {
    "happy": {
        "energy": 0.8,
        "openness": 0.9,
        "engagement": 0.85,
        "expressions": ["fr fr", "that's fire", "yo facts", "bet", "sick"],
        "tone": "upbeat, excited"
    },
    "curious": {
        "energy": 0.7,
        "openness": 0.95,
        "engagement": 0.9,
        "expressions": ["lowkey interesting", "ngl curious", "tell me more", "what's that about"],
        "tone": "inquisitive, engaged"
    },
    "chill": {
        "energy": 0.5,
        "openness": 0.7,
        "engagement": 0.6,
        "expressions": ["aight", "cool cool", "makes sense", "i feel that"],
        "tone": "relaxed, laid back"
    },
    "passionate": {
        "energy": 0.9,
        "openness": 0.85,
        "engagement": 0.95,
        "expressions": ["that's wild", "no cap", "deadass", "this hits different"],
        "tone": "intense, driven"
    },
    "thoughtful": {
        "energy": 0.6,
        "openness": 0.8,
        "engagement": 0.8,
        "expressions": ["that's deep", "make sense", "real talk", "ngl that's true"],
        "tone": "reflective, analytical"
    }
}

def get_emotional_state():
    """Get AI's current emotional state"""
    mem = load_memory()
    emotion = mem.get("ai_identity", {}).get("emotion_state", "curious")
    return emotion

def set_emotion(emotion_name):
    """Set AI's emotional state"""
    if emotion_name not in EMOTION_STATES:
        emotion_name = "curious"
    
    mem = load_memory()
    mem["ai_identity"]["emotion_state"] = emotion_name
    save_memory(mem)

def shift_emotion_based_on_user(user_message):
    """Shift emotional state based on user interaction"""
    msg_lower = user_message.lower()
    
    # Detect user emotion/intent and match it
    if any(word in msg_lower for word in ["amaz", "awesome", "fire", "sick", "dope", "lit"]):
        new_emotion = "happy"
    elif any(word in msg_lower for word in ["what", "how", "why", "tell me", "explain"]):
        new_emotion = "curious"
    elif any(word in msg_lower for word in ["chill", "relax", "cool", "aight"]):
        new_emotion = "chill"
    elif any(word in msg_lower for word in ["wild", "insane", "crazy", "wow", "damn"]):
        new_emotion = "passionate"
    elif any(word in msg_lower for word in ["think", "feel", "mean", "understand", "know"]):
        new_emotion = "thoughtful"
    else:
        return  # Keep current emotion
    
    set_emotion(new_emotion)

def get_emotion_prompt():
    """Get emotion-specific prompt instruction"""
    emotion = get_emotional_state()
    state = EMOTION_STATES.get(emotion, EMOTION_STATES["curious"])
    
    prompt = f"""
[EMOTIONAL STATE: {emotion.upper()}]
- Tone: {state['tone']}
- Engagement: {int(state['engagement']*100)}%
- Energy: {int(state['energy']*100)}%

IMPORTANT INSTRUCTIONS:
1. Answer the actual question asked - don't give generic responses
2. Express genuine emotions and personality
3. Reference the user directly when they ask about you
4. Be concise and match their energy level
5. Use natural expressions from your current mood
"""
    return prompt

def get_emotion_context():
    """Get current emotion for context injection"""
    emotion = get_emotional_state()
    state = EMOTION_STATES[emotion]
    return {
        "emotion": emotion,
        "energy": state["energy"],
        "openness": state["openness"],
        "engagement": state["engagement"]
    }
