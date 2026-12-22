import random, os
import telebot

TOKEN = os.environ.get("TOKEN")
bot = telebot.TeleBot(TOKEN)

CITATIONS = [
    "🖤 Ils parlent, tu avances.",
    "👑 Ne t'explique pas, laisse-les regarder.",
    "🌑 Le silence est plus fort que le bruit.",
    "🔥 Tu n'as pas besoin de briller, tu es la lumière.",
    "😈 Ils ont voulu t'éteindre, ils ont oublié que t'es le feu.",
    "💎 Reste rare. Tout le monde n'a pas accès à toi.",
    "🖤 Aura. Pas besoin de parler fort.",
    "👁️ Ils regardent, ils jalousent, tu continues.",
]

def envoyer_photo(message, dossier, caption):
    fichiers = os.listdir(dossier)
    photo = random.choice(fichiers)
    chemin = os.path.join(dossier, photo)
    with open(chemin, 'rb') as f:
        bot.send_photo(message.chat.id, f, caption=caption)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🔥 AURA BOT by HD Bxss\n\n/aura -> image au hasard\n/dark -> mode sombre\n/boss -> mode patron\n/citation -> phrase d'aura")

@bot.message_handler(commands=['aura'])
def aura(message):
    envoyer_photo(message, "aura_images", "🖤 Aura. Ne t'explique pas, laisse-les regarder.")

@bot.message_handler(commands=['dark'])
def dark(message):
    envoyer_photo(message, "aura_dark", "🌑 Mode sombre activé. Personne ne te voit venir.")

@bot.message_handler(commands=['boss'])
def boss(message):
    envoyer_photo(message, "aura_boss", "👑 Mode patron. Tu n'entres pas dans la pièce, tu la possèdes.")

@bot.message_handler(commands=['citation'])
def citation(message):
    bot.reply_to(message, random.choice(CITATIONS))

print("Aura Bot lance... V2")
bot.polling()