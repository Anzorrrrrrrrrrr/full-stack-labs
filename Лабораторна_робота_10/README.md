# Лабораторна робота №12. Telegram-бот

Бот-тест з Python на бібліотеці **pyTelegramBotAPI**.

- `/start` — 10 випадкових питань (з банку з 15) у випадковому порядку, варіанти відповідей
  також перемішуються; відповіді — кнопками.
- Після кожної відповіді бот повідомляє, чи вона правильна; наприкінці — звіт: бали, дата,
  тривалість і розбір кожного питання.

Файли: `bot.py` (Telegram), `quiz.py` (логіка тесту), `questions.py` (питання), `test_quiz.py`.

## Запуск
```bash
pip install -r requirements.txt
export BOT_TOKEN=<токен від @BotFather>      # Windows: set BOT_TOKEN=...
python bot.py
pytest test_quiz.py                           # перевірка логіки без Telegram
```

## Heroku
```bash
heroku create my-python-quiz-bot
heroku config:set BOT_TOKEN=<токен>
git push heroku main
heroku ps:scale worker=1        # Procfile: worker: python bot.py
```

## Висновки
Відокремлення логіки тесту (`Quiz`) від Telegram-обробників дає змогу тестувати її без мережі.
Inline-кнопки та `callback_query` зручніші за текстові відповіді й захищають від некоректного введення.
