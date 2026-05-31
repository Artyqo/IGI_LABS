# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Core series calculation class — ln(1-x).          ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import math
from typing import List, Generator


# ─────────────────────────────────────────────
#  Generator: yields successive terms
# ─────────────────────────────────────────────

def power_series_term_generator(x: float) -> Generator[float, None, None]:
    """
    Generate successive terms of the series for ln(1-x).

    Term formula:  - x**n / n,   n = 1, 2, 3, ...

    Args:
        x: Argument value, |x| < 1.

    Yields:
        float: The next term of the series.
    """
    n = 1
    while True:
        yield - (x ** n) / n
        n += 1


# ─────────────────────────────────────────────
#  SeriesCalculation class
# ─────────────────────────────────────────────

class SeriesCalculation:
    """
    Encapsulates the approximation of ln(1-x) via power series.

    Attributes:
        x (float):          The argument value (|x| < 1).
        eps (float):        The required precision.
        terms (list):       All summed terms.
        sum_series (float): The sum of the series approximation.
        math_value (float): Exact value from math.log(1-x).
        error (float):      Absolute error between series and math values.
        n_terms (int):      Number of terms summed.
    """

    # Static attribute — maximum allowed iterations
    max_iterations: int = 500

    def __init__(self, x: float, eps: float):
        """
        Initialise and perform the series calculation.

        Args:
            x:   Argument value (must satisfy |x| < 1).
            eps: Target precision (> 0).

        Raises:
            ValueError: If |x| >= 1, eps <= 0, or convergence not reached.
        """
        if abs(x) >= 1:
            raise ValueError("Argument 'x' must satisfy |x| < 1.")
        if eps <= 0:
            raise ValueError("Precision 'eps' must be > 0.")

        self._x = x
        self._eps = eps
        self._terms: List[float] = []
        self._sum_series: float = 0.0
        self._math_value: float = 0.0
        self._error: float = 0.0
        self._n_terms: int = 0

        self._calculate()

    # ── Getters and setters (properties) ──────────────────────

    @property
    def x(self) -> float:
        """float: The argument value of the series."""
        return self._x

    @x.setter
    def x(self, value: float):
        """Set a new x and recalculate."""
        if abs(value) >= 1:
            raise ValueError("x must satisfy |x| < 1.")
        self._x = value
        self._calculate()

    @property
    def eps(self) -> float:
        """float: The target precision."""
        return self._eps

    @eps.setter
    def eps(self, value: float):
        """Set a new precision and recalculate."""
        if value <= 0:
            raise ValueError("eps must be > 0.")
        self._eps = value
        self._calculate()

    @property
    def terms(self) -> List[float]:
        """list: All terms summed during the calculation."""
        return self._terms

    @property
    def sum_series(self) -> float:
        """float: The approximated value of ln(1-x)."""
        return self._sum_series

    @property
    def math_value(self) -> float:
        """float: The exact value from math.log(1-x)."""
        return self._math_value

    @property
    def error(self) -> float:
        """float: Absolute error between series and math value."""
        return self._error

    @property
    def n_terms(self) -> int:
        """int: Number of terms used in the sum."""
        return self._n_terms

    # ── Private calculation method ────────────────────────────

    def _calculate(self) -> None:
        """Run the series summation until precision or max iterations is reached."""
        self._terms = []
        self._sum_series = 0.0
        self._math_value = math.log(1 - self._x)

        for n, term in enumerate(power_series_term_generator(self._x), start=1):
            self._terms.append(term)
            self._sum_series += term

            if abs(term) < self._eps:
                self._n_terms = n
                self._error = abs(self._sum_series - self._math_value)
                return

            if n >= self.__class__.max_iterations:
                raise ValueError(
                    f"Maximum iterations ({self.__class__.max_iterations}) "
                    f"reached without achieving precision {self._eps}"
                )

        # Should never reach here because the generator is infinite,
        # but keep for safety.
        self._n_terms = self.__class__.max_iterations
        self._error = abs(self._sum_series - self._math_value)

    # ── Statistical analysis ─────────────────────────────────

    def get_stats(self) -> dict:
        """
        Calculate statistics (mean, median, mode, variance, std deviation)
        over the series terms.

        Returns:
            dict: Keys: 'mean', 'median', 'mode', 'variance', 'std_deviation'.
        """
        # Import here to avoid circular dependency at module level
        from analysis import (
            calculate_mean,
            calculate_median,
            calculate_mode,
            calculate_variance,
            calculate_std_deviation,
        )

        if not self._terms:
            return {}

        return {
            "mean": calculate_mean(self._terms),
            "median": calculate_median(self._terms),
            "mode": calculate_mode(self._terms),
            "variance": calculate_variance(self._terms),
            "std_deviation": calculate_std_deviation(self._terms),
        }

    # ── Generator for producing tabular data ──────────────────

    @classmethod
    def generate_table_data(
        cls, x_values: List[float], eps: float
    ) -> List[dict]:
        """
        Build a list of table rows (dictionaries) for the given x values.

        Each row contains: x, n, F(x), Math F(x), eps.

        Args:
            x_values: List of argument values (each must satisfy |x| < 1).
            eps:      Precision used for every calculation.

        Returns:
            list: List of dicts suitable for tabulate or manual display.
        """
        rows = []
        for x in x_values:
            try:
                calc = cls(x, eps)
            except ValueError:
                continue
            rows.append({
                "x": calc.x,
                "n": calc.n_terms,
                "F(x)": calc.sum_series,
                "Math F(x)": calc.math_value,
                "eps": calc.eps,
            })
        return rows

    # ── Magic methods ────────────────────────────────────────

    def __str__(self) -> str:
        """Return a user-friendly one-line summary."""
        return (
            f"ln(1 - {self._x:.4f}) ≈ {self._sum_series:.6f}  "
            f"(n={self._n_terms}, error={self._error:.2e})"
        )

    def __repr__(self) -> str:
        """Return an unambiguous developer representation."""
        return (
            f"SeriesCalculation(x={self._x!r}, eps={self._eps!r})"
        )