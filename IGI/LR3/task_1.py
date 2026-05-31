# ╔════════════════════════════════════════════════════════════╗
# ║  Program: Calculate ln(1-x) using power series expansion.  ║
# ║  LR3: Standard Types, collections, functions, modules.     ║
# ║  Version: 1.0                                              ║
# ║  Developer: Borisov A.V.                                   ║
# ║  Date: 2026-04-08                                          ║
# ╚════════════════════════════════════════════════════════════╝

import math
from tabulate import tabulate
from typing import Tuple

from decorators import input_validator
from generators import power_series_term_generator
from utils import get_float_input, get_yes_no_input


# ----------------------------
# Contains main calculation functions
# ----------------------------

@input_validator(min_val=-1, max_val=1)
def calculate_ln_series(x: float, eps: float) -> Tuple[float, int, float, float, float]:
    """
    Calculate ln(1-x) using power series expansion.

    Args:
        x: Argument of the function (-1 < x < 1)
        eps: Precision of calculation

    Returns:
        Tuple: (result, terms_used, math_result, eps, x)

    Raises:
        ValueError: If maximum iterations (500) reached without convergence
    """
    result = 0.0
    math_result = math.log(1 - x)

    for n, term in enumerate(power_series_term_generator(x), 1):
        result += term
        if abs(term) < eps:
            return (result, n, math_result, eps, x)

    raise ValueError(f"Maximum iterations (500) reached without achieving precision {eps}")


# ----------------------------
# Contains user interface functions
# ----------------------------

def display_results_table(results: Tuple[float, int, float, float, float]) -> None:
    """
    Display results in a formatted table using tabulate.

    Args:
        results: Tuple containing (result, terms_used, math_result, eps, x)
    """
    result, n, math_result, eps, x = results

    table_data = [
        [f"{x:.6f}", f"{n:9d}", f"{result:9.6f}", f"{math_result:9.6f}", f"{eps:9.6f}"]
    ]
    headers = ["x", "n", "F(x)", "Math F(x)", "eps"]

    print("\nResults:")
    print(tabulate(table_data, headers=headers, tablefmt="grid"))


# ----------------------------
# Main program
# ----------------------------

def main():
    print("""
╔════════════════════════════════════════════════════════════╗
║  Вычисление ln(1-x) с помощью разложения в степенной ряд.  ║
║  LR3: Standard Types, collections, functions, modules.     ║
║  Version: 1.0                                              ║
║  Developer: Borisov A.V.                                   ║
║  Date: 2026-04-08                                          ║
╚════════════════════════════════════════════════════════════╝
""")

    while True:
        try:
            x = get_float_input("Enter x value (-1 < x < 1): ", -1, 1)
            eps = get_float_input("Enter precision (eps > 0): ", 0)

            results = calculate_ln_series(x, eps)
            display_results_table(results)

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

        if not get_yes_no_input("\nDo you want to calculate another value? (y/n): "):
            break


if __name__ == "__main__":
    main()