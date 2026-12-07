"""Логіка тесту, незалежна від Telegram (легко тестувати)."""
import random
from datetime import datetime

from questions import QUESTIONS


class Quiz:
    def __init__(self, count=10, rnd=random):
        # випадкові 10 питань у випадковому порядку
        picked = rnd.sample(QUESTIONS, count)
        self.items = []
        for text, options in picked:
            correct = options[0]
            shuffled = options[:]
            rnd.shuffle(shuffled)                 # випадковий порядок відповідей
            self.items.append({"text": text, "options": shuffled, "correct": correct})
        self.current = 0
        self.score = 0
        self.answers = []
        self.started = datetime.now()
        self.finished = None

    @property
    def done(self):
        return self.current >= len(self.items)

    def question(self):
        return self.items[self.current]

    def answer(self, option_index):
        """Приймає індекс обраної відповіді, повертає (правильно?, правильна)."""
        item = self.question()
        chosen = item["options"][option_index]
        ok = chosen == item["correct"]
        self.score += ok
        self.answers.append((item["text"], chosen, item["correct"], ok))
        self.current += 1
        if self.done:
            self.finished = datetime.now()
        return ok, item["correct"]

    def report(self):
        duration = (self.finished or datetime.now()) - self.started
        mins, secs = divmod(int(duration.total_seconds()), 60)
        lines = ["📋 Результати тесту",
                 f"Бали: {self.score} з {len(self.items)}",
                 f"Дата: {self.started:%d.%m.%Y %H:%M}",
                 f"Тривалість: {mins} хв {secs} с", ""]
        for i, (q, chosen, correct, ok) in enumerate(self.answers, 1):
            mark = "✅" if ok else f"❌ (правильно: {correct})"
            lines.append(f"{i}. {q}\n   Ваша відповідь: {chosen} {mark}")
        return "\n".join(lines)
