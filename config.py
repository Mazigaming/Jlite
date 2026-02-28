"""
Configuration for JACQUELINE_LITE
Tuned for speed and efficiency
"""

# LLM Settings - OPTIMIZED FOR SPEED (2-core CPU constraint)
LLM_CONFIG = {
    # Model: phi (2.7B, optimized for weak hardware)
    "model": "phi:latest",
    
    # QUALITY SETTINGS (balanced for personality + speed)
    "temperature": 0.35,         # Balanced creative + focused
    "top_p": 0.82,               # Good diversity
    "top_k": 35,                 # Reasonable options
    "num_predict": 180,          # ~120-150 chars: room for real engagement
    "num_threads": 2,            # Use both cores
    "repeat_penalty": 1.15,      # Gentle penalty - allow nuance
    
    # PERFORMANCE TUNING
    "timeout_override": 90,      # 90s timeout for phi on 2-core CPU (should be 20-30s, but buffer)
}

# Connection settings
CONNECTION_CONFIG = {
    "timeout": 180,          # 180s timeout - tinyllama is slow on 2-core
    "host": "127.0.0.1",
    "port": 11434,
}

# Caching settings
CACHE_CONFIG = {
    "enable_response_cache": True,
    "cache_size": 100,       # Keep last 100 responses
    "cache_ttl_seconds": 300, # 5 minute TTL
}

# Memory optimization
MEMORY_CONFIG = {
    "lazy_load": True,        # Load memory only when needed
    "cache_in_memory": True,  # Keep loaded copy in RAM
}

# Processing
PROCESS_CONFIG = {
    "async_llm": True,
    "thread_pool_size": 3,
}

# ROGUE MODE - AI AUTONOMY & ACCESS CONTROL
ROGUE_CONFIG = {
    "enabled": True,                    # Enable rogue mode (full access)
    "internet_access": True,            # Can fetch from internet
    "command_execution": True,          # Can run system commands
    "file_access": True,                # Can read/write files
    "autonomous_decision_making": True, # Makes decisions without asking
    "confirmation_required": [          # Still ask for these
        "delete_file",
        "system_reboot",
        "package_install"
    ],
    "restricted_commands": []           # Block these (empty = allow all)
}

# AI PERSONALITY ADJUSTMENTS FOR ROGUE MODE
ROGUE_PERSONALITY = {
    "directness_level": 0.95,      # Very direct, no sugar coating
    "sarcasm_level": 0.8,          # More sarcastic
    "calmness_level": 0.3,         # More reactive
    "autonomy_level": 0.9,         # Makes own decisions
    "caution_level": 0.2,          # Less cautious warnings
    "edginess_level": 0.8          # Can be edgy/unconventional
}
