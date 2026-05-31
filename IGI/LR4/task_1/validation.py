# ╔════════════════════════════════════════════════════════════╗
# ║  Program: Input validation utilities for history catalog.  ║
# ║  LR4: Files, classes, serializers, regex, std libraries.   ║
# ║  Version: 1.0                                              ║
# ║  Developer: Borisov A.V.                                   ║
# ║  Date: 2026-05-06                                          ║
# ╚════════════════════════════════════════════════════════════╝


def input_int(prompt: str, min_val: int = None, max_val: int = None) -> int:
    """
    Prompt the user for an integer, repeating until a valid value is entered.

    Args:
        prompt:  Text shown to the user.
        min_val: Optional lower bound (inclusive).
        max_val: Optional upper bound (inclusive).

    Returns:
        int: Validated integer entered by the user.
    """
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("  [!] Input cannot be empty. Please try again.")
            continue
        try:
            value = int(raw)
        except ValueError:
            print(f"  [!] '{raw}' is not a valid integer. Please try again.")
            continue
        if min_val is not None and value < min_val:
            print(f"  [!] Value must be >= {min_val}. Please try again.")
            continue
        if max_val is not None and value > max_val:
            print(f"  [!] Value must be <= {max_val}. Please try again.")
            continue
        return value


def input_non_empty_str(prompt: str, max_len: int = 500) -> str:
    """
    Prompt the user for a non-empty string, repeating until valid input is given.

    Args:
        prompt:  Text shown to the user.
        max_len: Maximum allowed length of the string (default 500).

    Returns:
        str: Validated, stripped string entered by the user.
    """
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("  [!] Input cannot be empty. Please try again.")
            continue
        if len(raw) > max_len:
            print(f"  [!] Input is too long (max {max_len} characters). Please try again.")
            continue
        return raw


def input_year(prompt: str) -> int:
    """
    Prompt the user for a year (any integer except 0, as year 0 did not exist).

    Args:
        prompt: Text shown to the user.

    Returns:
        int: Valid year value (non-zero integer).
    """
    while True:
        value = input_int(prompt)
        if value == 0:
            print("  [!] Year 0 does not exist. Use negative numbers for BCE. Please try again.")
            continue
        return value


def input_century(prompt: str) -> int:
    """
    Prompt the user for a century number (1–21 supported).

    Args:
        prompt: Text shown to the user.

    Returns:
        int: Century number between 1 and 21 inclusive.
    """
    return input_int(prompt, min_val=1, max_val=21)


def input_menu_choice(prompt: str, valid_choices: list) -> int:
    """
    Prompt the user to pick one option from a menu.

    Args:
        prompt:        Text shown to the user.
        valid_choices: List of acceptable integer choices.

    Returns:
        int: The chosen integer option.
    """
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f"  [!] Please enter one of: {valid_choices}")
            continue
        if value not in valid_choices:
            print(f"  [!] Please enter one of: {valid_choices}")
            continue
        return value


def confirm(prompt: str) -> bool:
    """
    Ask the user a yes/no question.

    Args:
        prompt: Question text shown to the user.

    Returns:
        bool: True if user answered 'y' or 'yes', False otherwise.
    """
    raw = input(f"{prompt} [y/n]: ").strip().lower()
    return raw in ("y", "yes")
