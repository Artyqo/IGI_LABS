# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Pandas data analysis — Digit Recognizer, var. 4.  ║
# ║  LR4: Files, classes, serializers, regex, std libraries.    ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from task_6.data_loader import (
    DigitDataset,
    create_empty_dataframe,
    create_dataframe_from_numpy,
)
from task_6.validation import input_int, input_menu_choice


def _print_header() -> None:
    """Print the application title banner."""
    print("\n" + "═" * 52)
    print("  📊  Pandas Data Analysis  —  Task 6  (Variant 4)")
    print("═" * 52)


def _print_menu(dataset: DigitDataset) -> None:
    """Print the interactive menu."""
    print(f"\n  Dataset status: {dataset}")
    print("""
  ┌─────────────────────────────────────────────────┐
  │  Task A                                         │
  │  1. Show empty DataFrame                        │
  │  2. Show DataFrame from NumPy array             │
  │─────────────────────────────────────────────────│
  │  3. Load dataset (from file)                    │
  │─────────────────────────────────────────────────│
  │  Task B                                         │
  │  4. Average pixel intensity for digit           │
  │─────────────────────────────────────────────────│
  │  0. Back to main menu / exit task               │
  └─────────────────────────────────────────────────┘""")


def _handle_show_empty() -> None:
    """Demonstrate creation of an empty DataFrame."""
    print("\n  ── Empty DataFrame ──────────────────────────────")
    df = create_empty_dataframe()
    print(f"  Type   : {type(df).__name__}")
    print(f"  Shape  : {df.shape}")
    print(f"  Columns: {list(df.columns)}")
    print(f"\n{df}")
    print("  ───────────────────────────────────────────────")


def _handle_show_numpy_df() -> None:
    """Demonstrate creation of a DataFrame from a NumPy array."""
    print("\n  ── DataFrame from NumPy Array ───────────────────")
    df = create_dataframe_from_numpy()
    print(f"  Type   : {type(df).__name__}")
    print(f"  Shape  : {df.shape}")
    print(f"  Indices: {list(df.index)}")
    print(f"  Columns: {list(df.columns)}")
    print(f"\n{df}")
    print("  ───────────────────────────────────────────────")


def _handle_load_dataset(dataset: DigitDataset) -> None:
    """Load the Digit Recognizer dataset from CSV."""
    print("\n  ── Load Dataset ───────────────────────────────")
    try:
        dataset.load()
    except FileNotFoundError as exc:
        print(f"  [!] {exc}")
    except Exception as exc:
        print(f"  [!] Error: {exc}")


def _handle_average_pixel(dataset: DigitDataset) -> None:
    """Calculate average pixel intensity for a user-specified digit."""
    print("\n  ── Task B: Average Pixel Intensity ─────────────")
    try:
        digit = input_int("  Enter digit (0–9, default 7): ", min_val=0, max_val=9)
    except KeyboardInterrupt:
        print()
        return

    try:
        avg = dataset.average_pixel_for_digit(digit=digit)
        print(f"\n  Result:")
        print(f"    Digit            : {digit}")
        print(f"    Pixel column     : {DigitDataset.target_pixel}")
        print(f"    Average intensity: {avg}")
    except RuntimeError as exc:
        print(f"  [!] {exc}")
    except KeyError as exc:
        print(f"  [!] {exc}")
    except ValueError as exc:
        print(f"  [!] {exc}")


def main() -> None:
    """Entry point for Task 6."""
    _print_header()
    dataset = DigitDataset()

    handlers = {
        1: lambda: _handle_show_empty(),
        2: lambda: _handle_show_numpy_df(),
        3: lambda: _handle_load_dataset(dataset),
        4: lambda: _handle_average_pixel(dataset),
    }
    valid_choices = [0, 1, 2, 3, 4]

    while True:
        _print_menu(dataset)
        choice = input_menu_choice("  Your choice: ", valid_choices)

        if choice == 0:
            print("  Returning to main menu...\n")
            break

        try:
            handlers[choice]()
        except KeyboardInterrupt:
            print("\n  [!] Interrupted.")
        except Exception as exc:
            print(f"  [!] Unexpected error: {exc}")


if __name__ == "__main__":
    main()