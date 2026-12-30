import os, threading, time, requests
from flask import Flask

TOKEN = os.environ.get("BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}"
app = Flask(__name__)

@app.route("/")
def home():
    return "Bot en ligne"

def send(chat_id, text):
    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": text})

def bot():
    offset = 0
    while True:
        try:
            r = requests.get(f"{API}/getUpdates", params={"offset": offset, "timeout": 30}, timeout=35).json()
            for u in r.get("result", []):
                offset = u["update_id"] + 1
                msg = u.get("message", {})
                text = msg.get("text", "")
                chat = msg.get("chat", {}).get("id")
                if not chat:
                    continue
                if text.startswith("/start"):
                    send(chat, "Salut boss ! Bot Aubain en ligne.\nTape /promo pour voir la promo.")
                elif text.startswith("/promo"):
                    send(chat, "Promo du jour : contacte l'admin pour en profiter !")
                else:
                    send(chat, "Tape /start ou /promo")
        except Exception as e:
            print(e)
            time.sleep(5)

threading.Thread(target=bot, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
