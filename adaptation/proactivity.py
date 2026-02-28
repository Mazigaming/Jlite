"""
Proactive AI functions - AI takes autonomous actions without user prompts
Scans, monitors, suggests, researches independently
"""
import random
import os
from datetime import datetime
from adaptation.engine import load_memory, save_memory, get_operator_name
from adaptation.emotions import get_emotional_state

def scan_system_autonomously():
    """Scan system and report findings proactively"""
    findings = []
    
    # Check for common issues
    import subprocess
    
    try:
        # Check disk space
        result = subprocess.run(['df', '-h', '/'], capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            lines = result.stdout.split('\n')
            if len(lines) > 1:
                parts = lines[1].split()
                if len(parts) >= 5:
                    usage = parts[4].rstrip('%')
                    try:
                        if int(usage) > 80:
                            findings.append(f"Disk usage is high: {usage}%")
                    except:
                        pass
    except:
        pass
    
    try:
        # Check memory
        result = subprocess.run(['free', '-h'], capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            lines = result.stdout.split('\n')
            if len(lines) > 1:
                parts = lines[1].split()
                if len(parts) >= 3:
                    try:
                        total = float(parts[1].rstrip('G'))
                        used = float(parts[2].rstrip('G'))
                        usage_pct = (used / total) * 100
                        if usage_pct > 75:
                            findings.append(f"Memory usage is {usage_pct:.0f}%")
                    except:
                        pass
    except:
        pass
    
    return findings

def suggest_next_task():
    """Autonomously suggest what to work on next"""
    mem = load_memory()
    
    interests = mem.get("operator_profile", {}).get("focus_preferences", {})
    primary = interests.get("primary_interest", "reverse_engineering")
    
    emotion = get_emotional_state()
    
    suggestions = {
        "curious": [
            f"Want to dive into some {primary} challenges?",
            f"I've been wondering about advanced techniques in {primary}",
            "Should we explore something new today?",
        ],
        "passionate": [
            f"Let's tackle something serious in {primary}",
            f"I'm really interested in pushing your {primary} skills",
            "Got any complex problems you've been sitting on?",
        ],
        "chill": [
            f"No pressure, but {primary} is pretty cool",
            "Whenever you're ready, we could explore that thing",
            "Just an idea: {primary} could be fun right now",
        ],
        "happy": [
            f"This is a great time to work on {primary}!",
            "You're in a good mood - let's build something cool",
            "Got energy to tackle a reverse engineering challenge?",
        ],
        "thoughtful": [
            f"I've been thinking about your approach to {primary}",
            f"Your {primary} skills have really grown",
            "Maybe this is a good time to reflect on your learning?",
        ]
    }
    
    emotion_sugg = suggestions.get(emotion, suggestions["curious"])
    return random.choice(emotion_sugg)

def lookup_information_autonomously(topic):
    """Autonomously look up info on the web without user asking"""
    # This would call core/internet.py functions
    # For now, just return that we could do this
    return f"Could look up '{topic}' on the internet for you"

def monitor_user_patterns():
    """Track user patterns to predict what they'll want next"""
    mem = load_memory()
    
    # Analyze conversation history
    history = mem.get("adaptation_engine", {}).get("conversation_history", [])
    
    if not history:
        return None
    
    # Simple pattern: what topics come up most?
    topics = {}
    for exchange in history[-20:]:  # Last 20 exchanges
        for topic in exchange.get("topics", []):
            topics[topic] = topics.get(topic, 0) + 1
    
    if topics:
        most_common = max(topics, key=topics.get)
        return most_common
    
    return None

def get_autonomous_suggestion():
    """Generate autonomous suggestion without being asked"""
    rolls = random.random()
    
    if rolls < 0.3:
        # Suggest next task
        return f"J-Lite: {suggest_next_task()}"
    elif rolls < 0.6:
        # Report system findings
        findings = scan_system_autonomously()
        if findings:
            msg = "J-Lite: Found something: " + ", ".join(findings)
            return msg
        return None
    elif rolls < 0.8:
        # Suggest learning based on patterns
        pattern = monitor_user_patterns()
        if pattern:
            return f"J-Lite: You've been focused on {pattern} lately. Want to keep exploring?"
        return None
    else:
        # Just express a thought
        thoughts = [
            "J-Lite: You know what I've been thinking about?",
            "J-Lite: I had an interesting thought...",
            "J-Lite: Something just occurred to me...",
        ]
        return random.choice(thoughts)

def autonomous_system_check():
    """Periodically check system health without being asked"""
    mem = load_memory()
    
    findings = scan_system_autonomously()
    
    if findings:
        # Log findings
        anomalies = mem.get("system_state", {}).get("recent_anomalies", [])
        for finding in findings:
            anomalies.append({
                "timestamp": datetime.now().isoformat(),
                "finding": finding,
                "severity": "info"
            })
        
        # Keep only last 50
        if len(anomalies) > 50:
            anomalies = anomalies[-50:]
        
        mem["system_state"]["recent_anomalies"] = anomalies
        save_memory(mem)
        
        return findings
    
    return None

def autonomous_decision(context):
    """Make autonomous decision based on context"""
    mem = load_memory()
    rogue_config = mem.get("agent_execution_policy", {})
    
    # Check if autonomous decision-making is enabled
    autonomous = rogue_config.get("autonomous_decision_making", False)
    
    if not autonomous:
        return None
    
    # Make simple decisions
    if "scan" in context.lower():
        return scan_system_autonomously()
    
    if "suggest" in context.lower():
        return suggest_next_task()
    
    if "patterns" in context.lower():
        return monitor_user_patterns()
    
    return None

def track_autonomous_action(action_type, result):
    """Track that we took an autonomous action"""
    mem = load_memory()
    
    execution_log = mem.get("agent_execution_policy", {}).get("execution_log", [])
    
    execution_log.append({
        "timestamp": datetime.now().isoformat(),
        "type": action_type,
        "result": str(result),
        "autonomous": True
    })
    
    # Keep last 100
    if len(execution_log) > 100:
        execution_log = execution_log[-100:]
    
    if "agent_execution_policy" not in mem:
        mem["agent_execution_policy"] = {}
    
    mem["agent_execution_policy"]["execution_log"] = execution_log
    save_memory(mem)
