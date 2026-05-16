import telebot
from telebot import types

from config import BOT_TOKEN, ADMIN_IDS
import db

# Инициализация бота
bot = telebot.TeleBot(BOT_TOKEN)

# Инициализация базы данных при запуске
db.init_db()

def get_main_menu(user_id):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_schedule = types.KeyboardButton("Показать расписание")
    btn_help = types.KeyboardButton("Помощь")
    
    markup.add(btn_schedule, btn_help)
    
    # Если пользователь есть в списке админов, добавляем кнопку редактирования
    if user_id in ADMIN_IDS:
        btn_edit = types.KeyboardButton("Изменить расписание")
        markup.add(btn_edit)
        
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    first_name = message.from_user.first_name or "Студент"
    
    bot.send_message(
        message.chat.id,
        f"Здравствуйте, {first_name}! \n"
        "Я бот вашей онлайн-школы. Выберите нужное действие в меню ниже.",
        reply_markup=get_main_menu(message.from_user.id)
    )

@bot.message_handler(func=lambda message: message.text == "Показать расписание")
def send_schedule(message):
    schedule_text = db.get_schedule()
    bot.send_message(message.chat.id, schedule_text)

@bot.message_handler(func=lambda message: message.text == "Помощь")
def send_help(message):
    bot.send_message(
        message.chat.id,
        "Если у вас возникли вопросы, пожалуйста, напишите нашему администратору."
    )



@bot.message_handler(func=lambda message: message.text == "Изменить расписание")
def request_new_schedule(message):
    if message.from_user.id not in ADMIN_IDS:
        bot.send_message(message.chat.id, "У вас нет прав для этого действия.")
        return

    msg = bot.send_message(
        message.chat.id,
        "Отправьте мне новым сообщением актуальное расписание.\n\n"
        "Вы можете использовать эмодзи и перенос строк. Чтобы отменить действие, напишите /cancel"
    )
    bot.register_next_step_handler(msg, process_schedule_update)

def process_schedule_update(message):
    if message.text == '/cancel':
        bot.send_message(message.chat.id, "Изменение расписания отменено.")
        return
        
    new_text = message.text
    db.update_schedule(new_text)
    
    bot.send_message(message.chat.id, "Расписание успешно обновлено!")

if __name__ == "__main__":
    print("Бот с базой данных запущен...")
    bot.infinity_polling(none_stop=True)
