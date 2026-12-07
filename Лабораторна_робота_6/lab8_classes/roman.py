"""Завдання 7. Перетворення десяткових чисел у римські та навпаки."""


class DecimalToRoman:
    VALUES = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
              (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
              (5, "V"), (4, "IV"), (1, "I")]

    def convert(self, number):
        if not isinstance(number, int) or not 0 < number < 4000:
            raise ValueError("Число має бути цілим від 1 до 3999")
        result = ""
        for value, symbol in self.VALUES:
            while number >= value:
                result += symbol
                number -= value
        return result


class RomanToDecimal:
    DIGITS = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

    def convert(self, roman):
        roman = roman.upper().strip()
        if not roman or any(ch not in self.DIGITS for ch in roman):
            raise ValueError(f"Некоректне римське число: {roman!r}")
        total = 0
        for i, ch in enumerate(roman):
            value = self.DIGITS[ch]
            # якщо наступна цифра більша — поточну віднімаємо (IV, IX, XC...)
            if i + 1 < len(roman) and self.DIGITS[roman[i + 1]] > value:
                total -= value
            else:
                total += value
        # перевірка канонічності запису (наприклад, 'IIII' некоректне)
        if DecimalToRoman().convert(total) != roman:
            raise ValueError(f"Некоректне римське число: {roman!r}")
        return total


if __name__ == "__main__":
    for n in (4, 9, 14, 40, 90, 400, 1994, 2026, 3999):
        r = DecimalToRoman().convert(n)
        print(n, "->", r, "->", RomanToDecimal().convert(r))
