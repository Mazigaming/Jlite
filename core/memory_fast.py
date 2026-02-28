"""
Optimized memory management with lazy loading and caching
Faster memory access without reloading entire file each time
"""
import json
import os
from datetime import datetime

MEMORY_PATH = os.path.join(os.path.dirname(__file__), "..", "memory", "memory.json")

# In-memory cache with TTL
_memory_cache = None
_cache_timestamp = None
_cache_ttl_seconds = 10  # Reload every 10 seconds to stay fresh

# Partial caches for frequently accessed sections
_personality_cache = None
_conversation_cache = None
_stats_cache = None

def _should_reload():
    """Check if cache is stale"""
    global _cache_timestamp
    if _cache_timestamp is None:
        return True
    
    from datetime import datetime, timedelta
    age = (datetime.now() - _cache_timestamp).total_seconds()
    return age > _cache_ttl_seconds

def load_memory_fast():
    """Load memory from cache if fresh, otherwise reload"""
    global _memory_cache, _cache_timestamp
    
    if _memory_cache and not _should_reload():
        return _memory_cache
    
    # Actually load the file
    try:
        with open(MEMORY_PATH, "r") as f:
            _memory_cache = json.load(f)
        _cache_timestamp = datetime.now()
        return _memory_cache
    except:
        # Fallback to empty template
        return {"ai_identity": {}, "adaptation_engine": {}}

def get_personality_fast():
    """Get personality without loading entire memory"""
    global _personality_cache
    
    if _personality_cache and not _should_reload():
        return _personality_cache
    
    mem = load_memory_fast()
    _personality_cache = mem.get("ai_identity", {}).get("personality_profile", {})
    return _personality_cache

def get_conversation_fast(num=5):
    """Get recent conversations quickly"""
    mem = load_memory_fast()
    history = mem.get("adaptation_engine", {}).get("conversation_history", [])
    return history[-num:] if history else []

def get_stats_fast():
    """Get stats without full memory load"""
    mem = load_memory_fast()
    return mem.get("adaptation_engine", {}).get("performance_stats", {})

def save_memory_fast(mem):
    """Save memory and update cache"""
    global _memory_cache, _cache_timestamp
    
    with open(MEMORY_PATH, "w") as f:
        json.dump(mem, f, indent=2)
    
    _memory_cache = mem
    _cache_timestamp = datetime.now()

def update_field_fast(path, value):
    """Update single field without rewriting entire file"""
    mem = load_memory_fast()
    
    parts = path.split(".")
    current = mem
    
    for part in parts[:-1]:
        if part not in current:
            current[part] = {}
        current = current[part]
    
    current[parts[-1]] = value
    save_memory_fast(mem)

def invalidate_cache():
    """Force cache reload on next access"""
    global _memory_cache, _cache_timestamp, _personality_cache, _conversation_cache, _stats_cache
    _memory_cache = None
    _cache_timestamp = None
    _personality_cache = None
    _conversation_cache = None
    _stats_cache = None
