# calculator/tests.py

import unittest
from pkg.calculator import Calculator


class TestCalculator(unittest.TestCase):
    def setUp(self) -> None:
        self.calculator = Calculator()

    def test_addition(self) -> None:
        result = self.calculator.evaluate("3 + 5")
        self.assertEqual(result, 8)

    def test_subtraction(self) -> None:
        result = self.calculator.evaluate("10 - 4")
        self.assertEqual(result, 6)

    def test_multiplication(self) -> None:
        result = self.calculator.evaluate("3 * 4")
        self.assertEqual(result, 12)

    def test_division(self) -> None:
        result = self.calculator.evaluate("10 / 2")
        self.assertEqual(result, 5)

    def test_nested_expression(self) -> None:
        result = self.calculator.evaluate("3 * 4 + 5")
        self.assertEqual(result, 17)

    def test_complex_expression(self) -> None:
        result = self.calculator.evaluate("2 * 3 - 8 / 2 + 5")
        self.assertEqual(result, 7)

    def test_left_associative_subtraction(self) -> None:
        result = self.calculator.evaluate("10 - 4 - 3")
        self.assertEqual(result, 3)

    def test_left_associative_division(self) -> None:
        result = self.calculator.evaluate("8 / 2 / 2")
        self.assertEqual(result, 2)

    def test_missing_operator(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid expression"):
            self.calculator.evaluate("3 5")

    def test_division_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            self.calculator.evaluate("10 / 0")

    def test_zero_divided_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            self.calculator.evaluate("0 / 0")

    def test_rejects_nan_and_inf(self) -> None:
        for expression in ["nan + 1", "inf - inf", "INF * 2", "-inf + 1", "Infinity + 1"]:
            with self.subTest(expression=expression):
                with self.assertRaisesRegex(ValueError, "invalid token"):
                    self.calculator.evaluate(expression)

    def test_overflowing_result(self) -> None:
        with self.assertRaisesRegex(ValueError, "result is not a finite number"):
            self.calculator.evaluate("1e308 * 10")

    def test_number_out_of_range(self) -> None:
        with self.assertRaisesRegex(ValueError, "number out of range"):
            self.calculator.evaluate("1e400 + 1")

    def test_accepted_number_formats(self) -> None:
        cases = {
            "1e3 + 1": 1001,
            "1E3 + 1": 1001,
            "1e-3 * 1000": 1,
            "1.5e+2 + 0": 150,
            ".5 + .5": 1,
            "5. + 5.": 10,
            "-3 + 5": 2,
            "-.5 * 2": -1,
        }
        for expression, expected in cases.items():
            with self.subTest(expression=expression):
                self.assertAlmostEqual(self.calculator.evaluate(expression), expected)

    def test_rejected_number_formats(self) -> None:
        for expression in ["+3 + 1", "1_000 + 1", ". + 1", "1e + 1", "- 3 + 1x"]:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    self.calculator.evaluate(expression)

    def test_empty_expression(self) -> None:
        result = self.calculator.evaluate("")
        self.assertIsNone(result)

    def test_invalid_operator(self) -> None:
        with self.assertRaises(ValueError):
            self.calculator.evaluate("$ 3 5")

    def test_not_enough_operands(self) -> None:
        with self.assertRaises(ValueError):
            self.calculator.evaluate("+ 3")


if __name__ == "__main__":
    unittest.main()
