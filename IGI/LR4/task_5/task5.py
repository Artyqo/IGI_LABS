# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: NumPy matrix analysis — variant 4.                 ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))

from task_5.matrix_ops import MatrixAnalysis
from task_5.validation import input_int, confirm

# ─────────────────────────────────────────────
#  Main entry point
# ─────────────────────────────────────────────

def main() -> None:
    """
    Entry point for Task 5.

    Demonstrates NumPy array operations, creates a random matrix,
    counts even/odd elements and computes correlation coefficient.
    """
    print("\n" + "═" * 53)
    print("  🔢  NumPy Matrix Analysis  —  Task 5  (Variant 4)")
    print("═" * 53)

    while True:

        # Task 5b: matrix analysis
        print("\n  ── Matrix Analysis ───────────────────────────")
        try:
            rows = input_int("  Rows (default 5): ", min_val=2, max_val=20) or None
            cols = input_int("  Cols (default 6): ", min_val=2, max_val=20) or None

            ma = MatrixAnalysis(rows=rows, cols=cols)
        except ValueError as exc:
            print(f"  [!] {exc}. Using defaults.")
            ma = MatrixAnalysis()

        print(f"\n  Matrix ({ma.rows}×{ma.cols}):\n{ma.matrix}")

        # Count even / odd
        counts = ma.count_even_odd()
        total = counts["even_count"] + counts["odd_count"]
        print(f"\n  Even : {counts['even_count']}  ({100*counts['even_count']/total:.1f}%)")
        print(f"  Odd  : {counts['odd_count']}  ({100*counts['odd_count']/total:.1f}%)")

        # Correlation
        try:
            corr = ma.correlation_even_odd()
            print(f"\n  Pearson correlation (even vs odd): {corr:.6f}")
        except ValueError as exc:
            print(f"\n  [!] Cannot compute correlation: {exc}")

        if not confirm("\n  Analyse another matrix? (y/n): "):
            print("  Returning to main menu...\n")
            break


if __name__ == "__main__":
    main()