

import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL_ID"]
SECRET = os.environ["WEBHOOK_SECRET"]

API = f"https://api.telegram.org/bot{TOKEN}"

KEYBOARD = {
    "inline_keyboard": [[
        {
            "text": "🌐 زيارة الموقع",
            "url": "https://brandixo.store",
            "style": "primary"
        },
        {
            "text": "📱 تحميل التطبيق",
            "url": "https://brandixo.store/apk",
            "style": "success"
        }
    ]]
}


@app.route("/")
def home():
    return "Brandixo Bot is running!"


@app.route("/webhook", methods=["POST"])
def webhook():
    if request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token"
    ) != SECRET:
        return "Unauthorized", 403

    data = request.get_json(silent=True) or {}
    message = data.get("message")

    if not message:
        return "OK", 200

    chat_id = message["chat"]["id"]
    message_id = message["message_id"]

    if message.get("text", "").startswith("/"):
        return "OK", 200

    result = requests.post(
        f"{API}/copyMessage",
        json={
            "chat_id": CHANNEL,
            "from_chat_id": chat_id,
            "message_id": message_id,
            "reply_markup": KEYBOARD
        },
        timeout=20
    )

    print("Telegram:", result.text)
    return "OK", 200


def setup_webhook():
    base_url = os.environ.get("RENDER_EXTERNAL_URL")

    if base_url:
        requests.post(
            f"{API}/setWebhook",
            json={
                "url": f"{base_url}/webhook",
                "secret_token": SECRET
            },
            timeout=20
        )


setup_webhook()
