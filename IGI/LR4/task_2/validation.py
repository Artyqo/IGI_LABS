# ╔═══════════════════════════════════════════════════════════╗
# ║  Program: Input validation utilities for task 2.          ║
# ║  LR4: Files, classes, serializers, regex, std libraries.  ║
# ║  Version: 1.0                                             ║
# ║  Developer: Borisov A.V.                                  ║
# ║  Date: 2026-05-06                                         ║
# ╚═══════════════════════════════════════════════════════════╝


def input_single_char(prompt: str) -> str:
    """
    Prompt the user for exactly one character, repeating until valid input.

    Args:
        prompt: Text shown to the user.

    Returns:
        str: A single character entered by the user.
    """
    while True:
        raw = input(prompt).strip()
        if len(raw) == 1:
            return raw
        print("  [!] Please enter exactly one character.")


def input_non_empty_str(prompt: str) -> str:
    """
    Prompt the user for a non-empty string, repeating until valid input.

    Args:
        prompt: Text shown to the user.

    Returns:
        str: Non-empty stripped string.
    """
    while True:
        raw = input(prompt).strip()
        if raw:
            return raw
        print("  [!] Input cannot be empty. Please try again.")


def input_menu_choice(prompt: str, valid_choices: list) -> int:
    """
    Prompt the user to pick one integer option from the given list.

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
            print(f"  [!] Please enter one of: {valid_choices}")
            continue
        if value not in valid_choices:
            print(f"  [!] Please enter one of: {valid_choices}")
            continue
        return value


def input_filepath(prompt: str, must_exist: bool = False) -> str:
    """
    Prompt the user for a file path.

    Args:
        prompt:     Text shown to the user.
        must_exist: If True, re-prompt until the path points to an existing file.

    Returns:
        str: File path string entered by the user.
    """
    import os
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("  [!] Path cannot be empty.")
            continue
        if must_exist and not os.path.exists(raw):
            print(f"  [!] File not found: '{raw}'. Please try again.")
            continue
        return raw
