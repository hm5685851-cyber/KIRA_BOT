
import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.getenv("BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}"

@app.route("/", methods=["GET"])
def home():
    return "KIRA BOT is running 🖤"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}
    msg = data.get("message", {})

    if not msg or "text" not in msg:
        return "OK", 200

    chat_id = msg["chat"]["id"]
    text = msg["text"].strip()

    reply = None

    if text == "/start":
        reply = "أهلاً بيك في KIRA 🖤\nبوتك الشامل جاهز!"
    elif text == "بوت":
        reply = "وه اسمي KIRA 🖤"
    elif text == "كيرا":
        reply = "معاك 🤍"
    elif text == "/help":
        reply = "أوامر KIRA:\n/start\n/help\n/balance"
    elif text == "/balance":
        reply = "رصيدك: 0 🪙"

    if reply:
        requests.post(
            f"{API}/sendMessage",
            json={"chat_id": chat_id, "text": reply},
            timeout=10
        )

    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
