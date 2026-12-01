import unittest

from calculator import calculate


class TestCalculator(unittest.TestCase):

    # Addition tests
    def test_addition_positive_numbers(self):
        self.assertEqual(calculate(5, 3, "+"), 8)

    def test_addition_negative_numbers(self):
        self.assertEqual(calculate(-5, -3, "+"), -8)

    def test_addition_positive_and_negative(self):
        self.assertEqual(calculate(-5, 3, "+"), -2)

    def test_addition_with_zero(self):
        self.assertEqual(calculate(5, 0, "+"), 5)

    def test_addition_decimal_numbers(self):
        self.assertAlmostEqual(calculate(1.5, 2.5, "+"), 4.0)

    def test_addition_large_numbers(self):
        self.assertEqual(calculate(1_000_000, 2_000_000, "+"), 3_000_000)

    def test_addition_is_commutative(self):
        self.assertEqual(calculate(7, 2, "+"), calculate(2, 7, "+"))

    def test_addition_int_and_float(self):
        self.assertAlmostEqual(calculate(2, 0.5, "+"), 2.5)

    # Invalid operations and inputs "Negative Testing"
    def test_unsupported_operation_raises_error(self):
        with self.assertRaises(ValueError):
            calculate(5, 2, "-")

    def test_empty_operation_raises_error(self):
        with self.assertRaises(ValueError):
            calculate(5, 2, "")

    def test_string_operand_raises_error(self):
        with self.assertRaises(TypeError):
            calculate("5", 2, "+")

    def test_none_operand_raises_error(self):
        with self.assertRaises(TypeError):
            calculate(None, 2, "+")

    def test_boolean_operand_raises_error(self):
        with self.assertRaises(TypeError):
            calculate(True, 2, "+")


if __name__ == "__main__":
    unittest.main()
