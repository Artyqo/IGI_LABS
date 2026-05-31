# ╔═════════════════════════════════════════════════════════╗
# ║  Module: Decorators                                     ║
# ║  LR3: Standard Types, collections, functions, modules.  ║
# ║  Version: 1.0                                           ║
# ║  Developer: Borisov A.V.                                ║
# ║  Date: 2026-04-08                                       ║
# ╚═════════════════════════════════════════════════════════╝

from functools import wraps
from typing import Callable, Any


def input_validator(min_val: float = None, max_val: float = None) -> Callable:
    """
    Decorator to validate input is within specified range.

    Args:
        min_val: Minimum allowed value (exclusive, optional)
        max_val: Maximum allowed value (exclusive, optional)

    Returns:
        Callable: Decorator function
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(x: float, *args, **kwargs) -> Any:
            if min_val is not None and x <= min_val:
                raise ValueError(f"Value must be greater than {min_val}")
            if max_val is not None and x >= max_val:
                raise ValueError(f"Value must be less than {max_val}")
            return func(x, *args, **kwargs)
        return wrapper
    return decorator


def validate_not_empty(func: Callable) -> Callable:
    """
    Decorator to validate text input is not empty.

    Args:
        func: Function to wrap

    Returns:
        Callable: Wrapped function
    """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        result = func(*args, **kwargs)
        if isinstance(result, str) and not result.strip():
            raise ValueError("Input cannot be empty")
        return result
    return wrapper


def validate_list_not_empty(func: Callable) -> Callable:
    """
    Decorator to validate list is not empty.

    Args:
        func: Function to wrap

    Returns:
        Callable: Wrapped function
    """
    @wraps(func)
    def wrapper(lst: list, *args, **kwargs) -> Any:
        if not lst:
            raise ValueError("List cannot be empty")
        return func(lst, *args, **kwargs)
    return wrapper