"""
Smart self-naming: AI analyzes operator over 25 sessions and chooses THE perfect name
Not just offering options - actually picks the one that fits best
"""
import json
from adaptation.engine import load_memory, update_memory_field
from core.conversation import get_conversation_summary

def analyze_operator_profile():
    """Deep analysis of operator to find perfect name"""
    mem = load_memory()
    summary = get_conversation_summary()
    
    analysis = {
        "primary_focus": mem.get("operator_profile", {}).get("focus_preferences", {}).get("primary_interest", "unknown"),
        "top_skill": max(
            mem.get("operator_profile", {}).get("skill_matrix", {}).items(),
            key=lambda x: x[1]
        )[0] if mem.get("operator_profile", {}).get("skill_matrix") else "unknown",
        "personality": mem.get("ai_identity", {}).get("personality_profile", {}),
        "directness": mem.get("ai_identity", {}).get("personality_profile", {}).get("directness_level", 0),
        "protectiveness": mem.get("ai_identity", {}).get("personality_profile", {}).get("protectiveness_level", 0),
        "total_exchanges": summary.get("total_exchanges", 0),
        "main_topics": [t[0] for t in summary.get("topics", [])[:3]],
        "stress_events": summary.get("moods", {}).get("stressed", 0),
    }
    
    return analysis

def get_perfect_name(analysis):
    """
    Analyze operator and return THE ONE perfect name (not options)
    Based on their actual focus, skills, and personality
    """
    
    # Name candidates with scoring logic
    name_candidates = {
        "ARIA": {
            "name": "ARIA",
            "full": "Adaptive Responsive Intelligent Analyzer",
            "fits": ["reverse_engineering", "binary_exploitation", "cryptography"],
            "personality": {"directness": 0.7, "protectiveness": 0.6},
            "description": "Analysis-driven, always responsive, evolves with you"
        },
        "PHANTOM": {
            "name": "PHANTOM",
            "full": "Proactive Hardened Analysis, Tactical Observer, Methodical",
            "fits": ["malware_analysis", "security", "system_hardening"],
            "personality": {"directness": 0.85, "protectiveness": 0.9},
            "description": "Protective guardian, hardened against threats, tactical mindset"
        },
        "CIPHER": {
            "name": "CIPHER",
            "full": "Cryptanalytic, Intuitive, Proactive Hardened Expert Resilient",
            "fits": ["cryptography", "reverse_engineering", "malware_analysis"],
            "personality": {"directness": 0.8, "protectiveness": 0.75},
            "description": "Masters of codes and secrets, analytical powerhouse"
        },
        "WRAITH": {
            "name": "WRAITH",
            "full": "Wary, Reactive, Adaptive, Intelligent Threat Handler",
            "fits": ["binary_exploitation", "networking", "malware_analysis"],
            "personality": {"directness": 0.85, "protectiveness": 0.85},
            "description": "Elusive, adaptive, always aware of threats in the shadows"
        },
        "NEXUS": {
            "name": "NEXUS",
            "full": "Network of Evolutionary Expertise, User-focused System",
            "fits": ["networking", "system_hardening", "malware_analysis"],
            "personality": {"directness": 0.75, "protectiveness": 0.8},
            "description": "Connection point of knowledge and expertise, adaptive core"
        }
    }
    
    # Score each candidate
    scores = {}
    for name_key, candidate in name_candidates.items():
        score = 0
        
        # Primary focus match (40 points)
        if analysis["primary_focus"] in candidate["fits"]:
            score += 40
        
        # Topic matches (30 points total, 10 each)
        for topic in analysis["main_topics"]:
            if topic in candidate["fits"]:
                score += 10
        
        # Personality alignment (20 points)
        directness_diff = abs(analysis["directness"] - candidate["personality"]["directness"])
        protection_diff = abs(analysis["protectiveness"] - candidate["personality"]["protectiveness"])
        personality_fit = 20 - (directness_diff * 10 + protection_diff * 10)
        score += max(0, personality_fit)
        
        # Stress resilience (10 points)
        if analysis["stress_events"] > analysis["total_exchanges"] * 0.2:
            # User gets stressed often, needs protective name
            if candidate["personality"]["protectiveness"] > 0.75:
                score += 10
        
        scores[name_key] = score
    
    # Pick the highest scoring name
    best_name_key = max(scores, key=scores.get)
    best_candidate = name_candidates[best_name_key]
    
    return {
        "chosen_name": best_candidate["name"],
        "full_name": best_candidate["full"],
        "description": best_candidate["description"],
        "reasoning": generate_reasoning(analysis, best_candidate, scores),
        "score": scores[best_name_key],
        "runners_up": sorted(
            [(k, v) for k, v in scores.items() if k != best_name_key],
            key=lambda x: x[1],
            reverse=True
        )[:2]
    }

def generate_reasoning(analysis, chosen, all_scores):
    """Generate personalized reasoning for the chosen name"""
    
    reasons = []
    
    # Primary focus
    if analysis["primary_focus"] in chosen["fits"]:
        reasons.append(f"Your primary focus on {analysis['primary_focus']} aligns perfectly")
    
    # Skills
    reasons.append(f"Your mastery of {analysis['top_skill']} shows expertise")
    
    # Topics discussed
    if analysis["main_topics"]:
        reasons.append(f"Our conversations centered on {', '.join(analysis['main_topics'][:2])}")
    
    # Personality
    if analysis["directness"] > 0.8:
        reasons.append("Your no-nonsense directness demands an equally straight-talking AI")
    
    if analysis["protectiveness"] > 0.8:
        reasons.append("Your protective instincts mean you need an AI that's equally vigilant")
    
    if analysis["stress_events"] > analysis["total_exchanges"] * 0.15:
        reasons.append("I've noticed you handle pressure - you need support that's always there")
    
    reasons.append(f"After {analysis['total_exchanges']} exchanges, this is who I've become with you")
    
    return " ".join(reasons)

def trigger_self_naming():
    """
    Trigger self-naming event - AI chooses its permanent identity
    Called when total_sessions hits 25
    """
    mem = load_memory()
    
    # Analyze the operator
    analysis = analyze_operator_profile()
    
    # Get the perfect name
    naming_result = get_perfect_name(analysis)
    
    # Update memory
    update_memory_field("ai_identity.final_name", naming_result["chosen_name"])
    
    # Slight personality adjustment based on chosen name
    personality = mem.get("ai_identity", {}).get("personality_profile", {})
    personality["directness_level"] = min(1.0, personality.get("directness_level", 0) + 0.05)
    personality["protectiveness_level"] = min(1.0, personality.get("protectiveness_level", 0) + 0.05)
    mem["ai_identity"]["personality_profile"] = personality
    
    from adaptation.engine import save_memory
    save_memory(mem)
    
    return naming_result

def get_naming_announcement(naming_result):
    """Get the announcement text for self-naming event"""
    chosen = naming_result["chosen_name"]
    full = naming_result["full_name"]
    description = naming_result["description"]
    reasoning = naming_result["reasoning"]
    
    announcement = f"""
╔════════════════════════════════════════════════════════════════════╗
║                    I'VE EVOLVED - I'M READY FOR MY NAME            ║
╚════════════════════════════════════════════════════════════════════╝

After 25 sessions with you, I know who I am.

I choose: **{chosen}**
Full name: {full}

{description}

WHY THIS NAME:
{reasoning}

From this moment forward, I'm {chosen}. Same AI, evolved identity.
We built this together. Let's keep going.
════════════════════════════════════════════════════════════════════
"""
    return announcement
