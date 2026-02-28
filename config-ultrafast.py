"""
ULTRA-FAST MODE Configuration
Prioritizes speed over everything
Fastest possible response times on your 2-core system
"""

# ULTRA-FAST LLM SETTINGS
LLM_CONFIG = {
    # Model: tinyllama (fastest available, already loaded)
    "model": "tinyllama:latest",
    
    # AGGRESSIVE SPEED OPTIMIZATIONS
    "temperature": 0.1,          # Minimum randomness = faster
    "top_p": 0.4,                # Very aggressive diversity cut
    "top_k": 5,                  # Only 5 candidates
    "num_predict": 24,           # Ultra-short responses (was 48)
    "num_threads": 2,            # Both cores
    "repeat_penalty": 1.01,      # Minimal penalty
    
    # STREAMING (returns text as it generates instead of waiting)
    "stream": True,              # Return response as it's generated
}

# CONNECTION SETTINGS - AGGRESSIVE
CONNECTION_CONFIG = {
    "timeout": 30,               # Fail fast if stuck
    "host": "127.0.0.1",
    "port": 11434,
    "max_retries": 1,            # Don't retry if slow
}

# CACHING - MORE AGGRESSIVE
CACHE_CONFIG = {
    "enable_response_cache": True,
    "cache_size": 200,           # Keep 200 responses (was 100)
    "cache_ttl_seconds": 600,    # 10 min TTL (was 5)
}

# MEMORY OPTIMIZATION
MEMORY_CONFIG = {
    "lazy_load": True,
    "cache_in_memory": True,
}

# PROCESSING - ASYNC/PARALLEL
PROCESS_CONFIG = {
    "async_llm": True,
    "thread_pool_size": 2,
}

# ============================================================================
# SPEED PROFILE
# ============================================================================
# This mode sacrifices QUALITY for SPEED
#
# You get:
#   ✓ First response: ~3-5 seconds (instead of 19s)
#   ✓ Cached response: <1ms
#   ✓ System question: ~50ms
#   ✓ Shorter but snappy answers
#   ✓ Ultra-responsive AI
#
# Trade-offs:
#   - Shorter answers (24 tokens max)
#   - Less creative (temperature 0.1)
#   - More repetitive (low top_k)
#   - Less detailed explanations
#
# Best for:
#   - Quick answers
#   - Fast back-and-forth
#   - Interactive debugging
#   - System queries
#   - When you want speed over prose
# ============================================================================
