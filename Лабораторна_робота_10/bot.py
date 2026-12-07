"""
Лабораторна робота №12. Telegram-бот з тестом з Python.
Бібліотека: pyTelegramBotAPI (telebot).
Токен береться зі змінної середовища BOT_TOKEN.
"""
import os

import telebot
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

from quiz import Quiz

TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise SystemExit("Задайте змінну середовища BOT_TOKEN (токен від @BotFather)")

bot = telebot.TeleBot(TOKEN)
sessions = {}          # chat_id -> Quiz


def send_question(chat_id):
    quiz = sessions[chat_id]
    item = quiz.question()
    kb = InlineKeyboardMarkup(row_width=1)
    for i, opt in enumerate(item["options"]):
        kb.add(InlineKeyboardButton(opt, callback_data=f"ans:{quiz.current}:{i}"))
    bot.send_message(chat_id, f"Питання {quiz.current + 1}/{len(quiz.items)}\n\n{item['text']}",
                     reply_markup=kb)


@bot.message_handler(commands=["start"])
def start(message):
    sessions[message.chat.id] = Quiz()
    bot.send_message(message.chat.id,
                     "Привіт! Пройдіть тест з 10 питань про Python. "
                     "Обирайте відповідь кнопкою. /start — почати заново.")
    send_question(message.chat.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("ans:"))
def on_answer(call):
    chat_id = call.message.chat.id
    quiz = sessions.get(chat_id)
    _, q_index, opt_index = call.data.split(":")
    # захист від повторного натискання старих кнопок
    if quiz is None or quiz.done or int(q_index) != quiz.current:
        bot.answer_callback_query(call.id, "Це питання вже неактивне")
        return
    ok, correct = quiz.answer(int(opt_index))
    bot.answer_callback_query(call.id)
    bot.edit_message_reply_markup(chat_id, call.message.message_id, reply_markup=None)
    bot.send_message(chat_id, "✅ Правильно!" if ok else f"❌ Неправильно. Відповідь: {correct}")
    if quiz.done:
        bot.send_message(chat_id, quiz.report())
        sessions.pop(chat_id, None)
    else:
        send_question(chat_id)


@bot.message_handler(func=lambda m: True)
def fallback(message):
    bot.send_message(message.chat.id, "Напишіть /start, щоб почати тест.")


if __name__ == "__main__":
    print("Бот запущено...")
    bot.infinity_polling()
