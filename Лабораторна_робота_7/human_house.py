"""Завдання 2. Класи Human, House, SmallHouse."""


class House:
    def __init__(self, area=100, price=50000):
        self._area = area
        self._price = price

    def final_price(self, discount):
        """Ціна з урахуванням знижки (у відсотках)."""
        return self._price * (100 - discount) / 100

    def __str__(self):
        return f"{type(self).__name__}({self._area} м2, ${self._price})"


class SmallHouse(House):
    def __init__(self, price=20000):
        super().__init__(40, price)       # площа завжди 40 м2


class Human:
    default_name = "Без імені"
    default_age = 18

    def __init__(self, name=default_name, age=default_age, money=0, house=None):
        self.name = name
        self.age = age
        self.__money = money
        self.__house = house

    def info(self):
        print(f"Ім'я: {self.name}, вік: {self.age}, будинок: {self.__house}, "
              f"гроші: {self.__money}")

    @staticmethod
    def default_info():
        print(f"default_name = {Human.default_name}, default_age = {Human.default_age}")

    def __make_deal(self, house, price):
        """Технічна реалізація покупки."""
        self.__money -= price
        self.__house = house

    def earn_money(self, amount):
        self.__money += amount

    def buy_house(self, house, discount=10):
        price = house.final_price(discount)
        if self.__money < price:
            print(f"Попередження: у {self.name} недостатньо грошей "
                  f"({self.__money} < {price})")
            return False
        self.__make_deal(house, price)
        print(f"{self.name} купив(ла) {house} за {price}")
        return True


if __name__ == "__main__":
    Human.default_info()
    h = Human("Олег", 30, 5000)
    h.info()
    small = SmallHouse()
    h.buy_house(small)
    h.earn_money(20000)
    h.buy_house(small)
    h.info()
