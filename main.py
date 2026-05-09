import telebot
from telebot import types
from config import TOKEN

bot = telebot.TeleBot(TOKEN)   


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn1 = types.KeyboardButton("📅 Расписание")
    btn2 = types.KeyboardButton("ℹ️ Помощь")

    markup.add(btn1, btn2)

    bot.send_message(
        message.chat.id,
        "👋 Добро пожаловать в онлайн-школу!\nВыберите действие:",
        reply_markup=markup
    )


@bot.message_handler(func=lambda message: message.text == "📅 Расписание")
def schedule(message):
    text = (
        "📚 Расписание уроков:\n\n"
        "🕘 09:00 — Математика\n"
        "🕚 11:00 — Английский\n"
        "🕓 16:00 — Программирование"
    )

    bot.send_message(message.chat.id, text)

@bot.message_handler(func=lambda message: message.text == "ℹ️ Помощь")
def help_command(message):
    bot.send_message(
        message.chat.id,
        "Нажмите «📅 Расписание», чтобы посмотреть уроки."
    )



bot.polling(none_stop=True)