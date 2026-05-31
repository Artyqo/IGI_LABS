# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Plotting utilities for series calculation.         ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import os
from typing import List

import matplotlib
matplotlib.use("Agg")  # non-interactive backend for file saving
import matplotlib.pyplot as plt
import numpy as np


# Use a clean, built-in style
plt.style.use("ggplot")


def plot_series_and_function(
    x_values: List[float],
    series_values: List[float],
    math_values: List[float],
    label_series: str = "Series F(x)",
    label_math: str = "Math F(x)",
    title: str = "Function and Series Approximation",
    filename: str = "task3_plot.png"
) -> None:
    """
    Plot the series approximation and the true math function on the same axes,
    annotate the best-fit point, display legend and axes, then save to file.

    Args:
        x_values:      List of x-coordinates.
        series_values: List of y-coordinates from the series approximation.
        math_values:   List of y-coordinates from the math module.
        label_series:  Legend label for the series plot.
        label_math:    Legend label for the math function plot.
        title:         Title of the plot.
        filename:      Path to save the plot image.
    """
    plt.figure(figsize=(10, 6))

    # Series approximation — blue solid line with circle markers
    plt.plot(
        x_values, series_values, "b-o",
        label=label_series, linewidth=2, markersize=4
    )

    # True math function — red dashed line
    plt.plot(
        x_values, math_values, "r--",
        label=label_math, linewidth=2
    )

    # Find and annotate the point with the smallest absolute error
    errors = [abs(s - m) for s, m in zip(series_values, math_values)]
    min_error_idx = int(np.argmin(errors))
    best_x = x_values[min_error_idx]
    best_y = series_values[min_error_idx]

    plt.scatter(best_x, best_y, color="green", s=80, zorder=5)
    plt.annotate(
        f"Best fit\nx={best_x:.2f}, y={best_y:.2f}",
        xy=(best_x, best_y),
        xytext=(best_x + 0.15, best_y - 0.15),
        arrowprops=dict(facecolor="black", shrink=0.05),
        fontsize=10,
        bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.5)
    )

    # Formatting
    plt.title(title, fontsize=14, fontweight="bold")
    plt.xlabel("x", fontsize=12)
    plt.ylabel("F(x)", fontsize=12)
    plt.legend(loc="best")
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.axhline(y=0, color="black", linewidth=0.5)
    plt.axvline(x=0, color="black", linewidth=0.5)

    # Save to file
    try:
        plt.savefig(filename, dpi=150, bbox_inches="tight")
        print(f"  [OK] Plot saved to: {os.path.abspath(filename)}")
    except OSError as exc:
        print(f"  [!] Could not save plot: {exc}")
    finally:
        plt.close()