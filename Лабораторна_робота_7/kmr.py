"""Завдання 4. Аналіз результатів КМР: KmrCsv, Statistic, Plots, KmrWork
(множинне наслідування / міксини)."""
import csv
import os
import re

import matplotlib
matplotlib.use("Agg")                      # збереження графіків без вікна
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))


def parse_minutes(s):
    """'12 хв 30 сек' -> 12.5"""
    m = re.search(r"(\d+)\s*хв", s)
    sec = re.search(r"(\d+)\s*сек", s)
    return (int(m.group(1)) if m else 0) + (int(sec.group(1)) if sec else 0) / 60


class KmrCsv:
    ref = os.path.join(BASE, "data", "kmr1.csv")    # посилання на CSV
    num = 1                                         # номер КМР

    def set_ref(self, ref):
        self.ref = ref

    def get_ref(self):
        return self.ref

    def set_num(self, num):
        self.num = num

    def read(self):
        """Читає CSV і зберігає рядки у self.rows."""
        with open(self.ref, encoding="utf-8") as f:
            self.rows = list(csv.DictReader(f))
        self.q_cols = [c for c in self.rows[0] if c.startswith("Q.")]
        self.grade_col = next(c for c in self.rows[0] if c.startswith("Оцінка"))
        return self.rows

    def info(self):
        text = f"КМР №{self.num}: виконали {len(self.rows)} студентів"
        print(text)
        return text


class Statistic:
    """Міксин зі статистичними методами (працює з self.rows)."""

    def grade(self, row):
        return float(row[self.grade_col])

    def avg_stat(self):
        """Відсоток правильних відповідей на кожне питання."""
        result = []
        for q in self.q_cols:
            mx = float(q.split("/")[1])
            correct = sum(1 for r in self.rows if float(r[q]) == mx)
            result.append(round(correct * 100 / len(self.rows), 2))
        return tuple(result)

    def marks_stat(self):
        """{оцінка: кількість студентів}"""
        stat = {}
        for r in self.rows:
            g = self.grade(r)
            stat[g] = stat.get(g, 0) + 1
        return dict(sorted(stat.items()))

    def marks_per_time(self):
        """{id студента: середній бал за хвилину}"""
        id_col = list(self.rows[0])[0]
        return {r[id_col]: round(self.grade(r) / parse_minutes(r["Витрачений час"]), 3)
                for r in self.rows}

    def best_marks_per_time(self, bottom_margin=0, top_margin=100):
        """5 найкращих (id, оцінка, бал/хв) для оцінок у [bottom, top]."""
        id_col = list(self.rows[0])[0]
        per_time = self.marks_per_time()
        sel = [(r[id_col], self.grade(r), per_time[r[id_col]]) for r in self.rows
               if bottom_margin <= self.grade(r) <= top_margin]
        return tuple(sorted(sel, key=lambda t: t[2], reverse=True)[:5])

    def avg_time(self):
        return sum(parse_minutes(r["Витрачений час"]) for r in self.rows) / len(self.rows)

    def avg_grade(self):
        return sum(self.grade(r) for r in self.rows) / len(self.rows)


class Plots:
    """Міксин для побудови і збереження гістограм."""
    plot_cat = os.path.join(BASE, "plots")

    def set_cat(self, cat):
        self.plot_cat = cat

    def _save(self, fig, name):
        os.makedirs(self.plot_cat, exist_ok=True)
        p = os.path.join(self.plot_cat, name)
        fig.savefig(p, dpi=100, bbox_inches="tight")
        plt.close(fig)
        print("Збережено графік:", p)
        return p

    def avg_plot(self, avg=None):
        avg = avg if avg is not None else self.avg_stat()
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.bar([f"Q{i}" for i in range(1, len(avg) + 1)], avg, color="#4a90e2")
        ax.set_ylabel("% правильних відповідей")
        ax.set_title(f"КМР №{getattr(self, 'num', '')}: правильні відповіді")
        ax.set_ylim(0, 100)
        return self._save(fig, f"avg_kmr{getattr(self, 'num', '')}.png")

    def marks_plot(self, marks=None):
        marks = marks if marks is not None else self.marks_stat()
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.bar([f"{k:g}" for k in marks], list(marks.values()), color="#2e7d32")
        ax.set_xlabel("Оцінка")
        ax.set_ylabel("Кількість студентів")
        ax.set_title(f"КМР №{getattr(self, 'num', '')}: розподіл оцінок")
        return self._save(fig, f"marks_kmr{getattr(self, 'num', '')}.png")

    def best_marks_plot(self, best=None):
        best = best if best is not None else self.best_marks_per_time()
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.bar([f"id {b[0]}\n({b[1]:g})" for b in best], [b[2] for b in best],
               color="#c62828")
        ax.set_ylabel("Бал / хв")
        ax.set_title("5 найкращих результатів: бал за хвилину")
        return self._save(fig, f"best_kmr{getattr(self, 'num', '')}.png")


class KmrWork(KmrCsv, Statistic, Plots):
    kmrs = {1: os.path.join(BASE, "data", "kmr1.csv"),
            2: os.path.join(BASE, "data", "kmr2.csv")}
    cat = os.path.join(BASE, "results")

    def __init__(self, ref, num):
        self.set_ref(ref)
        self.set_num(num)
        self.set_cat(KmrWork.cat)
        KmrWork.kmrs[num] = ref
        self.read()

    @classmethod
    def compare_csv(cls, num1=1, num2=2):
        """Порівняння статистики двох КМР; результат — на екран і у txt."""
        a, b = cls(cls.kmrs[num1], num1), cls(cls.kmrs[num2], num2)
        lines = [f"{'Показник':<28}{'КМР ' + str(num1):>10}{'КМР ' + str(num2):>10}",
                 f"{'Кількість виконаних':<28}{len(a.rows):>10}{len(b.rows):>10}",
                 f"{'Середній бал':<28}{a.avg_grade():>10.2f}{b.avg_grade():>10.2f}",
                 f"{'Середній час, хв':<28}{a.avg_time():>10.2f}{b.avg_time():>10.2f}"]
        text = "\n".join(lines)
        print(text)
        os.makedirs(cls.cat, exist_ok=True)
        with open(os.path.join(cls.cat, f"compare_kmr{num1}_kmr{num2}.txt"), "w",
                  encoding="utf-8") as f:
            f.write(text + "\n")
        return text

    @classmethod
    def compare_avg_plots(cls, num1=1, num2=2):
        """Дві гістограми відсотків правильних відповідей поруч."""
        a, b = cls(cls.kmrs[num1], num1), cls(cls.kmrs[num2], num2)
        fig, axes = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
        for ax, k in zip(axes, (a, b)):
            avg = k.avg_stat()
            ax.bar([f"Q{i}" for i in range(1, len(avg) + 1)], avg)
            ax.set_title(f"КМР №{k.num}")
            ax.set_ylim(0, 100)
        axes[0].set_ylabel("% правильних відповідей")
        return a._save(fig, f"compare_avg_kmr{num1}_kmr{num2}.png")


if __name__ == "__main__":
    kmr1 = KmrWork(KmrWork.kmrs[1], 1)
    kmr2 = KmrWork(KmrWork.kmrs[2], 2)
    kmr1.info(); kmr2.info()
    print("avg_stat:", kmr2.avg_stat())
    print("marks_stat:", kmr2.marks_stat())
    print("best_marks_per_time(50, 100):", kmr2.best_marks_per_time(50, 100))
    kmr2.avg_plot(kmr2.avg_stat())
    kmr2.marks_plot(kmr2.marks_stat())
    kmr2.best_marks_plot()
    KmrWork.compare_csv()
    KmrWork.compare_avg_plots()
