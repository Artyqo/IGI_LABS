# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Data loader & analysis for Digit Recognizer.       ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import os
import pandas as pd
import numpy as np
from typing import Optional


# ─────────────────────────────────────────────
#  Path utilities
# ─────────────────────────────────────────────

def _get_dataset_path() -> str:
    """
    Return the expected path to the Digit Recognizer CSV files.

    Searches:
        1. 'data/' subfolder relative to the current file.
        2. 'data/' subfolder in the current working directory.
        3. Current working directory directly.

    Returns:
        str: Directory path where train.csv is expected.

    Raises:
        FileNotFoundError: If train.csv is not found.
    """
    base_dir = os.path.dirname(__file__)
    data_dir = os.path.join(base_dir, "data")
    train_path = os.path.join(data_dir, "train.csv")
    if os.path.exists(train_path):
        return data_dir

    cwd_data = os.path.join(os.getcwd(), "data")
    train_path_cwd = os.path.join(cwd_data, "train.csv")
    if os.path.exists(train_path_cwd):
        return cwd_data

    train_path_cwd2 = os.path.join(os.getcwd(), "train.csv")
    if os.path.exists(train_path_cwd2):
        return os.getcwd()

    raise FileNotFoundError(
        "Cannot find 'train.csv'. Please download from: "
        "https://www.kaggle.com/c/digit-recognizer/data"
    )


# ─────────────────────────────────────────────
#  Task A: empty DataFrame & DataFrame from NumPy
# ─────────────────────────────────────────────

def create_empty_dataframe() -> pd.DataFrame:
    """
    Create and return an empty DataFrame.

    Returns:
        pd.DataFrame: An empty DataFrame.
    """
    return pd.DataFrame()


def create_dataframe_from_numpy() -> pd.DataFrame:
    """
    Create a DataFrame from a NumPy array with custom indices and columns.

    Returns:
        pd.DataFrame: A 4×3 DataFrame with labelled rows and columns.
    """
    data = np.array([
        [128, 255, 64],
        [0,   200, 128],
        [255, 100, 50],
        [75,  180, 220],
    ])
    row_indices = ["sample_1", "sample_2", "sample_3", "sample_4"]
    col_names = ["pixel_0", "pixel_100", "pixel_200"]

    return pd.DataFrame(data, index=row_indices, columns=col_names)


# ─────────────────────────────────────────────
#  DigitDataset class
# ─────────────────────────────────────────────

class DigitDataset:
    """
    Encapsulates the Digit Recognizer dataset.

    Static attributes:
        target_pixel (str): Pixel column for analysis (pixel376).

    Dynamic attributes:
        _df (pd.DataFrame): The loaded dataset.
    """

    target_pixel: str = "pixel376"

    def __init__(self):
        """Initialize an empty dataset container."""
        self._df: Optional[pd.DataFrame] = None

    # ── Properties ──────────────────────────────────────────────

    @property
    def is_loaded(self) -> bool:
        """bool: True if the dataset has been loaded."""
        return self._df is not None

    @property
    def shape(self) -> tuple:
        """tuple: (rows, columns) of the dataset, or (0, 0) if not loaded."""
        if self._df is not None:
            return self._df.shape
        return (0, 0)

    # ── Methods ─────────────────────────────────────────────────

    def load(self) -> None:
        """
        Load the Digit Recognizer dataset from CSV.

        Raises:
            FileNotFoundError: If train.csv cannot be found.
        """
        data_dir = _get_dataset_path()
        train_path = os.path.join(data_dir, "train.csv")
        print(f"  [OK] Loading: {os.path.abspath(train_path)}")
        self._df = pd.read_csv(train_path)
        print(f"  [OK] Loaded {self._df.shape[0]:,} rows × {self._df.shape[1]} columns.")

    def average_pixel_for_digit(self, digit: int = 7) -> float:
        """
        Calculate the average intensity of the target pixel for a given digit.

        Args:
            digit: The digit label (0–9).

        Returns:
            float: Average pixel intensity, rounded to 2 decimal places.

        Raises:
            RuntimeError: If dataset is not loaded.
            KeyError:     If required columns are missing.
            ValueError:   If no rows match the digit.
        """
        if self._df is None:
            raise RuntimeError("Dataset not loaded. Please load it first.")

        pixel = self.__class__.target_pixel

        if "label" not in self._df.columns:
            raise KeyError("Column 'label' not found.")
        if pixel not in self._df.columns:
            raise KeyError(f"Column '{pixel}' not found.")

        filtered = self._df.loc[self._df["label"] == digit, pixel]

        if len(filtered) == 0:
            raise ValueError(f"No rows found for digit {digit}.")

        return round(float(filtered.mean()), 2)

    # ── Magic methods ───────────────────────────────────────────

    def __str__(self) -> str:
        """Return a user-friendly representation."""
        if self._df is not None:
            return f"DigitDataset({self._df.shape[0]:,} rows × {self._df.shape[1]} cols)"
        return "DigitDataset(not loaded)"