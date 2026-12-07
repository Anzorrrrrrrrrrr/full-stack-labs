"""
Лабораторна робота №3. Рядки.
Кожне завдання — окрема функція, що приймає текст і повертає результат.
Демонстрація запускається в кінці файлу (можна ввести власний текст).
"""
import re

VOWELS = set("aeiou")


def words_of(text):
    """Повертає список слів тексту (лише літери/цифри/апостроф)."""
    return re.findall(r"[\w']+", text)


# Завдання 1. Кількість слів, що починаються з заданої літери (без регістру)
def count_words_starting_with(text, letter):
    letter = letter.lower()
    return sum(1 for w in words_of(text) if w.lower().startswith(letter))


# Завдання 2. Замінити ':' на '%' і порахувати кількість замін
def replace_colons(text):
    return text.replace(":", "%"), text.count(":")


# Завдання 3. Видалити крапки і порахувати кількість видалених
def remove_dots(text):
    return text.replace(".", ""), text.count(".")


# Завдання 4. Замінити 'а' на 'о', порахувати заміни та довжину рядка
def replace_a_with_o(text):
    count = text.count("а") + text.count("a")          # кирилична і латинська
    new = text.replace("а", "о").replace("a", "o")
    return new, count, len(text)


# Завдання 5. Великі літери -> малі
def to_lower(text):
    return text.lower()


# Завдання 6. Видалити всі літери 'о' і порахувати їх кількість
def remove_o(text):
    count = text.count("о") + text.count("o")
    return text.replace("о", "").replace("o", ""), count


# Завдання 7. Замінити '*' всі 'п' серед перших n/2 символів
def star_p_first_half(text):
    half = len(text) // 2
    return text[:half].replace("п", "*").replace("П", "*") + text[half:]


# Завдання 8. Скільки разів зустрічається задане слово
def count_word(text, word):
    word = word.lower()
    return sum(1 for w in words_of(text) if w.lower() == word)


# Завдання 9. Кожне слово з великої літери
def capitalize_words(text):
    return re.sub(r"[A-Za-z']+", lambda m: m.group(0).capitalize(), text)


# Завдання 10. Слова, що починаються на N та закінчуються на P
def words_n_p(text, n_letter, p_letter):
    ws = words_of(text)
    start = [w for w in ws if w.lower().startswith(n_letter.lower())]
    end = [w for w in ws if w.lower().endswith(p_letter.lower())]
    return start, end


# Завдання 11. Кількість голосних (нечутливо до регістру)
def count_vowels(text):
    return sum(1 for ch in text.lower() if ch in VOWELS)


# Завдання 12. Кількість приголосних (нечутливо до регістру)
def count_consonants(text):
    return sum(1 for ch in text.lower() if "a" <= ch <= "z" and ch not in VOWELS)


# Завдання 13. Імена та власні назви всередині речень (слова з великої
# літери, які не стоять на початку речення)
def proper_names(text):
    result = []
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        ws = re.findall(r"[A-Za-z']+", sentence)
        result += [w for w in ws[1:] if w[0].isupper()]
    return result


if __name__ == "__main__":
    ua = input("Введіть український текст (Enter — приклад): ") or \
        "Python: це мова. Програмування на Python просте: пишемо, запускаємо. " \
        "Папуга Петро любить пиріжки."
    en = input("Введіть англійський текст (Enter — приклад): ") or \
        "Python was created by Guido van Rossum. Many people in Ukraine and " \
        "Poland use Python every day. Numpy and pandas help to keep top speed."

    print("1:", count_words_starting_with(ua, input("Літера для пошуку: ") or "п"))
    print("2:", replace_colons(ua))
    print("3:", remove_dots(ua))
    print("4:", replace_a_with_o(ua))
    print("5:", to_lower(ua))
    print("6:", remove_o(ua))
    print("7:", star_p_first_half(ua))
    print("8:", count_word(ua, input("Слово для підрахунку: ") or "python"))
    print("9:", capitalize_words(en))
    n = input("Літера N (початок слова): ") or "p"
    p = input("Літера P (кінець слова): ") or "d"
    print("10:", words_n_p(en, n, p))
    print("11: голосних =", count_vowels(en))
    print("12: приголосних =", count_consonants(en))
    print("13:", proper_names(en))
