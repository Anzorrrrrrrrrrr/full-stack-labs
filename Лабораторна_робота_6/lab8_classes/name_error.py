"""Завдання 6. Клас-виняток на основі ValueError для перевірки довжини імені."""


class NameTooShortError(ValueError):
    def __init__(self, name, min_len=10):
        super().__init__(f"Ім'я '{name}' занадто коротке: {len(name)} < {min_len} символів")
        self.name = name


def check_name(name, min_len=10):
    if len(name) < min_len:
        raise NameTooShortError(name, min_len)


if __name__ == "__main__":
    name = input("Введіть ім'я: ") or "Іван"
    try:
        check_name(name)
    except NameTooShortError as e:
        print("NameTooShortError:", e)
