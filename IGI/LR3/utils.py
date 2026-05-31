# ╔═════════════════════════════════════════════════════════╗
# ║  Module: Utilities                                      ║
# ║  LR3: Standard Types, collections, functions, modules.  ║
# ║  Version: 1.0                                           ║
# ║  Developer: Borisov A.V.                                ║
# ║  Date: 2026-04-08                                       ║
# ╚═════════════════════════════════════════════════════════╝


def get_yes_no_input(prompt: str) -> bool:
    """
    Get yes/no input from user.

    Args:
        prompt: Message to display

    Returns:
        bool: True for 'yes', False for 'no'
    """
    while True:
        response = input(prompt).lower()
        if response == 'y':
            return True
        if response == 'n':
            return False
        print("Please enter 'y' or 'n'")


def get_int_input(prompt: str, min_val=None, max_val=None) -> int:
    """
    Get validated integer input from user.

    Args:
        prompt: Message to display
        min_val: Minimum allowed value (inclusive, optional)
        max_val: Maximum allowed value (inclusive, optional)

    Returns:
        int: Validated user input
    """
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Value must be at least {min_val}")
                continue
            if max_val is not None and value > max_val:
                print(f"Value must be at most {max_val}")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter an integer.")


def get_float_input(prompt: str, min_val=None, max_val=None) -> float:
    """
    Get validated float input from user.

    Args:
        prompt: Message to display
        min_val: Minimum allowed value (exclusive, optional)
        max_val: Maximum allowed value (exclusive, optional)

    Returns:
        float: Validated user input
    """
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value <= min_val:
                print(f"Value must be greater than {min_val}")
                continue
            if max_val is not None and value >= max_val:
                print(f"Value must be less than {max_val}")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")