# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Series calculation, statistics & plotting.         ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import math
import os
import sys
from typing import List, Generator

sys.path.insert(0, os.path.dirname(__file__))

from task_3.analysis import calculate_mean, calculate_median, calculate_mode, calculate_variance, calculate_std_deviation
from task_3.plotter import plot_series_and_function
from task_3.validation import input_float, input_int, confirm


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

    # ── Properties ──────────────────────────────────────────────

    @property
    def x(self) -> float:
        return self._x

    @property
    def eps(self) -> float:
        return self._eps

    @property
    def terms(self) -> List[float]:
        return self._terms

    @property
    def sum_series(self) -> float:
        return self._sum_series

    @property
    def math_value(self) -> float:
        return self._math_value

    @property
    def error(self) -> float:
        return self._error

    @property
    def n_terms(self) -> int:
        return self._n_terms

    # ── Private calculation ─────────────────────────────────────

    def _calculate(self) -> None:
        """Run the series summation until precision or max iterations."""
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
                    f"Max iterations ({self.__class__.max_iterations}) "
                    f"reached without achieving precision {self._eps}"
                )

    # ── Statistical analysis (task 3a) ──────────────────────────

    def get_stats(self) -> dict:
        """
        Calculate statistics over the series terms.

        Returns:
            dict: Keys: 'mean', 'median', 'mode', 'variance', 'std_deviation'.
        """
        if not self._terms:
            return {}

        return {
            "mean": calculate_mean(self._terms),
            "median": calculate_median(self._terms),
            "mode": calculate_mode(self._terms),
            "variance": calculate_variance(self._terms),
            "std_deviation": calculate_std_deviation(self._terms),
        }

    # ── Magic methods ───────────────────────────────────────────

    def __str__(self) -> str:
        return (
            f"ln(1 - {self._x:.4f}) ≈ {self._sum_series:.6f}  "
            f"(n={self._n_terms}, error={self._error:.2e})"
        )


# ─────────────────────────────────────────────
#  Generate plot data for a range of x values
# ─────────────────────────────────────────────

def generate_plot_data(eps: float) -> tuple:
    """
    Generate x, series, and math values for plotting.

    Args:
        eps: Precision used for each calculation.

    Returns:
        tuple: (x_vals, series_vals, math_vals) — three lists.
    """
    x_range = [round(i * 0.2 - 0.9, 2) for i in range(10) if abs(i * 0.2 - 0.9) < 1]

    x_vals, series_vals, math_vals = [], [], []
    for x in x_range:
        try:
            calc = SeriesCalculation(x, eps)
            x_vals.append(x)
            series_vals.append(calc.sum_series)
            math_vals.append(calc.math_value)
        except ValueError:
            continue

    return x_vals, series_vals, math_vals


# ─────────────────────────────────────────────
#  Main entry point
# ─────────────────────────────────────────────

def main() -> None:
    """
    Entry point for Task 3.

    Asks for x and eps, performs series calculation, displays statistics,
    plots the graph and saves it to file.
    """
    print("\n" + "═" * 55)
    print("  📈  ln(1-x) Series Analysis  —  Task 3  (Variant 4)")
    print("═" * 55)

    while True:
        try:
            x = input_float("\n  Enter x value (-1 < x < 1): ")
            while abs(x) >= 1:
                print("  [!] x must satisfy |x| < 1.")
                x = input_float("  Enter x value (-1 < x < 1): ")

            eps = input_float("  Enter precision (eps > 0): ")
            while eps <= 0:
                print("  [!] eps must be > 0.")
                eps = input_float("  Enter precision (eps > 0): ")

            calc = SeriesCalculation(x, eps)
            print(f"\n  [OK] {calc}")

            # Task 3a: statistics
            stats = calc.get_stats()
            print("\n  ── Statistical Analysis ────────────────────────")
            print(f"  Number of terms: {calc.n_terms}")
            print(f"  Mean           : {stats['mean']:.6f}")
            print(f"  Median         : {stats['median']:.6f}")
            mode_str = ", ".join(f"{m:.6f}" for m in stats["mode"][:5])
            if len(stats["mode"]) > 5:
                mode_str += f", ... ({len(stats['mode'])} total)"
            print(f"  Mode(s)        : {mode_str}")
            print(f"  Variance       : {stats['variance']:.6f}")
            print(f"  Std. Deviation : {stats['std_deviation']:.6f}")

            # Task 3b, 3c: plot and save
            x_vals, series_vals, math_vals = generate_plot_data(eps)
            filename = f"task3_plot_eps{eps:.0e}.png"
            plot_series_and_function(
                x_vals, series_vals, math_vals,
                title=f"ln(1-x) Series Approximation (eps={eps})",
                filename=filename,
            )

        except ValueError as exc:
            print(f"  [!] Error: {exc}")
        except KeyboardInterrupt:
            print("\n  [!] Interrupted.")
        except Exception as exc:
            print(f"  [!] Unexpected error: {exc}")

        if not confirm("\n  Calculate another value? (y/n): "):
            print("  Returning to main menu...\n")
            break


if __name__ == "__main__":
    main()