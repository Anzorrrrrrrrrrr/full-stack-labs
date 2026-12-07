"""Завдання 8. Онлайн-магазин: класи Shop та Discount (модуль)."""


class Shop:
    def __init__(self, shop_name, store_type, number_of_units=0):
        self.shop_name = shop_name
        self.store_type = store_type
        self.number_of_units = number_of_units   # кількість видів товару

    def describe_shop(self):
        text = f"Магазин '{self.shop_name}', тип: {self.store_type}"
        print(text)
        return text

    def open_shop(self):
        text = f"Онлайн-магазин '{self.shop_name}' відкритий!"
        print(text)
        return text

    def set_number_of_units(self, number):
        if number < 0:
            raise ValueError("Кількість видів товару не може бути від'ємною")
        self.number_of_units = number

    def increment_number_of_units(self, number):
        if number < 0:
            raise ValueError("Приріст не може бути від'ємним")
        self.number_of_units += number


class Discount(Shop):
    def __init__(self, shop_name, store_type, discount_products=None):
        super().__init__(shop_name, store_type)
        # список створюється окремо для кожного екземпляра
        self.discount_products = list(discount_products or [])

    def get_discounts_ptoducts(self):
        print("Товари зі знижкою:", ", ".join(self.discount_products) or "немає")
        return self.discount_products


if __name__ == "__main__":
    # a
    store = Shop("Rozetka", "електроніка")
    print(store.shop_name)
    print(store.store_type)
    store.describe_shop()
    store.open_shop()
    # b
    for s in (Shop("Comfy", "техніка"), Shop("Yakaboo", "книги"), Shop("Intertop", "взуття")):
        s.describe_shop()
    # c
    store = Shop("Epicentr", "будівельні товари")
    print("Видів товару:", store.number_of_units)
    store.number_of_units = 120
    print("Видів товару:", store.number_of_units)
    # d
    store.set_number_of_units(150)
    print("Видів товару:", store.number_of_units)
    store.increment_number_of_units(25)
    print("Видів товару:", store.number_of_units)
    # e
    store_discount = Discount("Allo", "смартфони", ["iPhone 15", "Galaxy S24", "Pixel 8"])
    store_discount.get_discounts_ptoducts()
