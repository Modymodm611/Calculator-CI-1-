import unittest

from calculator import add


class TestAddition(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)

    def test_with_zero(self):
        self.assertEqual(add(7, 0), 7)

    def test_decimal_numbers(self):
        self.assertAlmostEqual(add(1.5, 2.5), 4.0)


if __name__ == "__main__":
    unittest.main()
