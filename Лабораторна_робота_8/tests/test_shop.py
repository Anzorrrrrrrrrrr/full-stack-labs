"""Unit-тести для класів Shop і Discount (завдання 8 з ЛР №8)."""
import io
import os
import sys
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from shop import Shop, Discount  # noqa: E402


class TestShop(unittest.TestCase):
    def setUp(self):
        self.store = Shop("Rozetka", "електроніка")

    def test_attributes(self):
        self.assertEqual(self.store.shop_name, "Rozetka")
        self.assertEqual(self.store.store_type, "електроніка")

    def test_default_number_of_units(self):
        self.assertEqual(self.store.number_of_units, 0)

    def test_describe_shop_output(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            result = self.store.describe_shop()
        self.assertIn("Rozetka", buf.getvalue())
        self.assertIn("електроніка", result)

    def test_open_shop_output(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.store.open_shop()
        self.assertIn("відкритий", buf.getvalue())

    def test_three_instances_are_independent(self):
        shops = [Shop("A", "x"), Shop("B", "y"), Shop("C", "z")]
        shops[0].set_number_of_units(5)
        self.assertEqual([s.number_of_units for s in shops], [5, 0, 0])

    def test_change_number_of_units_directly(self):
        self.store.number_of_units = 120
        self.assertEqual(self.store.number_of_units, 120)

    def test_set_number_of_units(self):
        self.store.set_number_of_units(150)
        self.assertEqual(self.store.number_of_units, 150)

    def test_set_negative_units_raises(self):
        with self.assertRaises(ValueError):
            self.store.set_number_of_units(-1)

    def test_increment_number_of_units(self):
        self.store.set_number_of_units(10)
        self.store.increment_number_of_units(5)
        self.assertEqual(self.store.number_of_units, 15)

    def test_increment_negative_raises(self):
        with self.assertRaises(ValueError):
            self.store.increment_number_of_units(-3)


class TestDiscount(unittest.TestCase):
    def test_is_subclass(self):
        self.assertTrue(issubclass(Discount, Shop))

    def test_discount_products(self):
        d = Discount("Allo", "смартфони", ["iPhone", "Pixel"])
        buf = io.StringIO()
        with redirect_stdout(buf):
            products = d.get_discounts_ptoducts()
        self.assertEqual(products, ["iPhone", "Pixel"])
        self.assertIn("Pixel", buf.getvalue())

    def test_empty_discount_list_not_shared(self):
        # помилка, яку виявили тести: спільний список за замовчуванням
        a, b = Discount("A", "x"), Discount("B", "y")
        a.discount_products.append("товар")
        self.assertEqual(b.discount_products, [])

    def test_inherited_methods(self):
        d = Discount("Allo", "смартфони")
        d.increment_number_of_units(3)
        self.assertEqual(d.number_of_units, 3)


class TestImport(unittest.TestCase):
    def test_import_module(self):
        import shop
        all_store = shop.Shop("Prom.ua", "маркетплейс")
        with redirect_stdout(io.StringIO()):
            self.assertIn("Prom.ua", all_store.open_shop())


if __name__ == "__main__":
    unittest.main()
