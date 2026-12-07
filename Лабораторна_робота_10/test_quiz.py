"""Перевірка логіки тесту без Telegram."""
import random
from quiz import Quiz


def test_quiz_flow():
    q = Quiz(rnd=random.Random(1))
    assert len(q.items) == 10
    assert len({it["text"] for it in q.items}) == 10
    for _ in range(10):
        item = q.question()
        q.answer(item["options"].index(item["correct"]))
    assert q.done and q.score == 10
    assert "Бали: 10 з 10" in q.report()


def test_random_order():
    a, b = Quiz(rnd=random.Random(1)), Quiz(rnd=random.Random(2))
    assert [i["text"] for i in a.items] != [i["text"] for i in b.items]
