# Student: Michael Bobbitt
# Course: Software Engineering I
# Term: Fall 2026

import unittest

from calculator import add
from calculator import subtract
from calculator import multiply
from calculator import divide


class TestCalculator(unittest.TestCase):

    # Test 1: Addition
    def test_add(self):

        # Arrange
        a = 10
        b = 5
        expected = 15

        # Act
        actual = add(a, b)

        # Assert
        self.assertEqual(actual, expected)

    # Test 2: Subtraction
    def test_subtract(self):

        # Arrange
        a = 10
        b = 5
        expected = 5

        # Act
        actual = subtract(a, b)

        # Assert
        self.assertEqual(actual, expected)

    # Test 3: Multiplication
    def test_multiply(self):

        # Arrange
        a = 10
        b = 5
        expected = 50

        # Act
        actual = multiply(a, b)

        # Assert
        self.assertEqual(actual, expected)

    # Test 4: Division
    def test_divide(self):

        # Arrange
        a = 10
        b = 5
        expected = 2

        # Act
        actual = divide(a, b)

        # Assert
        self.assertEqual(actual, expected)

    # Test 5: Division by zero
    def test_divide_by_zero(self):

        with self.assertRaises(ValueError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)