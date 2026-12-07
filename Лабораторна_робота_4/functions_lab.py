"""
Лабораторна робота №5. Функції.
"""
import math
import random
import time
from functools import wraps


# ---------- Завдання 9. Декоратор для вимірювання часу виконання ----------
def timer(func):
    """Декоратор: вимірює і виводить час виконання функції."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        wrapper.last_time = elapsed
        if not kwargs.get("quiet") and not getattr(wrapper, "silent", False):
            print(f"[timer] {func.__name__}: {elapsed:.6f} с")
        return result
    wrapper.last_time = 0.0
    return wrapper


# ---------- Завдання 1. Площі трьох прямокутників ----------
def rect_area(a, b):
    """Площа прямокутника зі сторонами a і b."""
    return a * b


def task1():
    for i in range(1, 4):
        a = float(input(f"Прямокутник {i}, сторона a: "))
        b = float(input(f"Прямокутник {i}, сторона b: "))
        print(f"Площа прямокутника {i}: {rect_area(a, b)}")


# ---------- Завдання 2. Гіпотенузи двох трикутників ----------
def hypotenuse(a, b):
    """Довжина гіпотенузи за катетами (теорема Піфагора)."""
    return math.sqrt(a ** 2 + b ** 2)


def task2():
    c1 = hypotenuse(float(input("Трикутник 1, катет a: ")), float(input("катет b: ")))
    c2 = hypotenuse(float(input("Трикутник 2, катет a: ")), float(input("катет b: ")))
    print(f"Гіпотенузи: {c1:.3f} і {c2:.3f}")
    if c1 == c2:
        print("Гіпотенузи рівні")
    else:
        print(f"Більша: {max(c1, c2):.3f}, менша: {min(c1, c2):.3f}")


# ---------- Завдання 3. Точки всередині кола ----------
def inside_circle(x, y, a, b, r):
    """True, якщо точка (x, y) лежить всередині кола (x-a)^2+(y-b)^2=r^2."""
    return (x - a) ** 2 + (y - b) ** 2 < r ** 2


def task3():
    a, b, r = map(float, input("Коло: a b R через пробіл: ").split())
    count = 0
    for name in ("P", "F", "L"):
        x, y = map(float, input(f"Точка {name}: x y: ").split())
        count += inside_circle(x, y, a, b, r)
    print("Точок всередині кола:", count)


# ---------- Завдання 4. Площа чотирикутника з прямим кутом між X і Y ----------
def heron(a, b, c):
    """Площа трикутника за формулою Герона."""
    p = (a + b + c) / 2
    val = p * (p - a) * (p - b) * (p - c)
    if val < 0:
        raise ValueError("Трикутник не існує")
    return math.sqrt(val)


def quad_area(x, y, z, t):
    """Діагональ ділить чотирикутник на прямокутний трикутник (X, Y)
    і трикутник (діагональ, Z, T)."""
    d = hypotenuse(x, y)
    return x * y / 2 + heron(d, z, t)


def task4():
    x, y, z, t = map(float, input("X Y Z T через пробіл: ").split())
    print(f"Площа чотирикутника: {quad_area(x, y, z, t):.3f}")


# ---------- Завдання 5. Числа <= n, що діляться на кожне із заданих ----------
def divisible_by_all(n, divisors):
    return [k for k in range(1, n + 1) if all(k % d == 0 for d in divisors)]


def task5():
    n = int(input("n: "))
    divs = [int(x) for x in input("Дільники через пробіл: ").split()]
    print(divisible_by_all(n, divs))


# ---------- Завдання 6. Числа з [M, N] з найбільшою кількістю дільників ----------
@timer
def max_divisors(m, n, quiet=False):
    """Підрахунок дільників «решетом»: для кожного d додаємо 1 до кратних."""
    counts = [0] * (n - m + 1)
    for d in range(1, n + 1):
        start = ((m + d - 1) // d) * d       # перше кратне d, що >= m
        for k in range(start, n + 1, d):
            counts[k - m] += 1
    best = max(counts)
    return [m + i for i, c in enumerate(counts) if c == best], best


# ---------- Завдання 7. Прості числа від 0 до N ----------
@timer
def primes(n, fmt="list", quiet=False):
    """Решето Ератосфена. fmt: 'list' | 'column' | 'count'."""
    if n < 2:
        sieve = []
    else:
        sieve = [True] * (n + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, int(n ** 0.5) + 1):
            if sieve[i]:
                sieve[i * i::i] = [False] * len(range(i * i, n + 1, i))
    result = [i for i, p in enumerate(sieve) if p]
    if fmt == "count":
        return len(result)
    if fmt == "column":
        return "\n".join(map(str, result))
    return result


# ---------- Завдання 8. Вибірка значень від MIN+bottom до MAX-upper ----------
@timer
def select_range(numbers, bottom, upper, quiet=False):
    """Повертає елементи з діапазону [MIN + bottom, MAX - upper]."""
    if not numbers:
        raise ValueError("Список порожній")
    lo, hi = min(numbers) + bottom, max(numbers) - upper
    if lo > hi:
        raise ValueError("Межі виходять за мінімальне/максимальне значення")
    return [x for x in numbers if lo <= x <= hi]


def read_natural(prompt):
    """Зчитує натуральне число з обробкою винятків."""
    while True:
        raw = input(prompt)
        try:
            if "." in raw or "," in raw:
                raise TypeError("Дробові числа не допускаються")
            value = int(raw)
            if value < 0:
                raise ValueError("Число має бути невід'ємним")
            return value
        except TypeError as e:
            print("Помилка:", e)
        except ValueError as e:
            print("Помилка: потрібно ввести ціле невід'ємне число.", e)


def task8():
    length = read_natural("Довжина списку: ")
    numbers = [random.randint(1, 1000) for _ in range(length)]
    print("Список:", numbers)
    bottom = read_natural("bottom: ")
    upper = read_natural("upper: ")
    try:
        print("Результат:", select_range(numbers, bottom, upper))
    except ValueError as e:
        print("Помилка:", e)


# ---------- Завдання 9. Вимір часу для 10**n елементів ----------
def task9(max_n=6):
    print(f"{'n':>2} | {'елементів':>9} | {'дільники, с':>12} | "
          f"{'прості, с':>10} | {'вибірка, с':>10}")
    for n in range(1, max_n + 1):
        size = 10 ** n
        for f in (max_divisors, primes, select_range):
            f.silent = True
        max_divisors(1, size)
        t6 = max_divisors.last_time
        primes(size, "count")
        t7 = primes.last_time
        nums = [random.randint(1, size) for _ in range(size)]
        select_range(nums, 1, 1)
        t8 = select_range.last_time
        print(f"{n:>2} | {size:>9} | {t6:>12.5f} | {t7:>10.5f} | {t8:>10.5f}")
    for f in (max_divisors, primes, select_range):
        f.silent = False


def task6():
    m = read_natural("M: ")
    n = read_natural("N: ")
    nums, cnt = max_divisors(max(1, m), n)
    print(f"Найбільша кількість дільників {cnt}: {nums}")


def task7():
    n = read_natural("N: ")
    fmt = input("Формат (list/column/count): ").strip() or "list"
    print(primes(n, fmt))


TASKS = {1: task1, 2: task2, 3: task3, 4: task4, 5: task5,
         6: task6, 7: task7, 8: task8, 9: task9}

if __name__ == "__main__":
    while True:
        c = input("\nНомер завдання (1-9, 0 - вихід): ")
        if c == "0":
            break
        if c.isdigit() and int(c) in TASKS:
            TASKS[int(c)]()
