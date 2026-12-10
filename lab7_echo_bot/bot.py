import os
from dotenv import load_dotenv
import telebot


def create_bot(token: str) -> telebot.TeleBot:
    bot = telebot.TeleBot(token)

    @bot.message_handler(func=lambda message: True)
    def echo_all(message: telebot.types.Message) -> None:
        if message.text is not None:
            bot.reply_to(message, message.text)
        else:
            bot.send_message(message.chat.id, "Отримав нетекстове повідомлення.")

    return bot


def main() -> None:
    load_dotenv(override=True)
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("Не знайдено BOT_TOKEN. Перевірте файл .env або змінні середовища.")

    bot = create_bot(token)
    print("Ехо-бот запущено...")
    bot.infinity_polling(skip_pending=True)


if __name__ == "__main__":
    main()