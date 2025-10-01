#!/usr/bin/env python3
"""
Setup script for the GroupMe Hype Bot
This helps you create the bot and configure the webhook
"""

import os
import requests
import json

def create_bot():
    """Create a new GroupMe bot for the hype responses"""
    print("🤖 GroupMe Hype Bot Setup")
    print("=" * 40)
    
    # Get bot configuration
    print("\n1. First, you need to create a bot in your GroupMe group:")
    print("   - Go to https://dev.groupme.com/bots")
    print("   - Click 'Create Bot'")
    print("   - Select your group")
    print("   - Bot Name: 'Jake Hype Bot' (or whatever you want)")
    print("   - Bot Command: '@hype' (optional)")
    print("   - Avatar URL: (optional)")
    
    bot_id = input("\n2. Enter the Bot ID from the created bot: ").strip()
    
    if not bot_id:
        print("❌ Bot ID is required!")
        return
    
    # Save bot ID to environment
    env_file = ".env_hype"
    with open(env_file, "w") as f:
        f.write(f"GROUPME_HYPE_BOT_ID={bot_id}\n")
        f.write("GROUPME_TARGET_NAME=Jake Peterson\n")
    
    print(f"✅ Bot ID saved to {env_file}")
    
    # Test the bot
    print("\n3. Testing the bot...")
    test_message = "🤖 Hype bot setup complete! Ready to respond to Jake Peterson!"
    
    payload = {
        "bot_id": bot_id,
        "text": test_message
    }
    
    try:
        response = requests.post("https://api.groupme.com/v3/bots/post", json=payload, timeout=10)
        if response.status_code in [200, 201, 202]:
            print("✅ Test message sent successfully!")
            print(f"   Message: {test_message}")
        else:
            print(f"❌ Failed to send test message: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Error sending test message: {e}")
    
    print("\n4. Next steps:")
    print("   - Deploy this bot to a server with a public URL")
    print("   - Set up the webhook URL in your GroupMe group")
    print("   - The webhook URL should be: https://your-server.com/webhook")
    
    return bot_id

def setup_webhook():
    """Instructions for setting up the webhook"""
    print("\n🔗 Webhook Setup Instructions")
    print("=" * 40)
    
    print("""
To set up the webhook so the bot can receive messages:

1. Deploy your bot to a server with a public URL (like Heroku, Railway, or Replit)

2. Go to your GroupMe group settings:
   - Open your group in the GroupMe app
   - Tap the group name at the top
   - Tap "Group Settings"
   - Tap "Bots"

3. Find your bot and tap "Edit"

4. Set the Callback URL to: https://your-deployed-app.herokuapp.com/webhook
   (Replace with your actual deployment URL)

5. Save the changes

Now whenever someone posts in the group, your bot will receive the message
and respond with hype if it's from Jake Peterson!
""")

if __name__ == "__main__":
    create_bot()
    setup_webhook()
