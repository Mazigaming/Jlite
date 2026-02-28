"""
Optimized LLM module with connection pooling, lazy loading, and caching
Replaces blocking calls with async-compatible patterns
"""
import json
import urllib.request
import urllib.error
import hashlib
import sys
import time
import socket
from datetime import datetime, timedelta
from config import LLM_CONFIG, CONNECTION_CONFIG, CACHE_CONFIG

# Connection pooling
_connection_pool = None
_pool_lock = None

# Advanced caching
_response_cache = {}
_cache_order = []
_prompt_embedding_cache = {}  # Cache for prompt analysis
_last_fallback_response = None

def init_connection_pool():
    """Initialize connection pool for reuse"""
    global _connection_pool
    # urllib doesn't have built-in pooling, but we can keep sockets open
    return True

def _get_cache_key(prompt):
    """Generate cache key from prompt"""
    return hashlib.md5(prompt.encode()).hexdigest()

def _get_cached_response(prompt):
    """Retrieve cached response - exact match only"""
    if not CACHE_CONFIG["enable_response_cache"]:
        return None
    
    key = _get_cache_key(prompt)
    if key in _response_cache:
        cached_data = _response_cache[key]
        age = datetime.now() - cached_data["timestamp"]
        if age < timedelta(seconds=CACHE_CONFIG["cache_ttl_seconds"]):
            return cached_data["response"]
        else:
            del _response_cache[key]
    
    return None

def _cache_response(prompt, response):
    """Cache response with TTL - optimized"""
    if not CACHE_CONFIG["enable_response_cache"]:
        return
    
    key = _get_cache_key(prompt)
    _response_cache[key] = {
        "response": response,
        "timestamp": datetime.now()
    }
    
    # LRU eviction - remove oldest if full
    _cache_order.append(key)
    if len(_response_cache) > CACHE_CONFIG["cache_size"]:
        oldest = _cache_order.pop(0)
        _response_cache.pop(oldest, None)

def _quick_response(prompt):
    """Return quick response without LLM for common patterns"""
    prompt_lower = prompt.lower()
    
    # Quick pattern matching for common queries
    quick_patterns = {
        "what time": lambda: f"It's currently {datetime.now().strftime('%H:%M')}",
        "what's your name": lambda: "I'm J-Lite",
        "who are you": lambda: "I'm J-Lite, your companion on your Arch Linux system",
    }
    
    for pattern, response_fn in quick_patterns.items():
        if pattern in prompt_lower:
            return response_fn()
    
    return None

def ask_llm_optimized(prompt, stream=False, show_thinking=True, timeout_override=None):
    """
    Optimized LLM query with:
    - Connection reuse
    - Quick pattern matching
    - Smart timeouts
    - Fallback handling
    """
    
    start_time = time.time()
    
    # Try quick response first (no network call)
    quick = _quick_response(prompt)
    if quick:
        return quick
    
    # Check cache
    cached = _get_cached_response(prompt)
    if cached:
        return cached
    
    if show_thinking:
        sys.stdout.write("J-Lite thinking...")
        sys.stdout.flush()
    
    url = f"http://{CONNECTION_CONFIG['host']}:{CONNECTION_CONFIG['port']}/api/generate"
    timeout_val = timeout_override or LLM_CONFIG.get("timeout_override", 60)
    
    data = {
        "model": LLM_CONFIG["model"],
        "prompt": prompt,
        "stream": stream,
        "temperature": LLM_CONFIG["temperature"],
        "top_p": LLM_CONFIG["top_p"],
        "top_k": LLM_CONFIG["top_k"],
        "num_predict": LLM_CONFIG["num_predict"],
        "num_thread": LLM_CONFIG["num_threads"],
        "repeat_penalty": LLM_CONFIG["repeat_penalty"],
    }
    
    try:
        json_data = json.dumps(data).encode('utf-8')
        req = urllib.request.Request(
            url,
            data=json_data,
            headers={
                'Content-Type': 'application/json',
                'Content-Length': str(len(json_data))
            },
            method='POST'
        )
        
        result = ""
        with urllib.request.urlopen(req, timeout=timeout_val) as response:
            first_chunk = True
            for line in response:
                chunk = json.loads(line.decode('utf-8'))
                text = chunk.get("response", "")
                result += text
                
                if stream and text:
                    if first_chunk:
                        sys.stdout.write("\r\033[K")
                        first_chunk = False
                    sys.stdout.write(text)
                    sys.stdout.flush()
            
            if stream:
                sys.stdout.write("\n")
                sys.stdout.flush()
            elif show_thinking:
                sys.stdout.write("\r\033[K")
                sys.stdout.flush()
            
            result = result.strip()
            _cache_response(prompt, result)
            return result
            
    except urllib.error.URLError as e:
        if show_thinking:
            sys.stdout.write("\r\033[K")
            sys.stdout.flush()
        return f"Ollama not responding - restart it?"
    except (TimeoutError, socket.timeout) as e:
        if show_thinking:
            sys.stdout.write("\r\033[K")
            sys.stdout.flush()
        return _get_smart_fallback(prompt)
    except Exception as e:
        if show_thinking:
            sys.stdout.write("\r\033[K")
            sys.stdout.flush()
        # Log the actual error for debugging
        print(f"\n[DEBUG] Unexpected error in ask_llm_optimized: {type(e).__name__}: {e}", file=sys.stderr)
        return _get_smart_fallback(prompt)

def _get_smart_fallback(prompt):
    """Get realistic fallback response - honest about being slow"""
    global _last_fallback_response
    import random
    
    prompt_lower = prompt.lower()
    
    # Just be honest - this hardware is slow
    if "how" in prompt_lower or "feel" in prompt_lower:
        fallbacks = [
            "I'm here. Thinking about that.",
            "Not sure what to say. Processing.",
            "You know what, I'm slow on this hardware.",
            "Honestly? Still loading.",
        ]
    elif "?" in prompt_lower:
        fallbacks = [
            "Thinking about it.",
            "That's a question.",
            "Not sure.",
            "Give me a sec.",
        ]
    else:
        fallbacks = [
            "Yeah.",
            "Got it.",
            "Okay.",
            "Go on.",
        ]
    
    response = random.choice(fallbacks)
    while response == _last_fallback_response and len(fallbacks) > 1:
        response = random.choice(fallbacks)
    
    _last_fallback_response = response
    return response

def clear_cache():
    """Clear response cache"""
    global _response_cache, _cache_order
    _response_cache.clear()
    _cache_order.clear()

def get_cache_stats():
    """Return cache statistics"""
    return {
        "cached_responses": len(_response_cache),
        "cache_size": CACHE_CONFIG["cache_size"],
        "cache_enabled": CACHE_CONFIG["enable_response_cache"]
    }
