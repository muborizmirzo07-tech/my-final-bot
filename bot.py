import telebot
import requests

bot = telebot.TeleBot('8737834790:AAEPnTlpRza_qDbrdUTSsZsKsbOtXF3wEEw')

@bot.message_handler(func=lambda m: True)
def chat(message):
    try:
        res = requests.get(f"https://text.pollinations.ai/{message.text}")
        bot.reply_to(message, res.text)
    except:
        bot.reply_to(message, "Сервер банд аст, каме пас кӯшиш кунед.")

if __name__ == "__main__":
    bot.remove_webhook()
    bot.infinity_polling()
