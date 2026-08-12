import unittest

from converter import (
    km_to_miles,
    miles_to_km,
    kg_to_pounds,
    pounds_to_kg,
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    rupees_to_dollars,
    dollars_to_rupees,
)


class TestConverter(unittest.TestCase):

    def test_km_to_miles(self):
        self.assertAlmostEqual(km_to_miles(10), 6.21, places=2)

    def test_miles_to_km(self):
        self.assertAlmostEqual(miles_to_km(10), 16.09, places=2)

    def test_kg_to_pounds(self):
        self.assertAlmostEqual(kg_to_pounds(10), 22.05, places=2)

    def test_pounds_to_kg(self):
        self.assertAlmostEqual(pounds_to_kg(10), 4.54, places=2)

    def test_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_fahrenheit_to_celsius(self):
        self.assertEqual(fahrenheit_to_celsius(32), 0)

    def test_rupees_to_dollars(self):
        self.assertAlmostEqual(rupees_to_dollars(830), 10.0, places=2)

    def test_dollars_to_rupees(self):
        self.assertEqual(dollars_to_rupees(10), 830)

    def test_zero_kilometers(self):
        self.assertEqual(km_to_miles(0), 0)

    def test_negative_kilometers_raises(self):
        with self.assertRaises(ValueError):
            km_to_miles(-5)

    def test_negative_kilograms_raises(self):
        with self.assertRaises(ValueError):
            kg_to_pounds(-5)

    def test_negative_rupees_raises(self):
        with self.assertRaises(ValueError):
            rupees_to_dollars(-100)


if __name__ == "__main__":
    unittest.main()
