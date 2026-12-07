"""Завдання 1. Класи Alphabet та EngAlphabet."""
import string


class Alphabet:
    # статичні атрибути для української мови
    UA_LANG = "Ua"
    UA_LETTERS = list("абвгґдеєжзиіїйклмнопрстуфхцчшщьюя")

    def __init__(self, lang=UA_LANG, letters=None):
        self.lang = lang
        self.letters = list(letters) if letters is not None else list(self.UA_LETTERS)

    def print_alphabet(self):
        print(" ".join(self.letters))

    def letters_num(self):
        return len(self.letters)

    def is_ua_lang(self, text):
        """True, якщо всі літери тексту належать українському алфавіту
        (незалежно від регістру; пробіли, цифри та знаки ігноруються)."""
        letters = [ch for ch in text.lower() if ch.isalpha() or ch == "'"]
        return bool(letters) and all(ch in self.UA_LETTERS or ch == "'" for ch in letters)


class EngAlphabet(Alphabet):
    __en_letters_num = 26           # приватний статичний атрибут

    def __init__(self):
        super().__init__("En", string.ascii_uppercase)

    def is_en_letter(self, text):
        """True, якщо рядок складається з літер англійського алфавіту."""
        return bool(text) and all(ch.upper() in self.letters for ch in text if not ch.isspace())

    def letters_num(self):
        return EngAlphabet.__en_letters_num

    @staticmethod
    def example():
        return "The quick brown fox jumps over the lazy dog."


if __name__ == "__main__":
    eng = EngAlphabet()
    eng.print_alphabet()
    print("Кількість букв:", eng.letters_num())
    print("J англійська?", eng.is_en_letter("J"))
    print("Щ англійська?", eng.is_en_letter("Щ"))
    print("Щ українська?", eng.is_ua_lang("Щ"))
    print("Приклад:", EngAlphabet.example())
