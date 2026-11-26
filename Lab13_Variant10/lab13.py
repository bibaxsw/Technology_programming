"""Лабораторная работа №13. Вариант 10 — Склад.
Структура: dict[артикул] -> вложенный словарь с названием, количеством и ценой.
"""
import json
from pathlib import Path

class Warehouse:
    def __init__(self):
        self.products = {}
        self.history = []

    def add_product(self, article, name, quantity, price):
        if not article or not name.strip():
            raise ValueError("Артикул и название обязательны")
        if article in self.products:
            raise ValueError("Артикул уже существует")
        if not isinstance(quantity, int) or quantity < 0 or price < 0:
            raise ValueError("Количество и цена должны быть неотрицательными")
        self.products[article] = {
            "name": name.strip(), "quantity": quantity, "price": float(price)
        }
        self.history.append(("Добавление", article, quantity))

    def receive(self, article, quantity):
        if article not in self.products:
            raise KeyError("Товар с таким артикулом не найден")
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Количество поступления должно быть больше нуля")
        self.products[article]["quantity"] += quantity
        self.history.append(("Поступление", article, quantity))

    def sell(self, article, quantity):
        if article not in self.products:
            raise KeyError("Товар с таким артикулом не найден")
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Количество продажи должно быть больше нуля")
        if quantity > self.products[article]["quantity"]:
            raise ValueError("Недостаточно товара на складе")
        self.products[article]["quantity"] -= quantity
        self.history.append(("Продажа", article, quantity))

    def inventory_value(self):
        return sum(p["quantity"] * p["price"] for p in self.products.values())

    def save_json(self, filename="warehouse_data.json"):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump({"products": self.products, "history": self.history},
                      f, ensure_ascii=False, indent=4)

    def load_json(self, filename="warehouse_data.json"):
        data = json.loads(Path(filename).read_text(encoding="utf-8"))
        self.products = data["products"]
        self.history = data.get("history", [])


if __name__ == "__main__":
    warehouse = Warehouse()
    warehouse.add_product("A001", "Беспроводная мышь", 18, 4500)
    warehouse.add_product("A002", "Клавиатура", 12, 8500)
    warehouse.receive("A001", 5)
    warehouse.sell("A002", 5)
    print("Товары:", warehouse.products)
    print("Стоимость запасов:", warehouse.inventory_value(), "тенге")
    warehouse.save_json()
    
