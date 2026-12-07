"""Завдання 2. Клас Coin — монета, яку можна підкидати."""
import random


class Coin:
    def __init__(self):
        self.__sideup = "heads"           # heads - орел, tails - решка

    def toss(self):
        """Випадково визначає, якою стороною впала монета."""
        self.__sideup = random.choice(["heads", "tails"])
        return self.__sideup

    def get_sideup(self):
        return self.__sideup


if __name__ == "__main__":
    coin = Coin()
    n = int(input("Скільки разів підкинути монету? ") or 10)
    for i in range(1, n + 1):
        side = coin.toss()
        print(f"{i}: {'орел' if side == 'heads' else 'решка'} ({side})")
