"""
Web Monitor — Track changes on any website and get Telegram alerts.
No API keys for monitoring. Just Python + requests + difflib.

Usage:
    python monitor.py

Cron (check every 30 min):
    */30 * * * * cd /path && python monitor.py
"""
import requests
import hashlib
import os
import difflib

URLS = [
    "https://news.ycombinator.com",
    "https://github.com/trending",
]

TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
CACHE_DIR = "cache"


def get_page_hash(url):
    try:
        r = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        return hashlib.md5(r.text.encode()).hexdigest(), r.text
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None, None


def send_alert(message):
    if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID:
        requests.post(
            f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage",
            json={"chat_id": TELEGRAM_CHAT_ID, "text": message[:4000]},
            timeout=10,
        )
    print(message)


def monitor():
    os.makedirs(CACHE_DIR, exist_ok=True)

    for url in URLS:
        safe_name = hashlib.md5(url.encode()).hexdigest()
        cache_file = os.path.join(CACHE_DIR, f"{safe_name}.txt")
        hash_file = os.path.join(CACHE_DIR, f"{safe_name}.hash")

        current_hash, current_text = get_page_hash(url)
        if not current_hash:
            continue

        if os.path.exists(hash_file):
            old_hash = open(hash_file).read().strip()
            if old_hash != current_hash:
                send_alert(f"🔔 Change detected on:\n{url}")
                print(f"Changed: {url}")
            else:
                print(f"No change: {url}")
        else:
            print(f"First check: {url}")

        with open(hash_file, "w") as f:
            f.write(current_hash)
        with open(cache_file, "w") as f:
            f.write(current_text or "")


if __name__ == "__main__":
    monitor()
