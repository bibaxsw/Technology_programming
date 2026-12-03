import unittest
from solution import Cinema

class CinemaTests(unittest.TestCase):
    def setUp(self):
        self.cinema = Cinema(rows=3, seats_per_row=10)

    def test_book_available_seat(self):
        self.assertTrue(self.cinema.book("A", 2))

    def test_first_seat_boundary(self):
        self.assertTrue(self.cinema.book("A", 1))

    def test_last_seat_boundary(self):
        self.assertTrue(self.cinema.book("C", 10))

    def test_duplicate_booking_is_rejected(self):
        self.cinema.book("B", 5)
        with self.assertRaises(ValueError):
            self.cinema.book("B", 5)

    def test_seat_out_of_range_is_rejected(self):
        with self.assertRaises(ValueError):
            self.cinema.book("A", 11)

    def test_row_out_of_range_is_rejected(self):
        with self.assertRaises(ValueError):
            self.cinema.book("D", 1)

    def test_booking_status(self):
        self.cinema.book("C", 4)
        self.assertTrue(self.cinema.is_booked("C", 4))
        self.assertFalse(self.cinema.is_booked("C", 5))

    def test_invalid_hall_size(self):
        with self.assertRaises(ValueError):
            Cinema(rows=0, seats_per_row=10)

    def test_invalid_seat_type(self):
        with self.assertRaises(ValueError):
            self.cinema.book("A", True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
