#!/usr/bin/env python3
"""Debug mode for J-Lite - runs with verbose logging"""

import sys
sys.path.insert(0, '/home/mazito/Documents/aistuff/JACQUELINE_LITE')

# Enable debug logging
import logging
logging.basicConfig(
    level=logging.DEBUG,
    format='[%(levelname)s] %(message)s'
)

# Patch to log all LLM calls
import core.optimized_llm as llm_module

original_ask = llm_module.ask_llm_optimized

def ask_llm_debug(prompt, **kwargs):
    print(f"\n[DEBUG] ask_llm called")
    print(f"  prompt length: {len(prompt)}")
    print(f"  kwargs: {kwargs}")
    result = original_ask(prompt, **kwargs)
    print(f"  result: {result[:100]}")
    return result

llm_module.ask_llm_optimized = ask_llm_debug

# Now run main
from main import main
main()
