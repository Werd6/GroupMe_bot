# GroupMe Daily Bot

A bot that posts daily messages to a GroupMe chat, rotating through a list of messages.

## Features

- Posts one message daily at 9:00 AM UTC (4:00 AM EST / 5:00 AM EDT)
- Rotates through messages in order from `messages.txt`
- Runs automatically via GitHub Actions (even when your laptop is off)
- Can be triggered manually from GitHub Actions tab

## Setup

### 1. Create GitHub Repository

1. Go to [GitHub](https://github.com) and create a new repository
2. Push this code to your repository:
   ```bash
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

### 2. Set Up Secrets

1. Go to your repository on GitHub
2. Click **Settings** → **Secrets and variables** → **Actions**
3. Click **New repository secret**
4. Add the secret:
   - **Name**: `GROUPME_BOT_ID`
   - **Value**: `d6d157820c166df028e003badc`

### 3. Customize Schedule (Optional)

Edit `.github/workflows/daily-bot.yml` and change the cron schedule:
- Current: `'0 9 * * *'` (9:00 AM UTC daily)
- Format: `'minute hour day month day-of-week'`
- Examples:
  - `'0 14 * * *'` (2:00 PM UTC / 9:00 AM EST)
  - `'30 9 * * 1-5'` (9:30 AM UTC, weekdays only)

### 4. Customize Messages

Edit `messages.txt` to add your own messages, one per line.

## Manual Testing

You can trigger the bot manually:
1. Go to your repository on GitHub
2. Click **Actions** tab
3. Click **Daily GroupMe Bot**
4. Click **Run workflow** button

## Local Testing

```bash
# Set environment variables
export GROUPME_BOT_ID="d6d157820c166df028e003badc"
export GROUPME_ROTATE_FILE="./messages.txt"

# Run the bot
python main.py

# Or use the wrapper script
./run_bot.sh
```

## How It Works

1. GitHub Actions runs the workflow daily
2. The bot reads the first message from `messages.txt`
3. Posts the message to GroupMe
4. Moves that message to the end of the file
5. Commits the updated message order back to the repository

This ensures the bot will run even when your laptop is off, and the message rotation is preserved.
