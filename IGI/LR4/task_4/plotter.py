# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Plotting utilities for geometric figures.          ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import os
from typing import Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


# ─────────────────────────────────────────────
#  Plot and save a single geometric figure
# ─────────────────────────────────────────────

def plot_figure(
    figure,          # GeometricFigure instance
    label_text: str = "",
    filename: str = "task4_figure.png",
) -> None:
    """
    Draw a filled geometric figure with a text label and save it to a file.

    The figure must implement:
        - vertices() -> list of (x, y)
        - color       -> str
        - area()      -> float
        - __str__()   -> str (used in title)

    Args:
        figure:     Instance of a subclass of GeometricFigure.
        label_text: Text to place near the figure (optional).
        filename:   Output image file path.

    Raises:
        OSError: If the file cannot be saved.
    """
    verts = figure.vertices()

    # Determine figure bounds for proper axis scaling
    xs = [v[0] for v in verts]
    ys = [v[1] for v in verts]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    margin = max((max_x - min_x), (max_y - min_y), 1) * 0.15

    fig, ax = plt.subplots(figsize=(8, 6))

    # Create the polygon patch
    poly = Polygon(
        verts,
        closed=True,
        facecolor=figure.color,
        edgecolor="black",
        linewidth=2,
        alpha=0.7,
    )
    ax.add_patch(poly)

    # Add text label near the centroid
    if label_text:
        cx = sum(xs) / len(xs)
        cy = sum(ys) / len(ys)
        ax.text(
            cx,
            cy + margin * 0.3,
            label_text,
            fontsize=12,
            ha="center",
            va="center",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8),
        )

    # Formatting
    ax.set_xlim(min_x - margin, max_x + margin)
    ax.set_ylim(min_y - margin, max_y + margin)
    ax.set_aspect("equal", adjustable="box")
    ax.set_title(str(figure), fontsize=13, fontweight="bold")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.axhline(y=0, color="gray", linewidth=0.5)
    ax.axvline(x=0, color="gray", linewidth=0.5)

    # Save to file
    try:
        plt.savefig(filename, dpi=150, bbox_inches="tight")
        print(f"  [OK] Figure saved to: {os.path.abspath(filename)}")
    except OSError as exc:
        print(f"  [!] Could not save figure: {exc}")
    finally:
        plt.close()