"""Завдання 1. Клас Bank — прості операції з банківським рахунком."""


class Bank:
    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Початковий баланс не може бути від'ємним")
        self.__balance = balance          # приватний атрибут

    def deposit(self, amount):
        """Покласти кошти на рахунок."""
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        """Зняти кошти, якщо їх достатньо."""
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        if amount > self.__balance:
            print(f"Недостатньо коштів: на рахунку {self.__balance}, потрібно {amount}")
            return False
        self.__balance -= amount
        return True

    def get_balance(self):
        """Переглянути рахунок."""
        return self.__balance


if __name__ == "__main__":
    acc = Bank(1000)
    acc.deposit(500)
    print("Баланс:", acc.get_balance())
    acc.withdraw(2000)
    acc.withdraw(300)
    print("Баланс:", acc.get_balance())
