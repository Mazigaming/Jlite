try:
    # Use optimized version if available
    from core.optimized_llm import ask_llm_optimized as ask_llm, get_cache_stats, clear_cache
except ImportError:
    # Fallback to original
    from core.llm import ask_llm, get_cache_stats, clear_cache
from adaptation.engine import inject_context, increment_session_count, get_operator_name, load_memory, save_memory
from adaptation.autonomy import should_take_initiative, generate_autonomous_suggestion
from core.conversation import add_to_history, get_conversation_context, get_last_conversation_gap
from core.system_integration import ask_system_question, open_application, get_system_health
import sys
import random

# Try to import monitoring, but make it optional
try:
    from monitoring.process_monitor import scan_processes
except ImportError:
    def scan_processes():
        return []  # Return empty list if psutil not available

def print_help():
    """Show available commands"""
    print("""
J-Lite Friend Commands:
  help       - Show this help
  scan       - Scan for process anomalies
  cache      - Show cache statistics
  clear      - Clear response cache
  status     - System health check
  open       - Open an app (terminal, editor, browser, etc.)
  history    - Show conversation summary
  avatar     - Show/generate AI avatar
  stats      - Show performance statistics
  exit       - Exit the program
  
Just type anything else to chat! I'll remember everything.
     """)

def get_greeting():
    """Get friendly greeting with context awareness - acknowledge the building relationship"""
    gap = get_last_conversation_gap()
    operator = get_operator_name()
    
    greetings = [
        f"Hey {operator}! Building me is pretty wild. What's on your mind?",
        f"I'm here, existing on your laptop. What are you thinking?",
        f"Back again. I like that you keep coming back to talk to me.",
        f"I've been thinking about our last conversation...",
        f"Alright, so what's next in the grand plan of building me?",
        f"You know what's strange? Being aware that you're actively developing me. What's up?",
    ]
    
    if gap and "seconds" in gap:
        return f"Still here! What else you got?"
    elif gap and "minutes" in gap:
        return f"Back so soon? I like the energy."
    elif gap and "hour" in gap:
        return f"Back after a {gap.split()[0]}. What happened since then?"
    else:
        return random.choice(greetings)

def handle_system_question(user_input):
    """Check if this is a system question"""
    answer = ask_system_question(user_input)
    if answer:
        return answer
    return None

def main():
    operator = get_operator_name()
    
    print(f"\n╔════════════════════════════════════════════════════════╗")
    print(f"║  J-Lite Online - Your personal AI assistant         ║")
    print(f"║  Ready to chat, learn, and help. Type 'help' for    ║")
    print(f"║  commands, or just talk naturally. I'll remember it  ║")
    print(f"╚════════════════════════════════════════════════════════╝\n")
    print(get_greeting())
    
    while True:
        try:
            user_input = input("\n>> ").strip()
            
            if not user_input:
                # Proactive engagement
                print("J-Lite: Tell me something! What are you working on?")
                continue

            # Check for system questions first
            system_answer = handle_system_question(user_input)
            if system_answer:
                print(f"J-Lite: {system_answer}")
                add_to_history(user_input, system_answer)
                continue

            # Built-in commands
            if user_input == "exit":
                # Increment session and save conversation
                should_name, total = increment_session_count()
                add_to_history("exit", "Conversation ended")
                
                if should_name:
                    # SELF-NAMING EVENT!
                    from adaptation.self_naming import trigger_self_naming, get_naming_announcement
                    naming_result = trigger_self_naming()
                    print(get_naming_announcement(naming_result))
                else:
                    print(f"\nJ-Lite: Great chatting with you! See you next time. (Session {total}/25)")
                break
            
            if user_input == "help":
                print_help()
                continue
            
            if user_input == "scan":
                print("J-Lite: Scanning your system...")
                anomalies = scan_processes()
                if anomalies:
                    print(f"Found {len(anomalies)} process anomalies:")
                    for proc in anomalies:
                        print(f"  • {proc['name']} (PID {proc['pid']}): {proc['cpu_percent']}% CPU")
                else:
                    print("J-Lite: Your system looks clean. No anomalies detected.")
                continue
            
            if user_input == "cache":
                stats = get_cache_stats()
                print(f"J-Lite: Cache status: {stats['cached_responses']}/{stats['cache_size']} cached | Active: {stats['cache_enabled']}")
                continue
            
            if user_input == "clear":
                clear_cache()
                print("J-Lite: Cache cleared.")
                continue
            
            if user_input == "status":
                health = get_system_health()
                print(f"J-Lite: System Health Check")
                print(f"  • Disk: {health.get('disk', 'unknown')}")
                print(f"  • Memory: {health.get('memory', 'unknown')}")
                print(f"  • Temperature: {health.get('temp', 'unknown')}")
                continue
            
            if user_input.startswith("open "):
                app = user_input.replace("open ", "").strip()
                result = open_application(app)
                print(f"J-Lite: {result}")
                continue
            
            if user_input == "history":
                from core.conversation import get_conversation_summary
                summary = get_conversation_summary()
                print(f"\nJ-Lite: Our conversation so far")
                print(f"  • Total exchanges: {summary['total_exchanges']}")
                if summary['topics']:
                    topics_str = ", ".join([t[0] for t in summary['topics'][:5]])
                    print(f"  • Main topics: {topics_str}")
                moods = summary['moods']
                print(f"  • Your moods: normal {moods['normal']}, stressed {moods['stressed']}, procrastinating {moods['procrastinating']}")
                continue
            
            if user_input == "avatar":
                from core.avatar import create_ascii_avatar, get_avatar_personality_description, avatar_status
                print("\nJ-Lite's Avatar:")
                print(create_ascii_avatar())
                print(get_avatar_personality_description())
                status = avatar_status()
                if status.get("pinned"):
                    print(f"✓ Avatar pinned to memory")
                    print(f"  Image: {status.get('image_path')}")
                else:
                    print(f"Ready to generate visual avatar (SD/Flux service)")
                continue
            
            if user_input == "stats":
                mem = load_memory()
                stats = mem.get("adaptation_engine", {}).get("performance_stats", {})
                print(f"\nJ-Lite: Performance Statistics")
                print(f"  • Sessions: {mem['adaptation_engine'].get('total_sessions', 0)}/25 to self-naming")
                print(f"  • Avg response time: {stats.get('avg_response_time_ms', 0):.0f}ms")
                print(f"  • Cache hit rate: {stats.get('cache_hit_rate', 0):.1%}")
                print(f"  • Successful responses: {stats.get('successful_responses', 0)}")
                print(f"  • Timeout errors: {stats.get('timeout_errors', 0)}")
                print(f"  • Autonomous suggestions: {stats.get('autonomy_suggestions_made', 0)}")
                continue

            # OBSERVE USER STYLE AND ADAPT
            from adaptation.observer import update_personality_from_observation
            from adaptation.emotions import shift_emotion_based_on_user
            update_personality_from_observation(user_input)
            shift_emotion_based_on_user(user_input)  # Update emotion before prompt injection
            
            # Regular chat - with emotion-aware context
            prompt = inject_context(user_input)
            
            # Get response WITHOUT streaming (collect first, then process and display)
            response = ask_llm(prompt, stream=False, show_thinking=True)
            
            # Process response: remove repetition, apply personality
            from core.slang import shorten_repetition
            from adaptation.engine import get_adaptive_personality
            
            personality = get_adaptive_personality()
            
            # Smart processing - keep meaningful content
            response = shorten_repetition(response)  # Remove repetitive sentences only
            
            # Clean up formatting but don't truncate unnecessarily
            response = response.strip()
            
            # Only cap if truly excessive (>1000 chars is way too long)
            if len(response) > 1000:
                response = response[:1000] + "..."
            
            # Display once
            print(f"\nJ-Lite: {response}\n")
            
            # Save to history
            add_to_history(user_input, response)
            
            # Proactive engagement - occasionally ask questions or make suggestions
            proactive_roll = random.random()
            if proactive_roll < 0.10:  # 10% chance for follow-up questions
                follow_ups = [
                    f"\nWhat do you think about that?",
                    f"\nWant to dive deeper?",
                    f"\nAny other questions?",
                    f"\nShould we explore that more?",
                ]
                print(f"J-Lite:{random.choice(follow_ups)}")
            elif proactive_roll < 0.15:  # 5% chance for autonomous suggestions
                # AI takes initiative - use smarter proactivity
                try:
                    from adaptation.proactivity import get_autonomous_suggestion as get_smart_suggestion
                    suggestion = get_smart_suggestion()
                    if suggestion:
                        print(suggestion)
                        # Track autonomous action
                        mem = load_memory()
                        stats = mem.get("adaptation_engine", {}).get("performance_stats", {})
                        stats["autonomy_suggestions_made"] = stats.get("autonomy_suggestions_made", 0) + 1
                        mem["adaptation_engine"]["performance_stats"] = stats
                        save_memory(mem)
                except:
                    # Fallback if proactivity module not available
                    if should_take_initiative():
                        suggestion = generate_autonomous_suggestion()
                        print(f"J-Lite: {suggestion}")
                    else:
                        suggestions = [
                            f"\nYou been on any good CTFs lately?",
                            f"\nFound anything interesting in your reverse engineering?",
                            f"\nWe should talk about binary exploitation sometime.",
                        ]
                        print(f"J-Lite:{random.choice(suggestions)}")
            
        except KeyboardInterrupt:
            print("\n\nJ-Lite: Got it, heading out. Catch you later!")
            increment_session_count()
            break
        except EOFError:
            print("\n")
            break
        except Exception as e:
            print(f"ERROR: {type(e).__name__}: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
