# ╔═════════════════════════════════════════════════════════╗
# ║  Module: Generators                                     ║
# ║  LR3: Standard Types, collections, functions, modules.  ║
# ║  Version: 1.0                                           ║
# ║  Developer: Borisov A.V.                                ║
# ║  Date: 2026-04-08                                       ║
# ╚═════════════════════════════════════════════════════════╝

from typing import Generator


def sequence_number_generator(n: int) -> Generator[int, None, None]:
    """
    Generator that yields numbers from 0 to n-1.

    Args:
        n: Upper bound (exclusive)

    Yields:
        int: Next number in sequence
    """
    for i in range(n):
        yield i


def random_integer_generator(size: int, min_val: int = 1, max_val: int = 1000) -> Generator[int, None, None]:
    """
    Generator that yields random integers.

    Args:
        size: Number of values to generate
        min_val: Minimum value (inclusive)
        max_val: Maximum value (inclusive)

    Yields:
        int: Next random integer
    """
    import random
    for _ in range(size):
        yield random.randint(min_val, max_val)


def random_float_generator(size: int, min_val: float = -10.0, max_val: float = 10.0) -> Generator[float, None, None]:
    """
    Generator that yields random float numbers.

    Args:
        size: Number of values to generate
        min_val: Minimum value (inclusive)
        max_val: Maximum value (inclusive)

    Yields:
        float: Next random float
    """
    import random
    for _ in range(size):
        yield round(random.uniform(min_val, max_val), 2)


def power_series_term_generator(x: float, max_terms: int = 500) -> Generator[float, None, None]:
    """
    Generator that yields terms of the series for ln(1-x).
    Series: ln(1-x) = -x - x^2/2 - x^3/3 - ... - x^n/n

    Args:
        x: Argument of the function (-1 < x < 1)
        max_terms: Maximum number of terms to generate

    Yields:
        float: Next term of the series
    """
    for n in range(1, max_terms + 1):
        yield -(x ** n) / n