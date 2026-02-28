#!/usr/bin/env python3
"""
REST API server for J-Lite
Allows communication from other machines on the network
"""

from flask import Flask, request, jsonify
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

try:
    from core.optimized_llm import ask_llm_optimized as ask_llm
except ImportError:
    from core.llm import ask_llm

from adaptation.engine import inject_context, get_operator_name, load_memory, save_memory
from adaptation.emotions import shift_emotion_based_on_user, get_emotional_state
from adaptation.observer import update_personality_from_observation
from core.conversation import add_to_history

app = Flask(__name__)

@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Send a message to J-Lite
    
    Request: POST /api/chat
    Body: {"message": "how are you?"}
    Response: {"response": "...", "emotion": "curious", "session": 13}
    """
    data = request.json
    
    if not data or 'message' not in data:
        return jsonify({"error": "message required"}), 400
    
    user_message = data['message'].strip()
    
    if not user_message:
        return jsonify({"error": "message cannot be empty"}), 400
    
    try:
        # Observe and adapt
        update_personality_from_observation(user_message)
        shift_emotion_based_on_user(user_message)
        
        # Get emotion state
        emotion = get_emotional_state()
        
        # Build prompt with context
        prompt = inject_context(user_message)
        
        # Get response from LLM
        response = ask_llm(prompt, stream=False, show_thinking=False)
        
        # Save to history
        add_to_history(user_message, response)
        
        # Get session count
        mem = load_memory()
        sessions = mem.get("adaptation_engine", {}).get("total_sessions", 0)
        
        return jsonify({
            "response": response,
            "emotion": emotion,
            "session": sessions,
            "status": "success"
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e),
            "status": "error"
        }), 500

@app.route('/api/status', methods=['GET'])
def status():
    """Get J-Lite status"""
    try:
        mem = load_memory()
        return jsonify({
            "name": mem.get("ai_identity", {}).get("temporary_name", "J-Lite"),
            "emotion": get_emotional_state(),
            "session": mem.get("adaptation_engine", {}).get("total_sessions", 0),
            "status": "online"
        })
    except Exception as e:
        return jsonify({"error": str(e), "status": "offline"}), 500

@app.route('/api/avatar', methods=['GET'])
def avatar():
    """Get ASCII avatar"""
    try:
        from core.avatar import create_ascii_avatar, get_avatar_personality_description
        return jsonify({
            "avatar": create_ascii_avatar(),
            "description": get_avatar_personality_description()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def stats():
    """Get performance statistics"""
    try:
        mem = load_memory()
        perf_stats = mem.get("adaptation_engine", {}).get("performance_stats", {})
        return jsonify(perf_stats)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/history', methods=['GET'])
def history():
    """Get recent conversation history"""
    try:
        mem = load_memory()
        conv_hist = mem.get("adaptation_engine", {}).get("conversation_history", [])
        
        # Return last 10
        recent = conv_hist[-10:] if conv_hist else []
        
        return jsonify({
            "history": recent,
            "total": len(conv_hist)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("🚀 J-Lite REST API Server")
    print("=" * 50)
    print("Listening on http://0.0.0.0:5000")
    print("")
    print("Endpoints:")
    print("  POST   /api/chat          - Send message")
    print("  GET    /api/status        - Get J-Lite status")
    print("  GET    /api/avatar        - Get avatar")
    print("  GET    /api/stats         - Performance stats")
    print("  GET    /api/history       - Chat history")
    print("")
    print("Example:")
    print("  curl -X POST http://localhost:5000/api/chat \\")
    print("    -H 'Content-Type: application/json' \\")
    print("    -d '{\"message\": \"how are you?\"}'")
    print("=" * 50)
    print("")
    
    # Run server
    app.run(host='0.0.0.0', port=5000, debug=False)
