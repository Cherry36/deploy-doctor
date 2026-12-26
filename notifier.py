import requests

import config


def build_message(job, number, build_url, problems):
    """Make the text of the Telegram message for one failed build."""
    text = f"Build FAILED: {job} #{number}\n\n"
    if not problems:
        text += "No known problem found. Please read the log.\n"
    for p in problems:
        text += f"Problem: {p['name']}\n"
        text += f"Line: {p['line']}\n"
        text += f"Fix: {p['fix']}\n\n"
    text += f"Log: {build_url}console"
    return text


def send_telegram(text):
    """Send a message to Telegram. Returns True if it was sent."""
    if not config.TELEGRAM_BOT_TOKEN or not config.TELEGRAM_CHAT_ID:
        print("Telegram is not set up. The message would be:\n" + text)
        return False

    url = f"https://api.telegram.org/bot{config.TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": config.TELEGRAM_CHAT_ID, "text": text}
    try:
        response = requests.post(url, data=data, timeout=10)
    except requests.RequestException as error:
        print("Could not reach Telegram:", error)
        return False

    if response.status_code != 200:
        print("Telegram error:", response.status_code, response.text)
        return False
    return True


if __name__ == "__main__":
    # Quick test: python notifier.py
    send_telegram("Hello from Deploy Doctor!")