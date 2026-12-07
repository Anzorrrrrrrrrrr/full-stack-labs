"""
Лабораторна робота №7. Класи. Ч. 1.
Клас Person (запис у книзі контактів) та функція modifier(filename).
"""
import csv
import datetime


class Person:
    """Запис у книзі контактів."""

    def __init__(self, surname, first_name, birth_date, nickname=None):
        self.surname = surname            # прізвище (обов'язкове)
        self.first_name = first_name      # ім'я (обов'язкове)
        self.nickname = nickname          # псевдонім (опціональний)
        # birth_date може бути рядком 'YYYY-MM-DD' або об'єктом date
        if isinstance(birth_date, datetime.date):
            self.birth_date = birth_date
        else:
            self.birth_date = self._parse_date(birth_date)

    @staticmethod
    def _parse_date(text):
        """Розбираємо рядок 'YYYY-MM-DD' на рік, місяць, число
        і створюємо об'єкт datetime.date."""
        year, month, day = (int(part) for part in text.strip().split("-"))
        return datetime.date(year, month, day)

    def get_age(self, today=None):
        """Вік у повних роках на дату виклику, повертає рядок, напр. '25'."""
        today = today or datetime.date.today()
        age = today.year - self.birth_date.year
        # якщо день народження цього року ще не настав — віднімаємо рік
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1
        return str(age)

    def get_fullname(self):
        """Повне ім'я: прізвище + ім'я."""
        return f"{self.surname} {self.first_name}"

    def __repr__(self):
        return f"Person({self.get_fullname()!r}, {self.birth_date})"


def modifier(filename):
    """Читає CSV з контактами, створює об'єкти Person і дописує у файл
    графу fullname (після name) та графу age (в кінці)."""
    with open(filename, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = list(reader.fieldnames)
        rows = list(reader)
    if "fullname" in fields:              # файл вже модифікований
        return
    people = [Person(r["surname"], r["name"], r["birth_date"], r.get("nickname") or None)
              for r in rows]
    new_fields = fields[:]
    new_fields.insert(new_fields.index("name") + 1, "fullname")
    new_fields.append("age")
    for row, person in zip(rows, people):
        row["fullname"] = person.get_fullname()
        row["age"] = person.get_age()
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=new_fields)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    p = Person("Коваленко", "Марія", "2002-12-31", "Mari")
    print(p, "| вік:", p.get_age(), "| повне ім'я:", p.get_fullname())
    import os, shutil
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contacts.csv")
    dst = src.replace("contacts.csv", "contacts_modified.csv")
    shutil.copy(src, dst)               # оригінал залишаємо без змін
    modifier(dst)
    print(open(dst, encoding="utf-8").read())
