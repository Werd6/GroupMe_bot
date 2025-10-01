#!/usr/bin/env python3
import os, json, random, datetime, sys
import requests
from pathlib import Path

BOT_ID = os.environ.get("GROUPME_BOT_ID", "").strip()
ONE_OFF_MESSAGE = os.environ.get("GROUPME_MESSAGE", "").strip()
ROTATE_FILE = os.environ.get("GROUPME_ROTATE_FILE", "").strip()

POST_URL = "https://api.groupme.com/v3/bots/post"

def pick_message():
    if ONE_OFF_MESSAGE:
        return ONE_OFF_MESSAGE
    
    if ROTATE_FILE:
        p = Path(ROTATE_FILE).expanduser()
        if p.exists():
            lines = [l.strip() for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
            if lines:
                # Use current day of year as rotation index for consistent daily rotation
                day_of_year = datetime.datetime.now().timetuple().tm_yday
                msg_index = (day_of_year - 1) % len(lines)
                return lines[msg_index]
    
    return "Daily reminder: share one win from yesterday ✨"

def post(text):
    if not BOT_ID or len(BOT_ID) < 10:
        raise SystemExit("ERROR: GROUPME_BOT_ID is missing or looks invalid.")
    payload = {"bot_id": BOT_ID, "text": text}
    try:
        r = requests.post(POST_URL, json=payload, timeout=20)
    except requests.RequestException as e:
        raise SystemExit(f"Network error posting to GroupMe: {e}")
    if r.status_code not in (200,201,202):
        # Print useful diagnostics
        raise SystemExit(f"Post failed: {r.status_code} {r.text}\nPayload: {json.dumps(payload)}")
    # GroupMe often returns 202 for success with empty body
    if r.text.strip():
        try:
            meta = r.json().get("meta", {})
            if meta.get("code") not in (200,201,202):
                raise SystemExit(f"Unexpected API meta code: {meta}")
        except (json.JSONDecodeError, requests.exceptions.JSONDecodeError):
            # Empty response body is fine for 202 status
            pass
    return True

if __name__ == "__main__":
    msg = pick_message()
    now = datetime.datetime.now().isoformat(timespec="seconds")
    print(f"[{now}] Posting: {msg}")
    post(msg)
    print("✅ Posted")