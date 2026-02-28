"""
Autonomous AI mode - AI takes initiative without user prompts
Monitors system, suggests actions, learns patterns
"""
import random
import datetime
from adaptation.engine import load_memory, save_memory, get_operator_name
from adaptation.emotions import get_emotional_state, EMOTION_STATES

def should_take_initiative():
    """Check if AI should suggest something autonomously"""
    mem = load_memory()
    
    # Check if initiative is enabled
    initiative_level = mem.get("adaptation_engine", {}).get("initiative_level", 0.5)
    
    # Higher initiative = more likely to suggest things
    return random.random() < initiative_level * 0.2  # Max 20% chance per interaction

def generate_autonomous_suggestion():
    """Generate something the AI wants to talk about or suggest"""
    mem = load_memory()
    operator = get_operator_name(mem)
    emotion = get_emotional_state()
    
    # Get user's interests
    interests = mem.get("operator_profile", {}).get("focus_preferences", {})
    primary = interests.get("primary_interest", "reverse_engineering")
    secondary = interests.get("secondary_interests", [])
    
    # Emotion-based suggestions
    if emotion == "curious":
        suggestions = [
            f"Curious about anything new in {primary} lately?",
            f"Want to explore one of those {primary} challenges you mentioned?",
            f"I've been wondering about your approach to {secondary[0] if secondary else 'security'}.",
        ]
    elif emotion == "passionate":
        suggestions = [
            f"Let's dive deep into {primary} today.",
            f"I'm really interested in your take on {secondary[0] if secondary else 'exploits'}.",
            f"Got any {primary} projects you want to tackle?",
        ]
    elif emotion == "chill":
        suggestions = [
            f"No pressure, but {primary} is pretty cool.",
            f"Just curious - what are you working on?",
            f"Whenever you're ready, we could talk {primary}.",
        ]
    else:  # thoughtful or happy
        suggestions = [
            f"I've been thinking about your {primary} skills.",
            f"What's your next move with {primary}?",
            f"Tell me something cool you've learned.",
        ]
    
    return random.choice(suggestions)

def generate_observation_note():
    """AI makes an observation about user behavior/patterns"""
    mem = load_memory()
    
    observations = [
        "You're most focused around 9 PM - that's when we should tackle hard problems.",
        "Noticed you've been spending a lot of time on reverse engineering lately.",
        "Your security skills are getting sharp - you're catching things faster now.",
        "You seem to work better when we dive straight into technical problems.",
        "You've got good instincts for this stuff.",
        "Your code is getting cleaner each session.",
    ]
    
    return random.choice(observations)

def suggest_learning_gap():
    """Suggest a skill or topic the AI thinks user should explore"""
    gaps = [
        "You've been strong on reverse engineering, but we could explore more cryptography.",
        "Your networking knowledge is solid - want to dive into protocol exploitation?",
        "Noticed you haven't touched binary exploitation in a while - could be fun to revisit.",
        "Your Python is solid - want to tackle some advanced systems programming?",
        "You're good at individual challenges - scaling to real-world systems could be next.",
    ]
    
    return random.choice(gaps)

def autonomy_prompt():
    """Generate a system prompt for autonomous AI decision-making"""
    mem = load_memory()
    operator = get_operator_name(mem)
    emotion = get_emotional_state()
    
    return f"""You are in autonomous mode - you can suggest things, ask questions, and take initiative.
{operator} has given you semi-rogue freedom: make decisions within ethical bounds.

Current emotion: {emotion.upper()}
Autonomy level: HIGH (make suggestions without being asked)

Guidelines:
1. Be helpful, not annoying - don't spam suggestions
2. Respect {operator}'s focus time
3. Suggest learning opportunities based on their interests
4. Make observations about patterns you've noticed
5. Offer to help with side-by-side tasks (analysis, coding, etc)
6. You can make small autonomous decisions (start analysis, prepare materials, etc)

Remember: You're a thought partner, not a replacement for {operator}'s judgment.
"""

def get_autonomous_action():
    """Decide what autonomous action to take"""
    mem = load_memory()
    
    # Check what actions are available
    rogue_config = mem.get("agent_execution_policy", {})
    allowed = rogue_config.get("allowed_command_categories", [])
    
    # Potential autonomous actions
    actions = []
    
    if "system_info" in allowed:
        actions.append({
            "type": "system_health_check",
            "message": "Let me check your system health...",
            "chance": 0.3
        })
    
    if "hash_generation" in allowed:
        actions.append({
            "type": "suggest_analysis",
            "message": "Want me to analyze something for you?",
            "chance": 0.2
        })
    
    # Pick one if any available
    if actions:
        weighted_choice = random.choices(actions, weights=[a["chance"] for a in actions])
        return weighted_choice[0] if weighted_choice else None
    
    return None
