"""Завдання 5. Клас Buffer — суми послідовних п'ятірок чисел."""


class Buffer:
    def __init__(self):
        self._items = []            # зберігаємо не більше 4 елементів

    def add(self, *a):
        """Додати наступну частину послідовності; друкувати суму
        кожної повної п'ятірки та видаляти її з буфера."""
        sums = []
        for x in a:
            self._items.append(x)
            if len(self._items) == 5:
                s = sum(self._items)
                print(s)
                sums.append(s)
                self._items.clear()
        return sums

    def get_current_part(self):
        """Поточні збережені елементи в порядку додавання."""
        return list(self._items)


if __name__ == "__main__":
    buf = Buffer()
    buf.add(1, 2, 3)
    print(buf.get_current_part())        # [1, 2, 3]
    buf.add(4, 5, 6)                     # друкує 15
    print(buf.get_current_part())        # [6]
    buf.add(7, 8, 9, 10)                 # друкує 40
    print(buf.get_current_part())        # []
    buf.add(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)   # друкує 5, 5
    print(buf.get_current_part())        # [1]
