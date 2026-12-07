"""
Лабораторна робота №6. Робота з файлами.

Запуск окремого завдання:  python files_lab.py <номер> [аргументи]
  python files_lab.py 1
  python files_lab.py 2 5 8 13 -4      # числа з командного рядка
  python files_lab.py 3 | 4 | 5 | 6 | 7
"""
import csv
import os
import re
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))


def path(name):
    """Повний шлях до файлу в папці лабораторної."""
    return os.path.join(BASE, name)


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ---------- Завдання 1 ----------
def task1():
    """Зчитуємо 10 чисел з numbers.txt, рахуємо суму, пишемо у sum_numbers.txt."""
    with open(path("numbers.txt"), encoding="utf-8") as f:
        numbers = [float(line) for line in f if line.strip()]
    total = sum(numbers)
    print("Числа:", numbers)
    print("Сума:", total)
    with open(path("sum_numbers.txt"), "w", encoding="utf-8") as f:
        f.write(f"Сума чисел з numbers.txt: {total}\n")


# ---------- Завдання 2 ----------
def task2(args):
    """Числа з командного рядка -> файл з інформацією про парність."""
    if not args:
        args = input("Введіть цілі числа через пробіл: ").split()
    with open(path("parity.txt"), "w", encoding="utf-8") as f:
        for raw in args:
            try:
                n = int(raw)
            except ValueError:
                f.write(f"{raw} - не є цілим числом\n")
                continue
            f.write(f"{n} - {'парне' if n % 2 == 0 else 'непарне'}\n")
    print(open(path("parity.txt"), encoding="utf-8").read())


# ---------- Завдання 3 ----------
def task3():
    """Читання learning_python.txt трьома способами + сортування за довжиною."""
    fname = path("learning_python.txt")
    print("--- Читання всього файлу ---")
    with open(fname, encoding="utf-8") as f:
        print(f.read())
    print("--- Перебір рядків ---")
    with open(fname, encoding="utf-8") as f:
        for line in f:
            print(line.rstrip())
    print("--- Список, відсортований за довжиною (від найдовшого) ---")
    with open(fname, encoding="utf-8") as f:
        lines = [line.rstrip() for line in f if line.strip()]
    for line in sorted(lines, key=len, reverse=True):
        print(f"({len(line)}) {line}")


# ---------- Завдання 4 ----------
def task4(language="C", answers=None):
    """Замінюємо Python на іншу мову, зберігаємо в новий каталог, а користувач
    позначає, які твердження істинні (лишаються у файлі), а які хибні
    (переносяться в окремий файл)."""
    out_dir = path(f"lang_{language}")
    os.makedirs(out_dir, exist_ok=True)
    with open(path("learning_python.txt"), encoding="utf-8") as f:
        lines = [line.rstrip().replace("Python", language) for line in f if line.strip()]
    true_lines, false_lines = [], []
    for i, line in enumerate(lines):
        print(line)
        if answers is not None:
            ans = answers[i] if i < len(answers) else "т"
        else:
            ans = input("Це твердження актуальне для мови? (т/н): ").strip().lower()
        (true_lines if ans in ("т", "y", "так", "yes", "1") else false_lines).append(line)
    with open(os.path.join(out_dir, f"learning_{language}.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(true_lines) + "\n")
    with open(os.path.join(out_dir, f"false_{language}.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(false_lines) + "\n")
    print(f"Істинних: {len(true_lines)}, хибних: {len(false_lines)}. Файли в {out_dir}")


# ---------- Завдання 5 ----------
def task5(names=None):
    """Гостьова книга з часом створення, часом останньої зміни та часом
    кожного запису."""
    fname = path("guest_book.txt")
    entries = []
    created = now()
    if os.path.exists(fname):
        with open(fname, encoding="utf-8") as f:
            for line in f:
                if line.startswith("Створено:"):
                    created = line.split(":", 1)[1].strip()
                elif line.startswith("["):
                    entries.append(line.rstrip("\n"))
    if names is None:
        names = []
        while True:
            name = input("Ваше ім'я (Enter - завершити): ").strip()
            if not name:
                break
            names.append(name)
    for name in names:
        greeting = f"Вітаємо, {name}! Дякуємо за відвідування."
        print(greeting)
        entries.append(f"[{now()}] {greeting}")
    with open(fname, "w", encoding="utf-8") as f:
        f.write(f"Створено: {created}\n")
        f.write(f"Остання зміна: {now()}\n")
        f.write("-" * 40 + "\n")
        f.write("\n".join(entries) + ("\n" if entries else ""))


# ---------- Завдання 6 ----------
def task6(search_words=("python", "language", "data")):
    """Частотний аналіз літер і слів у статті python_article.txt."""
    fname = path("python_article.txt")
    log = path("frequency_report.txt")
    created = now()
    t0 = time.perf_counter()
    with open(fname, encoding="utf-8") as f:
        text = f.read().lower()
    words = re.findall(r"[a-z']+", text)
    letters = Counter(ch for ch in text if "a" <= ch <= "z")
    word_freq = Counter(words)
    t_analysis = time.perf_counter() - t0

    lines = [f"Звіт створено: {created}",
             f"Файл: python_article.txt, слів: {len(words)}",
             f"Час аналізу: {t_analysis:.6f} с", "",
             "Частота літер:"]
    lines += [f"  {ch}: {cnt}" for ch, cnt in sorted(letters.items())]
    lines += ["", "20 найчастіших слів:"]
    lines += [f"  {w}: {c}" for w, c in word_freq.most_common(20)]
    lines += ["", "Результати пошуку:"]
    for w in search_words:
        t1 = time.perf_counter()
        cnt = word_freq.get(w.lower(), 0)
        dt = time.perf_counter() - t1
        lines.append(f"  [{now()}] '{w}': {cnt} разів (пошук {dt:.7f} с)")
    lines.append(f"\nОстання зміна звіту: {now()}")
    report = "\n".join(lines)
    print(report)
    with open(log, "w", encoding="utf-8") as f:
        f.write(report + "\n")


# ---------- Завдання 7 ----------
def parse_minutes(s):
    """'12 хв 30 сек' -> 12.5 хвилини."""
    m = re.search(r"(\d+)\s*хв", s)
    sec = re.search(r"(\d+)\s*сек", s)
    return (int(m.group(1)) if m else 0) + (int(sec.group(1)) if sec else 0) / 60


def task7():
    """Статистика за файлом marks.csv."""
    with open(path("marks.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    q_cols = [c for c in rows[0] if c.startswith("Q.")]
    grade_col = next(c for c in rows[0] if c.startswith("Оцінка"))
    print("Кількість студентів, що проходили тестування:", len(rows))

    # Скільки студентів отримали кожну оцінку
    grades = Counter(float(r[grade_col]) for r in rows)
    print("\nОцінка -> кількість студентів:")
    for g in sorted(grades):
        print(f"  {g:6.2f}: {grades[g]}")

    # Середня оцінка залежно від часу виконання (крок 1 хв)
    by_minute = defaultdict(list)
    for r in rows:
        by_minute[int(parse_minutes(r["Витрачений час"]))].append(float(r[grade_col]))
    print("\nЧас виконання (хв) -> середня оцінка:")
    for m in sorted(by_minute):
        vals = by_minute[m]
        print(f"  {m:2d} хв: {sum(vals) / len(vals):6.2f} ({len(vals)} студ.)")

    # Статистика по питаннях + 5 найкращих оцінка/час
    lines = ["Статистика правильних відповідей по питаннях:"]
    for q in q_cols:
        mx = float(q.split("/")[1])
        correct = sum(1 for r in rows if float(r[q]) == mx)
        pct = correct * 100 / len(rows)
        lines.append(f"  {q.split('/')[0].strip()}: правильних {pct:.1f}%, "
                     f"неправильних {100 - pct:.1f}%")
    ratio = sorted(rows, key=lambda r: float(r[grade_col]) /
                   parse_minutes(r["Витрачений час"]), reverse=True)[:5]
    lines.append("\n5 найкращих результатів (оцінка / час):")
    for r in ratio:
        t = parse_minutes(r["Витрачений час"])
        first_name = r[list(r)[2]]          # колонка "Ім'я"
        lines.append(f"  {r['Прізвище']} {first_name}: "
                     f"{r[grade_col]} балів за {t:.2f} хв -> "
                     f"{float(r[grade_col]) / t:.2f} бал/хв")
    report = "\n".join(lines)
    print("\n" + report)
    with open(path("marks_stats.txt"), "w", encoding="utf-8") as f:
        f.write(report + "\n")


if __name__ == "__main__":
    num = sys.argv[1] if len(sys.argv) > 1 else input("Номер завдання (1-7): ")
    {"1": task1, "2": lambda: task2(sys.argv[2:]), "3": task3, "4": task4,
     "5": task5, "6": task6, "7": task7}[num]()
