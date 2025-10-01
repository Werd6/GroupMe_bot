# GroupMe Hype Bot for Jake Peterson

A webhook-based GroupMe bot that automatically responds with hype messages whenever Jake Peterson posts in the chat.

## Features

- 🎯 **Targeted responses**: Only responds to messages from Jake Peterson
- 🔥 **Random hype messages**: 12 different hype responses to keep it fresh
- ⚡ **Real-time**: Responds immediately when Jake posts
- 🤖 **Webhook-based**: Listens for incoming messages from GroupMe

## Setup

### 1. Create the Bot

Run the setup script:
```bash
python3 setup_hype_bot.py
```

This will:
- Guide you through creating a GroupMe bot
- Save your bot ID
- Send a test message

### 2. Deploy to Heroku (Free)

1. Install Heroku CLI
2. Create a new app:
   ```bash
   heroku create your-hype-bot-name
   ```
3. Set environment variables:
   ```bash
   heroku config:set GROUPME_HYPE_BOT_ID=your_bot_id_here
   heroku config:set GROUPME_TARGET_NAME="Jake Peterson"
   ```
4. Deploy:
   ```bash
   git add .
   git commit -m "Add hype bot"
   git push heroku main
   ```

### 3. Configure Webhook

1. Go to your GroupMe group settings
2. Find your bot and edit it
3. Set Callback URL to: `https://your-app-name.herokuapp.com/webhook`
4. Save changes

## How It Works

1. **Jake Peterson posts** a message in the group
2. **GroupMe sends** the message to your webhook
3. **Bot detects** it's from Jake Peterson
4. **Bot responds** with a random hype message like:
   - "Let's go Jake! 🔥"
   - "Jake bringing the energy! ⚡"
   - "Jake Peterson in the house! 🏠"

## Customization

### Change Target Person
Set the `GROUPME_TARGET_NAME` environment variable to someone else's name.

### Add More Hype Messages
Edit the `HYPE_MESSAGES` list in `hype_bot.py` to add your own hype responses.

### Test Endpoints

- `GET /health` - Check if bot is running
- `GET /test` - Send a test message
- `POST /webhook` - Receives GroupMe messages

## Local Testing

```bash
# Set environment variables
export GROUPME_HYPE_BOT_ID="your_bot_id"
export GROUPME_TARGET_NAME="Jake Peterson"

# Install dependencies
pip install -r requirements_hype.txt

# Run the bot
python3 hype_bot.py
```

The bot will run on `http://localhost:5000` and you can test with:
- `http://localhost:5000/health`
- `http://localhost:5000/test`
