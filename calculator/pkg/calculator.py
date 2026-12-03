# calculator/pkg/calculator.py

import math
import re
from collections.abc import Callable

# Optional leading minus, digits with an optional decimal point (".5" and "5."
# allowed), optional exponent. Rejects "nan", "inf", leading "+", underscores.
NUMBER_PATTERN = re.compile(r"-?([0-9]+\.?[0-9]*|\.[0-9]+)([eE][+-]?[0-9]+)?")


class Calculator:
    def __init__(self) -> None:
        self.operators: dict[str, Callable[[float, float], float]] = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }
        self.precedence: dict[str, int] = {
            "+": 1,
            "-": 1,
            "*": 2,
            "/": 2,
        }

    def evaluate(self, expression: str) -> float | None:
        if not expression or expression.isspace():
            return None
        tokens = expression.strip().split()
        return self._evaluate_infix(tokens)

    def _evaluate_infix(self, tokens: list[str]) -> float:
        values: list[float] = []
        operators: list[str] = []

        for token in tokens:
            if token in self.operators:
                while (
                    operators
                    and operators[-1] in self.operators
                    and self.precedence[operators[-1]] >= self.precedence[token]
                ):
                    self._apply_operator(operators, values)
                operators.append(token)
            else:
                if not NUMBER_PATTERN.fullmatch(token):
                    raise ValueError(f"invalid token: {token}")
                value = float(token)
                if not math.isfinite(value):
                    raise ValueError(f"number out of range: {token}")
                values.append(value)

        while operators:
            self._apply_operator(operators, values)

        if len(values) != 1:
            raise ValueError("invalid expression")

        return values[0]

    def _apply_operator(self, operators: list[str], values: list[float]) -> None:
        if not operators:
            return

        operator = operators.pop()
        if len(values) < 2:
            raise ValueError(f"not enough operands for operator {operator}")

        b = values.pop()
        a = values.pop()
        result = self.operators[operator](a, b)
        if not math.isfinite(result):
            raise ValueError("result is not a finite number")
        values.append(result)


if __name__ == "__main__":
    import sys

    calc = Calculator()
    if len(sys.argv) > 1:
        expr = " ".join(sys.argv[1:])
        result = calc.evaluate(expr)
        if result is not None:
            print(result)
    else:
        print("Usage: python calculator.py <expression>")
