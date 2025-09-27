"""A simple command-line calculator.

This module exposes basic arithmetic operations and can be executed as a
command-line tool. Example usage::

    python calculator.py add 2 3

which will print ``5`` to standard output.
"""

from __future__ import annotations

import argparse
from typing import Callable, Dict


Number = float


def add(a: Number, b: Number) -> Number:
    """Return the sum of *a* and *b*."""

    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the result of subtracting *b* from *a*."""

    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of *a* and *b*."""

    return a * b


def divide(a: Number, b: Number) -> Number:
    """Return the result of dividing *a* by *b*.

    Raises a :class:`ValueError` if *b* is zero to prevent division by zero.
    """

    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


OPERATIONS: Dict[str, Callable[[Number, Number], Number]] = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments for the calculator."""

    parser = argparse.ArgumentParser(description="Perform basic arithmetic operations.")
    parser.add_argument(
        "operation",
        choices=sorted(OPERATIONS.keys()),
        help="The arithmetic operation to perform.",
    )
    parser.add_argument("first", type=float, help="The first number.")
    parser.add_argument("second", type=float, help="The second number.")
    return parser.parse_args()


def main() -> None:
    """Execute the calculator as a command-line program."""

    args = parse_arguments()
    operation = OPERATIONS[args.operation]
    try:
        result = operation(args.first, args.second)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    print(result)


if __name__ == "__main__":
    main()

