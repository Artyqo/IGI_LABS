# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Statistical analysis for series calculation.      ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import math
from typing import List


def calculate_mean(data: List[float]) -> float:
    """
    Calculate the arithmetic mean of a list of numbers.

    Args:
        data: List of numerical values.

    Returns:
        float: The arithmetic mean, or 0.0 if the list is empty.
    """
    if not data:
        return 0.0
    return sum(data) / len(data)


def calculate_median(data: List[float]) -> float:
    """
    Calculate the median of a list of numbers.

    Args:
        data: List of numerical values.

    Returns:
        float: The median value. For an even number of elements,
               the average of the two middle values is returned.
    """
    if not data:
        return 0.0
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        return sorted_data[mid]


def calculate_mode(data: List[float], precision: int = 4) -> List[float]:
    """
    Calculate the mode(s) of a list of numbers with rounding to handle
    floating-point precision issues.

    Args:
        data:      List of numerical values.
        precision: Number of decimal places to round values before counting.

    Returns:
        list: A list of the most frequent values (original, unrounded).
              Returns a list as there can be multiple modes.
    """
    if not data:
        return []

    # Group by rounded values to handle floating-point imprecision
    freq = {}
    rounded_map = {}  # rounded_value -> list of original values

    for value in data:
        rounded = round(value, precision)
        if rounded not in freq:
            freq[rounded] = 0
            rounded_map[rounded] = []
        freq[rounded] += 1
        rounded_map[rounded].append(value)

    max_freq = max(freq.values())

    # Return one representative original value per mode group
    modes = []
    for rounded, count in freq.items():
        if count == max_freq:
            # Use the first occurrence of that rounded value
            modes.append(rounded_map[rounded][0])

    return sorted(modes)


def calculate_variance(data: List[float], ddof: int = 1) -> float:
    """
    Calculate the sample variance of a list of numbers.

    Args:
        data: List of numerical values.
        ddof: Delta degrees of freedom (1 for sample, 0 for population).

    Returns:
        float: The variance.
    """
    n = len(data)
    if n < 2:
        return 0.0
    mean = calculate_mean(data)
    return sum((x - mean) ** 2 for x in data) / (n - ddof)


def calculate_std_deviation(data: List[float], ddof: int = 1) -> float:
    """
    Calculate the sample standard deviation of a list of numbers.

    Args:
        data: List of numerical values.
        ddof: Delta degrees of freedom (1 for sample, 0 for population).

    Returns:
        float: The standard deviation.
    """
    return math.sqrt(calculate_variance(data, ddof))