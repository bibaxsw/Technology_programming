"""Минимум 5 проверок для варианта 10."""
import unittest
from lab13 import Warehouse

class TestWarehouse(unittest.TestCase):
    def setUp(self):
        self.w = Warehouse()
        self.w.add_product("A1", "Мышь", 10, 1000)

    def test_1_normal_receipt(self):
        self.w.receive("A1", 5)
        self.assertEqual(self.w.products["A1"]["quantity"], 15)

    def test_2_normal_sale(self):
        self.w.sell("A1", 3)
        self.assertEqual(self.w.products["A1"]["quantity"], 7)

    def test_3_sale_more_than_stock(self):
        with self.assertRaises(ValueError):
            self.w.sell("A1", 11)

    def test_4_missing_article(self):
        with self.assertRaises(KeyError):
            self.w.receive("NOPE", 1)

    def test_5_zero_quantity(self):
        with self.assertRaises(ValueError):
            self.w.sell("A1", 0)

    def test_6_inventory_value(self):
        self.assertEqual(self.w.inventory_value(), 10000)

if __name__ == "__main__":
    unittest.main()
