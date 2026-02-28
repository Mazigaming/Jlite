"""
Personality calibration - asks questions on startup to match YOUR style
"""
import random
from adaptation.engine import update_memory_field, load_memory

CALIBRATION_QUESTIONS = [
    {
        "q": "How do you prefer responses? (brief/casual/detailed)",
        "answers": {
            "brief": {"verbosity_level": 0.4, "wordiness_penalty": 1.3},
            "casual": {"verbosity_level": 0.6, "sarcasm_level": 0.7},
            "detailed": {"verbosity_level": 0.9, "sarcasm_level": 0.5}
        }
    },
    {
        "q": "Vibe check - are you (chill/intense/sarcastic)",
        "answers": {
            "chill": {"calmness_level": 0.8, "sarcasm_level": 0.3},
            "intense": {"calmness_level": 0.2, "directness_level": 1.0},
            "sarcastic": {"sarcasm_level": 0.9, "directness_level": 0.9}
        }
    },
    {
        "q": "Talk style? (formal/casual/slang)",
        "answers": {
            "formal": {"verbosity_level": 0.8, "slang_enabled": False},
            "casual": {"verbosity_level": 0.6, "slang_enabled": True},
            "slang": {"verbosity_level": 0.4, "slang_enabled": True, "sarcasm_level": 0.8}
        }
    },
    {
        "q": "How smart are you? (novice/intermediate/expert)",
        "answers": {
            "novice": {"explanation_level": 0.9, "assume_knowledge": 0.2},
            "intermediate": {"explanation_level": 0.6, "assume_knowledge": 0.5},
            "expert": {"explanation_level": 0.3, "assume_knowledge": 0.9}
        }
    },
    {
        "q": "Vibe - wanna be friends or professional?",
        "answers": {
            "friends": {"friend_mode_enabled": True, "formal_distance": 0.1},
            "professional": {"friend_mode_enabled": False, "formal_distance": 0.7}
        }
    }
]

def run_calibration():
    """Run personality calibration on first run"""
    print("\n" + "="*60)
    print("PERSONALITY CALIBRATION - Let's match our vibes")
    print("="*60)
    
    calibration_data = {}
    
    # Ask 3 random questions
    questions = random.sample(CALIBRATION_QUESTIONS, 3)
    
    for q_obj in questions:
        print(f"\n{q_obj['q']}")
        answers = list(q_obj['answers'].keys())
        for i, answer in enumerate(answers, 1):
            print(f"  {i}. {answer}")
        
        choice = input("Pick (1-{}): ".format(len(answers))).strip()
        try:
            chosen_idx = int(choice) - 1
            chosen_answer = answers[chosen_idx]
            calibration_data.update(q_obj['answers'][chosen_answer])
        except:
            pass
    
    print("\n✓ Calibration complete. Adjusting personality...\n")
    
    # Update memory with calibration
    mem = load_memory()
    personality = mem.get("ai_identity", {}).get("personality_profile", {})
    
    # Apply calibration adjustments
    for key, value in calibration_data.items():
        if key in personality:
            personality[key] = value
    
    mem["ai_identity"]["personality_profile"] = personality
    mem["adaptation_engine"]["calibrated"] = True
    
    from adaptation.engine import save_memory
    save_memory(mem)
    
    return calibration_data

def should_calibrate():
    """Check if first-time calibration needed"""
    mem = load_memory()
    return not mem.get("adaptation_engine", {}).get("calibrated", False)
