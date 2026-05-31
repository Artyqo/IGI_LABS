# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Triangle construction & plotting — variant 4.      ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from task_4.geometry import Triangle
from task_4.plotter import plot_figure
from task_4.validation import input_positive_float, input_float, input_non_empty_str, confirm


def _print_header() -> None:
    """Print the application title banner."""
    print("\n" + "═" * 48)
    print("  📐  Triangle Builder  —  Task 4  (Variant 4)")
    print("═" * 48)


def main() -> None:
    """
    Entry point for Task 4.

    Prompts user for triangle parameters, displays info, builds and saves plot.
    """
    _print_header()

    while True:
        print("\n  ── Enter Triangle Parameters ───────────────────")

        try:
            a = input_positive_float("  Side a: ")
            b = input_positive_float("  Side b: ")

            while True:
                angle = input_float("  Angle C (degrees, 0 < angle < 180): ")
                if 0 < angle < 180:
                    break
                print("  [!] Angle must be between 0 and 180 degrees.")

            color = input_non_empty_str("  Color (e.g., red, blue, green): ")
            label = input("  Label text (optional): ").strip()
            filename = input("  Output filename [task4_triangle.png]: ").strip()
            if not filename:
                filename = "task4_triangle.png"
            if not filename.lower().endswith((".png", ".jpg", ".jpeg", ".svg", ".pdf")):
                filename += ".png"

            triangle = Triangle(a, b, angle, color)

            print(f"\n  [OK] {triangle}")
            print(f"  Area: {triangle.area():.4f}")

            # Plot and save
            plot_figure(triangle, label_text=label, filename=filename)

        except ValueError as exc:
            print(f"  [!] Error: {exc}")
        except OSError as exc:
            print(f"  [!] Error saving plot: {exc}")
        except KeyboardInterrupt:
            print("\n  [!] Interrupted.")

        if not confirm("\n  Build another triangle? (y/n): "):
            print("  Returning to main menu...\n")
            break


if __name__ == "__main__":
    main()