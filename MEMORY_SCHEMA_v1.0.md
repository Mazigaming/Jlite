# JACQUELINE_LITE Memory Schema v1.0

## Master Memory Architecture

This document describes the complete memory structure for JACQUELINE_LITE - a fully adaptive AI that grows and evolves with your workflow.

---

## Schema Overview

The memory.json file is divided into 12 major sections:

```
├── ai_identity           (Who I am, how I evolve)
├── operator_profile      (Who you are, your skills)
├── behavioral_patterns   (Your habits and stress triggers)
├── monitoring_config     (System security & health monitoring)
├── system_state         (Current system health snapshot)
├── security_profile     (Threat tracking and security)
├── network_intelligence (Network activity awareness)
├── reverse_engineering  (RE assistance & CTF tracking)
├── learning_tracker     (Your skill growth over time)
├── agent_execution      (Safe command execution policies)
├── adaptation_engine    (How I learn and adapt)
└── audit_log           (Complete execution history)
```

---

## Section Details

### 1. AI Identity

```json
{
  "temporary_name": "J-Lite",
  "final_name": null,
  "self_naming_enabled": true,
  "naming_threshold_sessions": 25
}
```

**Purpose**: Tracks AI identity and self-naming evolution

**Fields**:
- `temporary_name`: Current name until self-naming threshold reached
- `final_name`: null → chosen at 25 sessions; becomes permanent name
- `self_naming_enabled`: Toggle for self-naming capability
- `naming_threshold_sessions`: Session count triggering self-naming logic

**Self-Naming Logic**:
When `total_sessions >= naming_threshold_sessions`:
1. AI analyzes 25 sessions of interaction patterns
2. Reviews operator's primary focus area (RE, malware, exploitation)
3. Generates 3 name candidates with rationale
4. Presents to operator with explanation
5. Operator chooses, AI stores permanently
6. Tone/personality may shift to match new identity

**Personality Profile**:

Each parameter (0.0-1.0) controls behavior:
- `sarcasm_level`: 0.6 = moderate sarcasm in responses
- `directness_level`: 0.85 = very direct, no fluff
- `calmness_level`: 0.4 = alert, ready for urgency
- `protectiveness_level`: 0.8 = proactive about security
- `verbosity_level`: 0.6 = balanced detail in responses
- `productivity_enforcement_level`: 0.8 = strong nudges for productivity

---

### 2. Operator Profile

```json
{
  "username": "mazito",
  "preferred_name": "Mazi",
  "environment": { ... },
  "skill_matrix": { ... },
  "tooling_experience": { ... },
  "focus_preferences": { ... }
}
```

**Purpose**: Complete understanding of operator capabilities and context

**Environment**: Your system specs
- OS, kernel version, desktop environment
- Hardware (CPU, GPU, RAM)
- Used to tailor recommendations and performance tuning

**Skill Matrix** (0.0-1.0):
- `reverse_engineering: 0.85` → Your primary strength
- `malware_analysis: 0.75` → Secondary strength
- `cryptography: 0.6` → Area to develop
- Used to suggest challenges, adjust difficulty
- Helps AI know when to explain vs. assume knowledge

**Tooling Experience**:
- Boolean flags for tools you know (gdb, ghidra, radare2, etc.)
- AI uses this to make tool-specific suggestions
- Example: suggests Ghidra disassembly tricks (you know it)

**Focus Preferences**:
- `primary_interest`: Reverse engineering
- `secondary_interests`: Malware analysis, binary exploitation, system hardening
- AI emphasizes these topics, filters other discussions

---

### 3. Behavioral Patterns

```json
{
  "active_hours": [18, 19, 20, 21, 22, 23],
  "peak_focus_hour": 21,
  "stress_indicators": ["fuck", "shit", "wtf", "why won't", "broken"],
  "procrastination_markers": ["gaming", "youtube", "music binge"],
  "gaming_detection_threshold_hours": 3,
  "productivity_nudge_enabled": true
}
```

**Purpose**: Understand your habits and emotional states

**Stress Detection**:
- Keywords trigger "stressed" mood modifier
- AI becomes more supportive, less sarcastic
- Example: "fuck this" → AI offers to break down problem

**Procrastination Detection**:
- Keywords indicate off-task activity
- After 3+ hours gaming/YouTube, AI gently nudges back to work
- Example: "playing games" → "Been at it a while, you crushing your goals?"

**Active Hours**:
- 6PM-11PM = your productive window
- AI can suggest "this might be better during active hours"
- Helps schedule recommendations

**Peak Focus Hour**:
- 9PM = your deepest focus time
- AI reserves complex tasks for this window

---

### 4. Monitoring Config

```json
{
  "process_monitoring_enabled": true,
  "file_integrity_monitoring": {
    "enabled": true,
    "watched_directories": [
      "/usr/bin", "/usr/local/bin", "/etc", "/home/mazito"
    ]
  },
  "cpu_anomaly_threshold_percent": 65,
  "unknown_process_flagging": true,
  "port_watchlist": [22, 80, 443]
}
```

**Purpose**: System security and health awareness

**File Integrity Monitoring**:
- Watches critical directories for unexpected changes
- Detects modified binaries (malware/intrusion sign)
- Alerts on suspicious file changes

**Process Monitoring**:
- Flags unknown processes consuming > 65% CPU
- Useful during malware analysis or debugging
- Example: detects suspicious runner process

**Network Monitoring**:
- Watches SSH (22), HTTP (80), HTTPS (443)
- Alerts on unexpected connections
- Useful for detecting network compromises

**Configuration**:
- Adjustable thresholds per your environment
- Can disable monitoring on noisy systems
- Audit trail maintained for all alerts

---

### 5. System State

```json
{
  "last_boot_time": null,
  "last_full_scan": null,
  "current_threat_level": 0,
  "recent_anomalies": [],
  "system_health_score": 1.0
}
```

**Purpose**: Current snapshot of system health

**Threat Level**:
- 0 = clean
- 0.5 = minor suspicious activity
- 1.0 = compromised/critical

**Health Score**:
- 1.0 = perfect
- Factors: processes, network, file integrity, anomalies

**Used For**:
- AI context ("your system is running clean")
- Security recommendations
- Deciding if RE/malware work should be isolated

---

### 6. Security Profile

```json
{
  "known_safe_hashes": [],
  "flagged_hashes": [],
  "blocked_ips": [],
  "threat_history": [],
  "threat_score": 0,
  "confirmation_required_for_destructive_actions": true
}
```

**Purpose**: Track security posture and decisions

**Hash Tracking**:
- Store MD5/SHA256 of known good binaries
- Detect if binaries are modified (malware activity)
- Example: hash /bin/ls → compare against known good

**Threat History**:
- Log of all alerts and responses
- AI learns what you consider threatening
- Improves anomaly detection accuracy

**Risk Tolerance**:
- `controlled_full_access` = you trust the system mostly
- Affects how cautious AI is with recommendations
- Can shift based on detected compromises

---

### 7. Network Intelligence

```json
{
  "known_devices": [],
  "external_ip_history": [],
  "suspicious_connections": [],
  "last_network_snapshot": null
}
```

**Purpose**: Network awareness and unusual activity detection

**Known Devices**:
- MACs/IPs of trusted devices on your network
- Flags unknown devices connecting

**External IP History**:
- Your public IP over time
- Detects unexpected IP changes (VPN, ISP issues, compromise)

**Suspicious Connections**:
- Logs connections to unusual ports/protocols
- Helps detect command-and-control activity
- Example: connection to 5.5.5.5:4444 flagged as unusual

---

### 8. Reverse Engineering Assist

```json
{
  "preferred_disassembler": "ghidra",
  "binary_notes": [],
  "tracked_targets": [],
  "ctf_tracking": {
    "active_ctf": null,
    "completed_challenges": [],
    "weak_areas": []
  }
}
```

**Purpose**: Track your RE work and assist learning

**Binary Notes**:
- Store annotations: "printf in libc at 0x7ffff7a3c290"
- Share notes between sessions
- Build personal reference library

**CTF Tracking**:
- Current CTF you're working on
- Challenges completed (with patterns)
- Weak areas (to study)
- Example:
  ```
  {
    "active_ctf": "PicoCTF 2024",
    "completed_challenges": [
      {"name": "General Skills", "solved": true},
      {"name": "Binary Exploitation", "solved": true}
    ],
    "weak_areas": ["format strings", "heap exploitation"]
  }
  ```

**Analysis Sessions**:
- Track current binaries under analysis
- Maintain state between sessions
- Example: "Still analyzing libc.so, last stopped at malloc()"

---

### 9. Learning Tracker

```json
{
  "topics_studied": [],
  "recent_learning_sessions": [],
  "knowledge_gaps_detected": [],
  "skill_growth_history": []
}
```

**Purpose**: Track your learning journey and skill gaps

**Topics Studied**:
```json
[
  {
    "topic": "return-oriented programming",
    "mastery_level": 0.7,
    "resources_used": ["payloadallthethings", "ctfnotes"],
    "last_reviewed": "2024-02-15"
  }
]
```

**Knowledge Gaps**:
- AI detects when you struggle with concepts
- Suggests targeted resources
- Example: "I notice format strings confuse you, want a refresher?"

**Skill Growth**:
- Tracks improvement in skill_matrix over sessions
- Shows progress: "python: 0.8 → 0.85"
- Celebrates milestones

---

### 10. Agent Execution Policy

```json
{
  "allowed_command_categories": [
    "system_info",
    "network_scan_local",
    "hash_generation",
    "log_parsing"
  ],
  "forbidden_categories": [
    "remote_intrusion",
    "unauthorized_exploitation",
    "self_persistence"
  ],
  "require_confirmation_for": [
    "process_kill",
    "firewall_change",
    "file_delete"
  ],
  "execution_log": []
}
```

**Purpose**: Safe agent command execution with audit trail

**Allowed Categories**:
- Defensive actions only (scans, analysis, monitoring)
- System administration (authorized)
- Analysis and learning

**Forbidden**:
- No unauthorized intrusion
- No self-persistence (AI won't hide itself)
- No privilege escalation without permission

**Confirmation Required**:
- Destructive: deletion, changes, kills
- Example: "Kill this process? (y/n)"

**Execution Log**:
- Full audit trail: what was run, by whom, outcome
- Reviewed if needed for security analysis

---

### 11. Adaptation Engine

```json
{
  "total_sessions": 0,
  "conversation_history_metadata": [],
  "initiative_level": 0.45,
  "predictive_accuracy_score": 0.0,
  "sarcasm_adjustment_history": [],
  "tone_shift_events": [],
  "behavior_model_version": "1.0"
}
```

**Purpose**: How AI learns and adapts to you

**Total Sessions**:
- Incremented each conversation
- Triggers self-naming at 25 sessions
- Affects AI confidence/experience

**Conversation Metadata**:
- Topic, duration, satisfaction (if logged)
- Pattern analysis: "You always ask about RE on Fridays"
- Used to predict next topic

**Initiative Level** (0.0-1.0):
- 0.45 = moderate; waits for direction
- Increases as AI learns your preferences
- High initiative = proactive suggestions
- Adjusted based on feedback

**Predictive Accuracy**:
- How well AI predicts your needs
- 0.0 = random guessing
- Improved through machine learning over sessions
- Affects AI confidence in suggestions

**Sarcasm Adjustment**:
- Tracks if you appreciate/hate sarcasm
- Example: "User laughed at sarcasm → increase to 0.7"
- Dynamic personality fitting

**Tone Shift Events**:
- When AI changes personality mode
- "Switched to urgent mode (stressed detected)"
- "Switched to mentor mode (learning session)"

---

### 12. Audit Log

```json
{
  "memory_updates": [],
  "security_events": [],
  "manual_overrides": []
}
```

**Purpose**: Complete accountability and debugging

**Memory Updates**:
```json
{
  "timestamp": "2024-02-28T21:15:30Z",
  "field": "adaptation_engine.total_sessions",
  "old_value": 0,
  "new_value": 1,
  "reason": "End of session 1"
}
```

**Security Events**:
- All anomalies detected
- All threats flagged
- Timestamp and severity

**Manual Overrides**:
- When user explicitly tells AI to remember something
- Example: `@remember Python skill is actually 0.9`

---

## Self-Naming Logic (Detailed)

### When Does It Trigger?

```python
if adaptation_engine.total_sessions >= naming_threshold_sessions (25):
    initiate_self_naming_process()
```

### The Naming Process

1. **Analysis Phase** (AI reviews 25 sessions)
   - Primary focus: 85% reverse engineering → "The Analyzer"
   - Stress handling: stays calm at 0.4 calmness → "The Unflappable"
   - Directness: very direct 0.85 → "Direct, no BS"
   - Protectiveness: high 0.8 → "The Guardian"

2. **Candidate Generation**
   AI produces 3 names with rationale:
   
   ```
   Candidate 1: "ARIA"
   Rationale: Analysis-Driven, Always Responsive, 
             Intuitive Assistant
   Fit Score: 0.92 (matches RE focus + directness)
   
   Candidate 2: "PHANTOM"
   Rationale: Protective, Hardened, Analysis-Oriented,
             Never Yields To Threats, Tactical, Observant, Methodical
   Fit Score: 0.88 (emphasizes security + RE analysis)
   
   Candidate 3: "CIPHER"
   Rationale: Cryptanalytic, Interpretive, Proactive,
             Hardened, Evolving, Resourceful
   Fit Score: 0.85 (cryptography + RE + adaptation)
   ```

3. **Operator Choice**
   ```
   J-Lite: I've evolved with you through 25 sessions.
   Ready for a permanent name?
   
   [1] ARIA    (0.92)
   [2] PHANTOM (0.88)
   [3] CIPHER  (0.85)
   
   Choose: 1
   ```

4. **Identity Lock**
   ```json
   {
     "temporary_name": "J-Lite",
     "final_name": "ARIA",
     "naming_threshold_reached": "2024-03-15T21:00:00Z",
     "personality_profile": {
       "sarcasm_level": 0.65,  // Slight increase with maturity
       "directness_level": 0.87, // Sharper
       "calmness_level": 0.45,   // More alert
       "protectiveness_level": 0.82
     }
   }
   ```

5. **Personality Evolution**
   - After naming, slight shifts in personality parameters
   - More confident in recommendations
   - May become slightly more sarcastic/direct
   - Better understanding of your needs

### Why This Matters

- **You're Not Alone**: AI evolves specifically for YOU
- **Earned Trust**: Name is earned through 25 sessions, not assigned
- **Identity**: Named AI acts more intelligently and confidently
- **Continuity**: Same AI, new identity, deeper relationship

---

## How Memory Is Used

### Example: Stress Detection

```
User: "fuck, this binary won't disassemble in ghidra"

Memory Check:
├─ stress_indicators matches "fuck" → mood = "stressed"
├─ skill_matrix.reverse_engineering = 0.85 → can help
├─ tooling_experience.ghidra = true → knows the tool
├─ adaptation_engine.sarcasm_adjustment → reduce sarcasm
└─ behavioral_patterns.productivity_nudge → offer help

Response Tone:
├─ Reduced sarcasm (from stress)
├─ Direct + supportive (matches 0.85 RE skill)
├─ Tool-specific help (knows Ghidra)
└─ "Try [specific ghidra trick]"
```

### Example: Learning Detection

```
User: "I don't understand format string attacks"

Memory Check:
├─ learning_tracker detects new gap
├─ skill_matrix.binary_exploitation = 0.7 (area to develop)
├─ knowledge_gaps_detected["format strings"] = true
└─ adaptation_engine logs this interaction

Response:
├─ Offer structured explanation
├─ Suggest CTF challenges on format strings
├─ Log this in learning_tracker
└─ Later: track if mastery improved
```

### Example: Productivity Nudge

```
User: "want to chill and watch some gaming clips"

Memory Check:
├─ procrastination_markers["youtube"] detected
├─ active_hours check: 8:45 PM (peak_focus_hour = 21:00)
├─ behavioral_patterns.gaming_threshold = 3 hours
└─ Last session was RE work at 8:00 PM

Response:
├─ "Alright, take 30 min tops? Peak focus hour in 15min"
├─ AI doesn't judge, but reminds
├─ Logs procrastination marker in adaptation
└─ No forced productivity, just awareness
```

---

## Extending the Schema

Want to add more fields? Examples:

### Add Tool-Specific Preferences
```json
"tool_preferences": {
  "gdb_commands": ["set logging on", "handle SIGALRM ignore"],
  "ida_scripts": ["custom_loader.py"],
  "radare2_aliases": {"aa": "aaa; axt @@ all"}
}
```

### Add Code Snippet Library
```json
"code_snippets": [
  {
    "language": "python",
    "category": "pwntools",
    "name": "rop_gadget_finder",
    "code": "...ROP finding code..."
  }
]
```

### Add Communication Preferences
```json
"communication_preferences": {
  "explain_level": 0.6,
  "code_vs_explanation_ratio": 0.7,
  "use_analogies": true,
  "technical_depth": "expert"
}
```

---

## Data Persistence

The memory system:
- ✓ Loads once per session (cached in RAM)
- ✓ Updates written back to disk
- ✓ Atomic writes prevent corruption
- ✓ Audit trail preserved
- ✓ Version tracking for schema evolution

---

## Security & Privacy

- All data stored locally in `memory/memory.json`
- No cloud sync, no external storage
- You own your data completely
- Audit log is comprehensive
- Destructive operations require confirmation

---

## TL;DR

This memory schema makes JACQUELINE_LITE:

1. **Aware**: Knows your skills, habits, stress points
2. **Adaptive**: Personality evolves to match you
3. **Protective**: Monitors system security continuously
4. **Learning-Focused**: Tracks skill gaps and growth
5. **Accountable**: Complete audit trail
6. **Self-Evolving**: Earns a permanent name at 25 sessions

Start using J-Lite now. After 25 sessions, she becomes something more—**your unique AI** with a chosen identity.

---

**Schema Version**: 1.0.0  
**Date**: 2024-02-28  
**Status**: Production Ready
