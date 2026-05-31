# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Input validation utilities for task 4.             ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝


def input_float(prompt: str) -> float:
    """
    Prompt the user for a floating point number.

    Args:
        prompt: Text shown to the user.

    Returns:
        float: Validated float value.
    """
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print(f"  [!] '{raw}' is not a valid number. Try again.")


def input_positive_float(prompt: str) -> float:
    """
    Prompt the user for a strictly positive floating point number.

    Args:
        prompt: Text shown to the user.

    Returns:
        float: Positive float value.
    """
    while True:
        value = input_float(prompt)
        if value > 0:
            return value
        print("  [!] Value must be > 0. Try again.")


def input_non_empty_str(prompt: str) -> str:
    """
    Prompt the user for a non-empty string.

    Args:
        prompt: Text shown to the user.

    Returns:
        str: Non-empty stripped string.
    """
    while True:
        raw = input(prompt).strip()
        if raw:
            return raw
        print("  [!] Input cannot be empty. Try again.")


def confirm(prompt: str) -> bool:
    """
    Ask the user a yes/no question.

    Args:
        prompt: Question to display.

    Returns:
        bool: True for 'y'/'yes', False otherwise.
    """
    raw = input(f"{prompt} [y/n]: ").strip().lower()
    return raw in ("y", "yes")