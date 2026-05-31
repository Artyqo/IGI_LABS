# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Input validation utilities for task 5.             ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝


def input_int(prompt: str, min_val: int = None, max_val: int = None) -> int:
    """
    Prompt the user for a valid integer.

    Args:
        prompt:  Text shown to the user.
        min_val: Optional minimum value (inclusive).
        max_val: Optional maximum value (inclusive).

    Returns:
        int: Validated integer.
    """
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f"  [!] '{raw}' is not a valid integer. Try again.")
            continue
        if min_val is not None and value < min_val:
            print(f"  [!] Value must be >= {min_val}. Try again.")
            continue
        if max_val is not None and value > max_val:
            print(f"  [!] Value must be <= {max_val}. Try again.")
            continue
        return value


def input_menu_choice(prompt: str, valid_choices: list) -> int:
    """
    Prompt the user to choose one option from a list.

    Args:
        prompt:        Text shown to the user.
        valid_choices: List of acceptable integer values.

    Returns:
        int: The chosen option.
    """
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f"  [!] Invalid choice. Please enter one of: {valid_choices}")
            continue
        if value not in valid_choices:
            print(f"  [!] Invalid choice. Please enter one of: {valid_choices}")
            continue
        return value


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