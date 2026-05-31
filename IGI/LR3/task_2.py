# ╔════════════════════════════════════════════════════════════════════════════════════╗
# ║  Program: Count even numbers in a sequence with different initialization methods.  ║
# ║  LR3: Standard Types, collections, functions, modules.                             ║
# ║  Version: 1.0                                                                      ║
# ║  Developer: Borisov A.V.                                                           ║
# ║  Date: 2026-04-08                                                                  ║
# ╚════════════════════════════════════════════════════════════════════════════════════╝

from generators import random_integer_generator
from utils import get_yes_no_input


# ----------------------------
# Contains sequence initialization methods
# ----------------------------

def generate_random_sequence(size: int) -> list:
    """
    Initialize sequence using a generator (random integers from 1 to 1000).

    Args:
        size: Number of elements to generate

    Returns:
        list: Generated sequence
    """
    return list(random_integer_generator(size, min_val=1, max_val=1000))


def read_sequence_from_input() -> list:
    """
    Read integer sequence from user input.
    Loop ends when the user enters a number greater than 1000.

    Returns:
        list: Sequence of integers entered by user (excluding the terminating number)
    """
    sequence = []
    print("Enter integers one by one (enter a number > 1000 to stop):")
    i = 1
    while True:
        try:
            num = int(input(f"Enter number {i}: "))
            if num > 1000:
                print(f"Number {num} > 1000. Stopping input.")
                break
            sequence.append(num)
            i += 1
        except ValueError:
            print("Invalid input. Please enter an integer.")
    return sequence


# ----------------------------
# Contains calculation functions
# ----------------------------

def count_even_numbers(sequence: list) -> int:
    """
    Count even numbers in sequence.

    Args:
        sequence: List of integers to process

    Returns:
        int: Count of even numbers
    """
    return sum(1 for num in sequence if num % 2 == 0)


# ----------------------------
# Contains user interface functions
# ----------------------------

def display_init_menu() -> int:
    """
    Display initialization method menu and get user choice.

    Returns:
        int: User choice (1 for random, 2 for manual)
    """
    print("\nChoose initialization method:")
    print("1. Generate random numbers")
    print("2. Enter numbers manually")

    while True:
        try:
            choice = int(input("Your choice (1-2): "))
            if choice in (1, 2):
                return choice
            print("Please enter 1 or 2")
        except ValueError:
            print("Invalid input. Please enter 1 or 2")


def get_sequence_size() -> int:
    """
    Get valid sequence size from user.

    Returns:
        int: Size of sequence (greater than 0)
    """
    while True:
        try:
            size = int(input("Enter sequence size (>0): "))
            if size > 0:
                return size
            print("Size must be greater than 0")
        except ValueError:
            print("Invalid input. Please enter an integer")


def display_results(sequence: list, even_count: int) -> None:
    """
    Display sequence and even number count.

    Args:
        sequence: Processed sequence
        even_count: Count of even numbers found
    """
    print("\nResults:")
    print("Sequence:", sequence)
    print("Number of even numbers:", even_count)


# ----------------------------
# Main program
# ----------------------------

def main():
    print("""
╔════════════════════════════════════════════════════════════════════════════════╗
║  Организовать цикл, который принимает целые числа с клавиатуры и подсчитывает  ║
║  количество четных чисел. Окончание цикла – ввод числа, большего 1000.         ║
║  LR3: Standard Types, collections, functions, modules.                         ║
║  Version: 1.0                                                                  ║
║  Developer: Borisov A.V.                                                       ║
║  Date: 2026-04-08                                                              ║
╚════════════════════════════════════════════════════════════════════════════════╝
""")

    while True:
        try:
            choice = display_init_menu()

            if choice == 1:
                size = get_sequence_size()
                sequence = generate_random_sequence(size)
            else:
                sequence = read_sequence_from_input()

            if not sequence:
                print("No numbers were entered.")
            else:
                even_count = count_even_numbers(sequence)
                display_results(sequence, even_count)

        except Exception as e:
            print(f"An error occurred: {e}")

        if not get_yes_no_input("\nDo you want to process another sequence? (y/n): "):
            break


if __name__ == "__main__":
    main()