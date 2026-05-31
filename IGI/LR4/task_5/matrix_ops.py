# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: NumPy matrix operations & statistical analysis.    ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import numpy as np
from typing import Tuple


# ─────────────────────────────────────────────
#  MatrixAnalysis class
# ─────────────────────────────────────────────

class MatrixAnalysis:
    """
    Analysis of an integer matrix: counts even/odd elements
    and computes correlation between even and odd subsets.

    Static attributes:
        default_rows (int): Default matrix row count.
        default_cols (int): Default matrix column count.

    Dynamic attributes:
        _matrix (np.ndarray): The stored integer matrix.
        _rows (int): Number of rows.
        _cols (int): Number of columns.
    """

    default_rows: int = 5
    default_cols: int = 6

    def __init__(self, rows: int = None, cols: int = None, low: int = 10, high: int = 100):
        """
        Initialize a MatrixAnalysis with a random integer matrix.

        If rows or cols is None, defaults from static attributes are used.

        Args:
            rows: Number of rows (> 0).
            cols: Number of columns (> 0).
            low:  Lower bound (inclusive) for random integers.
            high: Upper bound (exclusive) for random integers.

        Raises:
            ValueError: If dimensions are non-positive or low >= high.
        """
        self._rows = rows if rows is not None else self.__class__.default_rows
        self._cols = cols if cols is not None else self.__class__.default_cols

        if self._rows <= 0 or self._cols <= 0:
            raise ValueError("Matrix dimensions must be positive.")
        if low >= high:
            raise ValueError("'low' must be strictly less than 'high'.")

        self._matrix = np.random.randint(low, high, size=(self._rows, self._cols))

    # ── Properties ──────────────────────────────────────────────

    @property
    def matrix(self) -> np.ndarray:
        """np.ndarray: The stored matrix (read-only)."""
        return self._matrix.copy()

    @property
    def rows(self) -> int:
        """int: Number of rows."""
        return self._rows

    @property
    def cols(self) -> int:
        """int: Number of columns."""
        return self._cols

    @property
    def shape(self) -> tuple:
        """tuple: Shape of the matrix (rows, cols)."""
        return (self._rows, self._cols)

    # ── Methods ─────────────────────────────────────────────────

    def count_even_odd(self) -> dict:
        """
        Count even and odd elements in the matrix.

        Returns:
            dict: Keys 'even_count' and 'odd_count' with integer values.
        """
        even_mask = self._matrix % 2 == 0
        return {
            "even_count": int(np.sum(even_mask)),
            "odd_count": int(np.sum(~even_mask)),
        }

    def get_even_elements(self) -> np.ndarray:
        """
        Extract all even elements from the matrix.

        Returns:
            np.ndarray: 1D array of even elements.
        """
        return self._matrix[self._matrix % 2 == 0]

    def get_odd_elements(self) -> np.ndarray:
        """
        Extract all odd elements from the matrix.

        Returns:
            np.ndarray: 1D array of odd elements.
        """
        return self._matrix[self._matrix % 2 != 0]

    def correlation_even_odd(self) -> float:
        """
        Calculate the Pearson correlation coefficient between even and odd elements.

        If the two arrays have different lengths, truncate the longer one
        to match the shorter.

        Returns:
            float: Correlation coefficient, or NaN if not computable.

        Raises:
            ValueError: If either even or odd set has fewer than 2 elements.
        """
        evens = self.get_even_elements().astype(float)
        odds = self.get_odd_elements().astype(float)

        if len(evens) < 2 or len(odds) < 2:
            raise ValueError(
                "Both even and odd subsets must have at least 2 elements "
                "to compute correlation."
            )

        # Truncate both arrays to the same length
        min_len = min(len(evens), len(odds))
        evens = evens[:min_len]
        odds = odds[:min_len]

        corr_matrix = np.corrcoef(evens, odds)
        return float(corr_matrix[0, 1])

    def regenerate(self, low: int = 10, high: int = 100) -> None:
        """
        Generate a new random matrix with the same dimensions.

        Args:
            low:  Lower bound (inclusive).
            high: Upper bound (exclusive).
        """
        if low >= high:
            raise ValueError("'low' must be strictly less than 'high'.")
        self._matrix = np.random.randint(low, high, size=(self._rows, self._cols))

    # ── Magic methods ───────────────────────────────────────────

    def __str__(self) -> str:
        """Return a user-friendly representation including the matrix."""
        return (
            f"MatrixAnalysis({self._rows}x{self._cols})\n"
            f"{self._matrix}"
        )

    def __repr__(self) -> str:
        """Return an unambiguous developer representation."""
        return (
            f"MatrixAnalysis(rows={self._rows}, cols={self._cols})"
        )