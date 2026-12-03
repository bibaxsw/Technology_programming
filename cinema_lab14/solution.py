"""Логика бронирования мест для лабораторной работы №14."""

class Cinema:
    def __init__(self, rows=6, seats_per_row=16):
        if not isinstance(rows, int) or isinstance(rows, bool) or not isinstance(seats_per_row, int) or isinstance(seats_per_row, bool) or rows <= 0 or seats_per_row <= 0:
            raise ValueError("Количество рядов и мест должно быть положительным целым числом")
        self.rows = rows
        self.seats_per_row = seats_per_row
        self.booked = set()

    def book(self, row, seat):
        """Бронирует место. Возвращает True при успехе, иначе вызывает ValueError."""
        if not isinstance(row, str) or len(row) != 1 or not row.isalpha():
            raise ValueError("Некорректный ряд")
        row_index = ord(row.upper()) - ord("A") + 1
        if not 1 <= row_index <= self.rows:
            raise ValueError("Ряд вне диапазона")
        if not isinstance(seat, int) or isinstance(seat, bool) or not 1 <= seat <= self.seats_per_row:
            raise ValueError("Место вне диапазона")
        place = (row.upper(), seat)
        if place in self.booked:
            raise ValueError("Место уже забронировано")
        self.booked.add(place)
        return True

    def is_booked(self, row, seat):
        return (row.upper(), seat) in self.booked
