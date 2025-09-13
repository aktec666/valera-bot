import telebot
import config

API_TOKEN = config.token

bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, "hello!")

def echo_message(message):
    bot.reply_to(message, message.text)


bot.infinity_polling()