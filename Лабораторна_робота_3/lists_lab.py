"""
Лабораторна робота №4. Робота зі списками.
"""
import random


def read_int_list():
    """Зчитує список цілих чисел, введених через пробіл."""
    return [int(x) for x in input("Введіть цілі числа через пробіл: ").split()]


# Завдання 1. Максимальний елемент і список у зворотному порядку
def task1(lst):
    print("Максимальний елемент:", max(lst))
    print("У зворотному порядку:", lst[::-1])


# Завдання 2. Додатні елементи — в другий список, решта — в третій
def task2(lst):
    positive = [x for x in lst if x > 0]
    other = [x for x in lst if x <= 0]
    print("Додатні:", positive)
    print("Решта:", other)
    return positive, other


# Завдання 3. Сума елементів з непарними індексами у списку довжиною 20
def task3():
    lst = [random.randint(-50, 50) for _ in range(20)]
    s = sum(lst[1::2])
    print("Список:", lst)
    print("Сума елементів з непарними індексами:", s)
    return s


# Завдання 4. 30 випадкових чисел, максимум і його номер, непарні за спаданням
def task4():
    lst = [random.randint(-100, 100) for _ in range(30)]
    print("Список:", lst)
    m = max(lst)
    print(f"Максимум {m}, порядковий номер {lst.index(m) + 1}")
    odd = sorted([x for x in lst if x % 2 != 0], reverse=True)
    print("Непарні за спаданням:", odd if odd else "непарних чисел немає")


# Завдання 5. Пари сусідніх від'ємних чисел
def task5():
    lst = [random.randint(-100, 100) for _ in range(30)]
    print("Список:", lst)
    pairs = [(lst[i], lst[i + 1]) for i in range(len(lst) - 1)
             if lst[i] < 0 and lst[i + 1] < 0]
    print("Пари від'ємних сусідів:", pairs if pairs else "немає")


# Завдання 6. Квадрати чисел, менших за максимум, — у порядку зменшення
def task6():
    lst = [random.randint(-20, 20) for _ in range(10)]
    m = max(lst)
    squares = sorted([x ** 2 for x in lst if x < m], reverse=True)
    print("Список:", lst, "| максимум:", m)
    print("Квадрати менших чисел за спаданням:", squares)


def random_mixed(n=30):
    """Список з n випадкових цілих і дробових чисел від -100 до 100."""
    return [random.randint(-100, 100) if random.random() < 0.5
            else round(random.uniform(-100, 100), 2) for _ in range(n)]


# Завдання 7. Мінімальний за модулем елемент і сортування за зростанням
def task7():
    lst = random_mixed()
    print("Список:", lst)
    print("Мінімальний за модулем:", min(lst, key=abs))
    print("За зростанням:", sorted(lst))


# Завдання 8. 10 списків по 3 елементи, сортування за сумою модулів
def task8():
    lst = random_mixed()
    groups = [lst[i:i + 3] for i in range(0, 30, 3)]
    groups.sort(key=lambda g: sum(abs(x) for x in g))
    for g in groups:
        print(g, "-> сума модулів =", round(sum(abs(x) for x in g), 2))


if __name__ == "__main__":
    data = read_int_list()
    print("\n--- Завдання 1 ---"); task1(data)
    print("\n--- Завдання 2 ---"); task2(data)
    print("\n--- Завдання 3 ---"); task3()
    print("\n--- Завдання 4 ---"); task4()
    print("\n--- Завдання 5 ---"); task5()
    print("\n--- Завдання 6 ---"); task6()
    print("\n--- Завдання 7 ---"); task7()
    print("\n--- Завдання 8 ---"); task8()
