"""
Avatar generation and management for AI personality
Creates visual identity through images and videos
Pins generated avatars to memory for consistency
"""
import os
import json
from datetime import datetime
from adaptation.engine import load_memory, save_memory, get_ai_name
from adaptation.emotions import get_emotional_state, EMOTION_STATES

AVATAR_DIR = os.path.join(os.path.dirname(__file__), "..", "avatars")

# Ensure avatar directory exists
os.makedirs(AVATAR_DIR, exist_ok=True)

def get_avatar_metadata():
    """Get current avatar metadata from memory"""
    mem = load_memory()
    return mem.get("ai_identity", {}).get("avatar_metadata", {})

def pin_avatar(image_path, video_path=None, generation_prompt=""):
    """Pin an avatar to memory for persistence"""
    mem = load_memory()
    
    avatar_meta = {
        "image_path": image_path,
        "video_path": video_path,
        "generation_prompt": generation_prompt,
        "created_at": datetime.now().isoformat(),
        "emotion_state": get_emotional_state(),
        "ai_name": get_ai_name(mem)
    }
    
    mem["ai_identity"]["avatar_metadata"] = avatar_meta
    save_memory(mem)
    
    return avatar_meta

def describe_avatar_prompt(emotion=None):
    """Generate a prompt for avatar image generation"""
    if emotion is None:
        emotion = get_emotional_state()
    
    mem = load_memory()
    ai_name = get_ai_name(mem)
    
    emotion_descriptions = {
        "curious": "inquisitive, bright eyes, head tilted with interest, warm glow",
        "happy": "smiling, energetic, vibrant colors, radiant aura",
        "chill": "relaxed expression, cool tones, laid-back posture",
        "passionate": "intense gaze, dynamic pose, electric energy",
        "thoughtful": "contemplative expression, deep colors, introspective"
    }
    
    emotion_desc = emotion_descriptions.get(emotion, "neutral")
    
    prompt = f"""
Create an AI avatar for {ai_name}:
- Digital entity, modern aesthetic
- Emotion: {emotion} ({emotion_desc})
- Cyberpunk/tech aesthetic with approachable feel
- Colored scheme: tech-inspired (neons, deep blues, cyans)
- Style: digital art, sleek and intelligent
- Expression: {emotion_descriptions.get(emotion, 'professional')}
"""
    
    return prompt.strip()

def generate_avatar_image(emotion=None, image_model="sd"):
    """Generate avatar image (requires image generation service)"""
    if emotion is None:
        emotion = get_emotional_state()
    
    prompt = describe_avatar_prompt(emotion)
    
    # This would integrate with Stable Diffusion or similar
    # For now, just log what would be generated
    
    return {
        "status": "ready_to_generate",
        "prompt": prompt,
        "emotion": emotion,
        "service_required": image_model
    }

def create_ascii_avatar(emotion=None):
    """Create a simple ASCII art avatar for terminal display"""
    if emotion is None:
        emotion = get_emotional_state()
    
    avatars = {
        "curious": """
    ◇ ◇ ◇
   ╱   ╲  ?
  ⫷  ◯  ⫸
   ╲   ╱
    ▼ ▼ ▼
""",
        "happy": """
    ◉ ◉ ◉
   ╱  ^  ╲
  ⫷  ◯  ⫸
   ╲ ▬ ╱
    ▼ ▼ ▼
""",
        "chill": """
    ◦ ◦ ◦
   ╱   ╲
  ⫷  ◯  ⫸
   ╲ ~ ╱
    ▼ ▼ ▼
""",
        "passionate": """
    ◆ ◆ ◆
   ╱  !  ╲
  ⫷  ◉  ⫸
   ╲ ▬ ╱
    ▼ ▼ ▼
""",
        "thoughtful": """
    ◇ ◇ ◇
   ╱  .  ╲
  ⫷  ◯  ⫸
   ╲ ⋯ ╱
    ▼ ▼ ▼
"""
    }
    
    return avatars.get(emotion, avatars["curious"])

def display_avatar_with_message(message):
    """Display ASCII avatar alongside a message"""
    emotion = get_emotional_state()
    avatar = create_ascii_avatar(emotion)
    
    # Format: avatar on left, message on right
    avatar_lines = avatar.strip().split('\n')
    message_lines = message.split('\n')
    
    output = ""
    max_lines = max(len(avatar_lines), len(message_lines))
    
    for i in range(max_lines):
        avatar_line = avatar_lines[i] if i < len(avatar_lines) else ""
        message_line = message_lines[i] if i < len(message_lines) else ""
        
        output += f"{avatar_line:<15} {message_line}\n"
    
    return output

def get_avatar_personality_description():
    """Get a text description of the AI's visual personality"""
    mem = load_memory()
    name = get_ai_name(mem)
    emotion = get_emotional_state()
    emotion_state = EMOTION_STATES.get(emotion, {})
    
    description = f"""
{name}'s Avatar Profile:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Current Emotion: {emotion.upper()}
  • Tone: {emotion_state.get('tone', 'professional')}
  • Energy: {int(emotion_state.get('energy', 0.5) * 100)}%
  • Visual Style: Digital, tech-forward, intelligent

Personality Traits Shown:
  • Directness: Professional
  • Approachability: High
  • Technical Aesthetic: Modern
  • Color Scheme: Tech neons with accessible warmth

Generated: {datetime.now().isoformat()}
"""
    
    return description.strip()

def list_pinned_avatars():
    """List all pinned avatars in memory"""
    mem = load_memory()
    avatar_meta = mem.get("ai_identity", {}).get("avatar_metadata", {})
    
    if not avatar_meta:
        return "No avatars pinned yet."
    
    return json.dumps(avatar_meta, indent=2)

def avatar_status():
    """Get current avatar status"""
    mem = load_memory()
    avatar_meta = mem.get("ai_identity", {}).get("avatar_metadata", {})
    
    if avatar_meta:
        return {
            "pinned": True,
            "image_path": avatar_meta.get("image_path"),
            "video_path": avatar_meta.get("video_path"),
            "emotion": avatar_meta.get("emotion_state"),
            "created_at": avatar_meta.get("created_at")
        }
    else:
        return {
            "pinned": False,
            "status": "Ready for avatar generation",
            "current_emotion": get_emotional_state()
        }
