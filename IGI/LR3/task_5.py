# ╔══════════════════════════════════════════════════════════════════╗
# ║  Program: Processing real-valued lists with various operations.  ║
# ║  LR3: Standard Types, collections, functions, modules.           ║
# ║  Version: 1.0                                                    ║
# ║  Developer: Borisov A.V.                                         ║
# ║  Date: 2026-04-08                                                ║
# ╚══════════════════════════════════════════════════════════════════╝

from typing import List, Tuple, Optional

from decorators import validate_list_not_empty
from generators import random_float_generator
from utils import get_yes_no_input


# ----------------------------
# Contains list initialization methods
# ----------------------------

def generate_random_float_list(size: int) -> List[float]:
    """
    Generate a list of random float values in range [-10.0, 10.0].

    Args:
        size: Number of elements to generate

    Returns:
        List[float]: Generated list
    """
    return list(random_float_generator(size, min_val=-10.0, max_val=10.0))


def read_float_list_from_input(size: int) -> List[float]:
    """
    Read a list of float values from user input.

    Args:
        size: Number of elements to read

    Returns:
        List[float]: User-provided list
    """
    lst = []
    print(f"Enter {size} real numbers:")
    for i in range(size):
        while True:
            try:
                val = float(input(f"Element {i + 1}: "))
                lst.append(val)
                break
            except ValueError:
                print("Invalid input. Please enter a real number.")
    return lst


# ----------------------------
# Contains list processing functions
# ----------------------------

@validate_list_not_empty
def find_max_abs_index(lst: List[float]) -> int:
    """
    Find index of the element with maximum absolute value.

    Args:
        lst: Input list of floats

    Returns:
        int: Zero-based index of the element with maximum absolute value
    """
    return max(range(len(lst)), key=lambda i: abs(lst[i]))


@validate_list_not_empty
def find_product_between_zeros(lst: List[float]) -> Tuple[Optional[float], str]:
    """
    Calculate product of elements located between the first and second zero elements.

    Args:
        lst: Input list of floats

    Returns:
        Tuple: (product, message) where product is None if not computable,
               and message describes the result or reason for failure
    """
    try:
        first_zero = lst.index(0)
        second_zero = lst.index(0, first_zero + 1)

        if second_zero - first_zero <= 1:
            return None, "No elements between zeros"

        product = 1.0
        for num in lst[first_zero + 1:second_zero]:
            product *= num
        return product, "Success"

    except ValueError:
        return None, "Not enough zeros in list"


# ----------------------------
# Contains user interface functions
# ----------------------------

def display_list(lst: List[float]) -> None:
    """
    Display list elements with their indices.

    Args:
        lst: List to display
    """
    print("\nCurrent list:")
    for i, val in enumerate(lst):
        print(f"   {i + 1}. {val:.2f}")


def display_results(lst: List[float], max_idx: int, product_result: Tuple[Optional[float], str]) -> None:
    """
    Display list processing results.

    Args:
        lst: Processed list
        max_idx: Zero-based index of element with maximum absolute value
        product_result: Tuple of (product, message) from find_product_between_zeros
    """
    print("\nProcessing results:")
    print(f"  - Index of max absolute element: {max_idx + 1} (value: {lst[max_idx]:.2f})")

    product, message = product_result
    if product is not None:
        print(f"  - Product between zeros: {product:.4f}")
    else:
        print(f"  - Product between zeros: {message}")


def display_processing_menu() -> int:
    """
    Display list source selection menu and get user choice.

    Returns:
        int: User choice (1 for random, 2 for manual, 3 to exit)
    """
    print("\nMenu:")
    print("1. Generate random list")
    print("2. Enter list manually")
    print("3. Exit")

    while True:
        try:
            choice = int(input("Your choice (1-3): "))
            if 1 <= choice <= 3:
                return choice
            print("Please enter 1, 2 or 3")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_list_size() -> int:
    """
    Get valid list size from user.

    Returns:
        int: List size as a positive integer
    """
    while True:
        try:
            size = int(input("Enter list size (positive integer): "))
            if size > 0:
                return size
            print("Size must be greater than 0")
        except ValueError:
            print("Invalid input. Please enter an integer.")


# ----------------------------
# Main program
# ----------------------------

def main():
    print("""
╔═══════════════════════════════════════════════════════════════════════╗
║  Найти номер максимального по модулю элемента списка и произведение   ║
║  элементов, расположенных между первым и вторым нулевыми элементами.  ║
║  LR3: Standard Types, collections, functions, modules.                ║
║  Version: 1.0                                                         ║
║  Developer: Borisov A.V.                                              ║
║  Date: 2026-04-08                                                     ║
╚═══════════════════════════════════════════════════════════════════════╝
""")

    while True:
        try:
            choice = display_processing_menu()

            if choice == 3:
                break

            size = get_list_size()

            if choice == 1:
                lst = generate_random_float_list(size)
            else:
                lst = read_float_list_from_input(size)

            display_list(lst)

            max_idx = find_max_abs_index(lst)
            product_result = find_product_between_zeros(lst)
            display_results(lst, max_idx, product_result)

        except KeyboardInterrupt:
            print("\nProgram interrupted by user")
            break
        except Exception as e:
            print(f"\nAn error occurred: {str(e)}")

        if not get_yes_no_input("\nContinue? (y/n): "):
            break


if __name__ == "__main__":
    main()