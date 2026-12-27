import config
import telebot
from telebot import types

from logic import uptime_report, cpu_report, ram_report

bot = telebot.TeleBot(config.API_TOKEN)


def main_markup():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
    markup.add(
        types.KeyboardButton("/uptime"),
        types.KeyboardButton("/cpu"),
        types.KeyboardButton("/ram"),
    )
    return markup


@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        """Привет! Добро пожаловать в бот для мониторинга системы! 🖥


Команды:
/uptime — время работы системы
/cpu — информация о процессорах
/ram — информация об ОЗУ


Нажмите на кнопку ниже или введите команду вручную! 📊""",
        reply_markup=main_markup()
    )


@bot.message_handler(commands=["uptime"])
def send_uptime(message):
    bot.send_message(message.chat.id, uptime_report(), reply_markup=main_markup())


@bot.message_handler(commands=["cpu"])
def send_cpu(message):
    bot.send_message(message.chat.id, cpu_report(), reply_markup=main_markup())


@bot.message_handler(commands=["ram"])
def send_ram(message):
    bot.send_message(message.chat.id, ram_report(), reply_markup=main_markup())


if __name__ == "__main__":
    bot.infinity_polling()