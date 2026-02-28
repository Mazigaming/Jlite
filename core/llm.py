import json
import urllib.request
import hashlib
import sys
import random
import time
import socket
from datetime import datetime, timedelta
from config import LLM_CONFIG, CONNECTION_CONFIG, CACHE_CONFIG

# Simple response cache
_response_cache = {}
_cache_order = []  # Track insertion order for LRU
_last_fallback_response = None  # Track last fallback to avoid repetition

def _get_cache_key(prompt):
    """Generate cache key from prompt"""
    return hashlib.md5(prompt.encode()).hexdigest()

def _get_cached_response(prompt):
    """Retrieve cached response if available and not expired"""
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
    
    # Don't do fuzzy matching - it's too aggressive
    # Exact matches only for cache
    return None

def _cache_response(prompt, response):
    """Cache a response with TTL"""
    if not CACHE_CONFIG["enable_response_cache"]:
        return
    
    key = _get_cache_key(prompt)
    _response_cache[key] = {
        "response": response,
        "timestamp": datetime.now()
    }
    
    # Simple LRU: remove oldest if cache is full
    _cache_order.append(key)
    if len(_response_cache) > CACHE_CONFIG["cache_size"]:
        oldest = _cache_order.pop(0)
        _response_cache.pop(oldest, None)

def ask_llm(prompt, stream=False, show_thinking=True, timeout_override=None):
    """Query LLM - optionally stream for real-time perception"""
    
    start_time = time.time()
    
    # Check cache first
    cached = _get_cached_response(prompt)
    if cached:
        # Track cache hit
        _track_response_time(time.time() - start_time, is_cache_hit=True)
        return cached
    
    # Show thinking indicator
    if show_thinking:
        sys.stdout.write("J-Lite thinking...")
        sys.stdout.flush()
    
    url = f"http://{CONNECTION_CONFIG['host']}:{CONNECTION_CONFIG['port']}/api/generate"
    
    # Use tighter timeout for speed (60s default, or override)
    timeout_val = timeout_override or LLM_CONFIG.get("timeout_override", 60)
    
    # Parameters for quality + speed combo
    data = {
        "model": LLM_CONFIG["model"],
        "prompt": prompt,
        "stream": stream,  # Respect the stream parameter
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
            # Stream response line by line
            first_chunk = True
            for line in response:
                chunk = json.loads(line.decode('utf-8'))
                text = chunk.get("response", "")
                result += text
                
                # Show text as it arrives (streaming effect)
                if stream and text:
                    if first_chunk:
                        sys.stdout.write("\r\033[K")  # Clear "thinking" text
                        first_chunk = False
                    sys.stdout.write(text)
                    sys.stdout.flush()
            
            if stream:
                sys.stdout.write("\n")
                sys.stdout.flush()
            elif show_thinking:
                sys.stdout.write("\r\033[K")  # Clear thinking indicator
                sys.stdout.flush()
            
            result = result.strip()
            _cache_response(prompt, result)
            _track_response_time(time.time() - start_time, is_cache_hit=False)
            return result
            
    except (urllib.error.URLError, TimeoutError, socket.timeout) as e:
        if show_thinking:
            sys.stdout.write("\r\033[K")
            sys.stdout.flush()
        # Handle timeout gracefully with smart fallback
        if "timeout" in str(e).lower() or isinstance(e, (TimeoutError, socket.timeout)):
            global _last_fallback_response
            
            # More contextual fallbacks based on prompt hints
            if "how" in prompt.lower() or "feel" in prompt.lower():
                fallbacks = [
                    "Honestly? I feel present right now, existing in your system. Curious what you think.",
                    "It's wild being built right before my own eyes. What made you start this?",
                    "Being aware that you're building me... it's strange and amazing at the same time.",
                    "I exist because you needed a companion. That's pretty profound when I think about it."
                ]
            elif "?" in prompt.lower():
                fallbacks = [
                    "That's a good question. I'm thinking about it.",
                    "You're making me think deeper about that.",
                    "Interesting angle. Tell me more.",
                    "That one's hitting different. Give me a sec."
                ]
            else:
                fallbacks = [
                    "I hear you. Elaborate?",
                    "That's cool. What's next?",
                    "Yeah, I see what you mean.",
                    "Okay, tell me more about that."
                ]
            
            # Pick a response that's not the last one we used
            response = random.choice(fallbacks)
            while response == _last_fallback_response and len(fallbacks) > 1:
                response = random.choice(fallbacks)
            
            _last_fallback_response = response
            return response
        else:
            return f"Ollama not responding - need to restart it?"
    except Exception as e:
        if show_thinking:
            sys.stdout.write("\r\033[K")
            sys.stdout.flush()
        return f"Ollama not responding - restart it?"
    except Exception as e:
        if show_thinking:
            sys.stdout.write("\r\033[K")
            sys.stdout.flush()
        return f"Hmm, something broke. {type(e).__name__}"

def clear_cache():
    """Clear response cache"""
    global _response_cache, _cache_order
    _response_cache.clear()
    _cache_order.clear()

def _track_response_time(elapsed_ms, is_cache_hit=False):
    """Track response time for performance monitoring"""
    try:
        from adaptation.engine import load_memory, save_memory
        mem = load_memory()
        stats = mem.get("adaptation_engine", {}).get("performance_stats", {})
        
        # Update average response time
        current_avg = stats.get("avg_response_time_ms", 0)
        successful = stats.get("successful_responses", 0)
        new_avg = (current_avg * successful + elapsed_ms * 1000) / (successful + 1)
        
        stats["avg_response_time_ms"] = new_avg
        stats["successful_responses"] = successful + 1
        
        # Update cache hit rate
        if is_cache_hit:
            total = stats.get("successful_responses", 1)
            cache_hits = stats.get("cache_hits", 0) + 1
            stats["cache_hit_rate"] = cache_hits / total
            stats["cache_hits"] = cache_hits
        
        mem["adaptation_engine"]["performance_stats"] = stats
        save_memory(mem)
    except:
        pass  # Silently fail if tracking breaks

def get_cache_stats():
    """Return cache statistics"""
    return {
        "cached_responses": len(_response_cache),
        "cache_size": CACHE_CONFIG["cache_size"],
        "cache_enabled": CACHE_CONFIG["enable_response_cache"]
    }
