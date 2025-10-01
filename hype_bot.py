#!/usr/bin/env python3
"""
GroupMe Hype Bot
Responds with hype messages whenever Jake Peterson posts
"""

import os
import json
import requests
from flask import Flask, request, jsonify
import random

app = Flask(__name__)

# Configuration
BOT_ID = os.environ.get("GROUPME_HYPE_BOT_ID", "").strip()
TARGET_NAME = os.environ.get("GROUPME_TARGET_NAME", "Jake Peterson").strip()
POST_URL = "https://api.groupme.com/v3/bots/post"

# Hype messages to randomly choose from
HYPE_MESSAGES = [
    "Let's go Jake! 🔥",
    "Jake is on fire today! 💪",
    "Jake bringing the energy! ⚡",
    "Jake Peterson in the house! 🏠",
    "Jake with another banger! 🎯",
    "Jake absolutely crushing it! 💥",
    "Jake Peterson, what a legend! 👑",
    "Jake bringing the heat! 🌶️",
    "Jake Peterson strikes again! ⚡",
    "Jake with that premium content! 📈",
    "Jake Peterson never misses! 🎯",
    "Jake bringing the vibes! ✨"
]

def post_message(text):
    """Post a message to the GroupMe chat"""
    if not BOT_ID:
        print("ERROR: GROUPME_HYPE_BOT_ID not set")
        return False
    
    payload = {
        "bot_id": BOT_ID,
        "text": text
    }
    
    try:
        response = requests.post(POST_URL, json=payload, timeout=10)
        if response.status_code in [200, 201, 202]:
            print(f"Posted: {text}")
            return True
        else:
            print(f"Failed to post: {response.status_code} {response.text}")
            return False
    except Exception as e:
        print(f"Error posting message: {e}")
        return False

@app.route('/webhook', methods=['POST'])
def webhook():
    """Handle incoming GroupMe webhook messages"""
    try:
        data = request.get_json()
        
        # Log the incoming message for debugging
        print(f"Received message: {json.dumps(data, indent=2)}")
        
        # Extract message details
        text = data.get('text', '').strip()
        name = data.get('name', '').strip()
        
        # Check if the message is from our target person
        if name.lower() == TARGET_NAME.lower():
            # Pick a random hype message
            hype_message = random.choice(HYPE_MESSAGES)
            
            # Post the hype response
            success = post_message(hype_message)
            
            if success:
                return jsonify({"status": "success", "response": hype_message})
            else:
                return jsonify({"status": "error", "message": "Failed to post response"}), 500
        else:
            print(f"Message from {name}, not responding")
            return jsonify({"status": "ignored", "reason": "Not from target user"})
            
    except Exception as e:
        print(f"Error processing webhook: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "bot_id_configured": bool(BOT_ID),
        "target_name": TARGET_NAME,
        "hype_messages_count": len(HYPE_MESSAGES)
    })

@app.route('/test', methods=['GET'])
def test_endpoint():
    """Test endpoint to verify the bot works"""
    if not BOT_ID:
        return jsonify({"error": "BOT_ID not configured"}), 400
    
    # Send a test message
    test_message = "🤖 Hype bot is online and ready to respond to Jake Peterson!"
    success = post_message(test_message)
    
    return jsonify({
        "status": "test_complete",
        "message_sent": success,
        "test_message": test_message
    })

if __name__ == '__main__':
    print(f"Starting GroupMe Hype Bot")
    print(f"Target: {TARGET_NAME}")
    print(f"Bot ID configured: {bool(BOT_ID)}")
    print(f"Available hype messages: {len(HYPE_MESSAGES)}")
    
    # Run the Flask app
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
