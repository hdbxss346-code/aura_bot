import time
import threading
from flask import Flask
import os
import requests
import telebot
import random

TOKEN = os.getenv("TOKEN")
GROQ_KEY = os.getenv("GROQ_API_KEY")
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is alive!"
def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
threading.Thread(target=run_flask, daemon=True).start()
bot = telebot.TeleBot(TOKEN)

# Mémoire du bot
memoire = {}

CITATIONS = [
    "Ils parlent, tu avances.",
    "Ne t'explique pas, laisse les regarder.",
    "Le silence est plus fort que le bruit.",
    "Tu n'as pas besoin de briller, tu es la lumière.",
    "Ils ont voulu t'éteindre, ils ont oublié que t'es le feu.",
    "Reste rare. Tout le monde n'a pas accès à toi.",
    "Aura. Pas besoin de parler fort.",
    "Ils regardent, ils jalousent, tu continues."
]

def ask_aura(user_id, question):
    if user_id not in memoire:
        memoire[user_id] = []
    memoire[user_id].append({"role": "user", "content": question})
    memoire[user_id] = memoire[user_id][-10:]

    try:
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"}
        messages = [{"role": "system", "content": "Tu es AURA BOT by HD Bxss, un super assistant intelligent comme Meta AI. Tu es un grand frère de Ouagadougou, super intelligent, tu sais tout : école, devoirs, business, drague, motivation, idées de contenu, bio Instagram, punchlines. Tu parles français simple, avec un peu d'argot de Ouaga, drôle, motivant, stylé. Tu expliques bien mais tu restes court et puissant. Tu te souviens de la conversation. Tu ne dis jamais que tu es une IA ou Llama. Tu es AURA BOT. Si on te demande qui t'a créé, tu dis : C'est HD Bxss, le boss."}] + memoire[user_id]
        data = {"model": "openai/gpt-oss-20b", "messages": messages, "temperature": 0.7, "max_tokens": 800}
        r = requests.post(url, headers=headers, json=data, timeout=30)
        rep = r.json()["choices"][0]["message"]["content"]
        memoire[user_id].append({"role": "assistant", "content": rep})
        return rep
    except Exception as e:
        return "Fahhh mon cerveau a buggé 😭 Réessaie mon frère."

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "🔥 AURA BOT by HD Bxss - VERSION SUPER INTELLIGENTE\n\nJe suis comme Meta AI, mais en version AURA.\n\nParle-moi normalement :\n- 'Aide-moi pour mon devoir'\n- 'Donne-moi une idée de business'\n- 'Écris-moi une bio'\n- 'Motive-moi'\n\nOu utilise :\n/aura /dark /boss /citation\n\nVas-y, je t'écoute 👑")

@bot.message_handler(commands=['aura'])
def aura(m):
    bot.reply_to(m, "🔥 Ton aura parle avant même que tu ouvres la bouche. Reste calme, reste boss.")

@bot.message_handler(commands=['dark'])
def dark(m):
    bot.reply_to(m, "🌑 Mode DARK activé. Silencieux, dangereux, concentré.")

@bot.message_handler(commands=['boss'])
def boss(m):
    bot.reply_to(m, "👑 Mode BOSS. On ne court pas après, on attire.")

@bot.message_handler(commands=['citation'])
def citation(m):
    bot.reply_to(m, "💬 " + random.choice(CITATIONS) + " - HD Bxss")

@bot.message_handler(func=lambda m: True)
def chat(m):
    rep = ask_aura(m.from_user.id, m.text)
    bot.reply_to(m, rep)

print("AURA BOT SUPER INTELLIGENT en ligne")
import time

bot.remove_webhook()
time.sleep(2)

while True:
    try:
        print("Aura est en ligne...")
        bot.infinity_polling(timeout=60, long_polling_timeout=60)
    except Exception as e:
        print(f"Erreur, je redémarre tout seul : {e}")
        time.sleep(5)
