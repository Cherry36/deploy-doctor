import requests

import config

url = f"https://api.telegram.org/bot{config.TELEGRAM_BOT_TOKEN}/getUpdates"
data = requests.get(url, timeout=10).json()

if not data.get("ok"):
    print("Token is wrong. Copy it again from BotFather.")
elif not data["result"]:
    print("No messages yet. Open your bot in Telegram, press Start, send 'hi', then run this again.")
else:
    for update in data["result"]:
        chat = update.get("message", {}).get("chat")
        if chat:
            print("Your chat ID is:", chat["id"])
            break