"""
Лабораторна робота №2 (Частина 2). Розгалуження та цикли.
Кожне завдання оформлено окремою функцією; запуск — через меню.
"""
import math


def task1():
    """Три цілих числа: вибрати ті, що належать інтервалу [1, 3]."""
    nums = [int(input(f"Число {i + 1}: ")) for i in range(3)]
    inside = [n for n in nums if 1 <= n <= 3]
    print("Належать [1,3]:", inside if inside else "немає")


def task2():
    """Кількість днів у році з урахуванням високосних років."""
    year = int(input("Рік: "))
    leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    print("Днів у році:", 366 if leap else 365)


def task3():
    """Вартість покупки зі знижкою: >500 грн — 3%, >1000 грн — 5%."""
    total = float(input("Сума покупки, грн: "))
    if total > 1000:
        discount = 5
    elif total > 500:
        discount = 3
    else:
        discount = 0
    print(f"Знижка {discount}%, до сплати: {total * (1 - discount / 100):.2f} грн")


def task4():
    """Косинус мінімального з 4 чисел."""
    nums = [float(input(f"Число {i + 1}: ")) for i in range(4)]
    m = min(nums)
    print(f"min = {m}, cos(min) = {math.cos(m):.4f}")


def task5():
    """Синус максимального з 3 чисел."""
    nums = [float(input(f"Число {i + 1}: ")) for i in range(3)]
    m = max(nums)
    print(f"max = {m}, sin(max) = {math.sin(m):.4f}")


def task6():
    """Площа рівнобедреного трикутника; якщо парна — ділимо на 2."""
    a = float(input("Бічна сторона a: "))
    b = float(input("Основа b: "))
    if 2 * a <= b:
        print("Трикутник з такими сторонами не існує")
        return
    h = math.sqrt(a ** 2 - (b / 2) ** 2)   # висота до основи
    s = b * h / 2
    print(f"Площа: {s:.4f}")
    if s == int(s) and int(s) % 2 == 0:
        print("Площа / 2 =", s / 2)
    else:
        print("Не можу ділити на 2!")


def task7():
    """Назва місяця англійською за номером 1-12."""
    months = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"]
    n = int(input("Номер місяця (1-12): "))
    print(months[n - 1] if 1 <= n <= 12 else "Невірний номер місяця")


def task8():
    """Кількість додатних чисел серед трьох."""
    nums = [float(input(f"Число {i + 1}: ")) for i in range(3)]
    count = 0
    for n in nums:
        if n > 0:
            count += 1
    print("Додатних чисел:", count)


def read_a_b():
    a = int(input("A: "))
    b = int(input("B (A < B): "))
    return a, b


def task9():
    """Сума цілих чисел від A до B (for)."""
    a, b = read_a_b()
    s = 0
    for i in range(a, b + 1):
        s += i
    print("Сума:", s)


def task10():
    """Сума квадратів цілих чисел від A до B (for)."""
    a, b = read_a_b()
    s = 0
    for i in range(a, b + 1):
        s += i ** 2
    print("Сума квадратів:", s)


def task11():
    """Середнє арифметичне цілих чисел від a до 200 (for)."""
    a = int(input("a (a <= 200): "))
    s, cnt = 0, 0
    for i in range(a, 201):
        s += i
        cnt += 1
    print("Середнє арифметичне:", s / cnt if cnt else "немає чисел")


def task12():
    """Сума цілих чисел від a до b (while)."""
    a = int(input("a: "))
    b = int(input("b (b >= a): "))
    s, i = 0, a
    while i <= b:
        s += i
        i += 1
    print("Сума:", s)


def task13():
    """Сума квадратів цілих чисел від a до 50 (for)."""
    a = int(input("a (0 <= a <= 50): "))
    s = 0
    for i in range(a, 51):
        s += i * i
    print("Сума квадратів:", s)


def task14():
    """Найменше K, при якому 5^K > N (while)."""
    n = int(input("N (> 1): "))
    k = 0
    while 5 ** k <= n:
        k += 1
    print("K =", k)


def task15():
    """Серед чисел 1, 4, 9, 16, ... знайти перше, більше n (for)."""
    n = int(input("n: "))
    for i in range(1, n + 2):
        if i * i > n:
            print("Перше число, більше n:", i * i)
            break


def task16():
    """Серед чисел 1, 5, 10, 17, 26, ... (k^2 + 1, крім першого) перше > n,
    без умовного оператора (while)."""
    n = int(input("n: "))
    # Послідовність: 1 (k=0 -> 0^2+1), далі k^2+1 для k=2,3,4...
    # Згідно з умовою вважаємо члени k^2 + 1, k = 0, 2, 3, 4, ...
    k = 0
    value = 1
    while value <= n:
        k += 1 + (k == 0)      # перехід 0 -> 2 без if (True == 1)
        value = k * k + 1
    print("Перше число, більше n:", value)


TASKS = {i: globals()[f"task{i}"] for i in range(1, 17)}

if __name__ == "__main__":
    while True:
        choice = input("\nНомер завдання (1-16, 0 - вихід): ")
        if choice == "0":
            break
        if choice.isdigit() and int(choice) in TASKS:
            TASKS[int(choice)]()
        else:
            print("Невірний вибір")
