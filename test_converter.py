
import unittest
from converter import convert_temperature


class TestConverter(unittest.TestCase):

    def test_temperature(self):
        self.assertAlmostEqual(
            convert_temperature(100, "C", "F"), 212
        )

    def test_zero_kelvin(self):
        self.assertAlmostEqual(
            convert_temperature(0, "K", "C"), -273.15
        )

    def test_negative_kelvin(self):
        with self.assertRaises(ValueError):
            convert_temperature(-1, "K", "C")


if __name__ == "__main__":
    unittest.main()
