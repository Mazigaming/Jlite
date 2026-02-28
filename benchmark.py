#!/usr/bin/env python3
"""
Performance benchmark for JACQUELINE_LITE
Measures response times with/without caching
"""
import time
import sys
from core.llm import ask_llm, clear_cache, get_cache_stats

test_prompts = [
    "hello",
    "what is your name?",
    "help me debug this",
    "hello",  # Repeat to test cache
    "what is your name?",  # Repeat to test cache
]

def benchmark():
    print("JACQUELINE_LITE Performance Benchmark")
    print("=" * 50)
    
    # Test 1: First run (no cache)
    print("\nTest 1: First run (cache misses)")
    print("-" * 50)
    
    times = []
    for i, prompt in enumerate(test_prompts, 1):
        start = time.time()
        response = ask_llm(prompt)
        elapsed = time.time() - start
        times.append(elapsed)
        
        print(f"{i}. '{prompt}' -> {elapsed:.2f}s ({len(response)} chars)")
    
    first_run_avg = sum(times) / len(times)
    
    # Test 2: Cached run
    print(f"\nAverage first run: {first_run_avg:.2f}s")
    
    cache_stats = get_cache_stats()
    print(f"Cache stats: {cache_stats['cached_responses']} cached")
    
    print("\nTest 2: Second run (with cache)")
    print("-" * 50)
    
    times_cached = []
    for i, prompt in enumerate(test_prompts, 1):
        start = time.time()
        response = ask_llm(prompt)
        elapsed = time.time() - start
        times_cached.append(elapsed)
        
        is_cached = " (CACHED)" if elapsed < 0.01 else " (fresh)"
        print(f"{i}. '{prompt}' -> {elapsed:.2f}s {is_cached}")
    
    cache_hit_avg = sum(times_cached) / len(times_cached)
    
    print("\n" + "=" * 50)
    print(f"Summary:")
    print(f"  First run avg:    {first_run_avg:.2f}s")
    print(f"  Cached run avg:   {cache_hit_avg:.2f}s")
    if first_run_avg > 0:
        speedup = first_run_avg / max(cache_hit_avg, 0.001)
        print(f"  Cache speedup:    {speedup:.1f}x faster")

if __name__ == "__main__":
    try:
        benchmark()
    except KeyboardInterrupt:
        print("\nBenchmark interrupted.")
        sys.exit(0)
