# ╔═════════════════════════════════════════════════════════╗
# ║  Program: Main Entry Point                              ║
# ║  LR3: Standard Types, collections, functions, modules.  ║
# ║  Version: 1.0                                           ║
# ║  Developer: Borisov A.V.                                ║
# ║  Date: 2026-04-08                                       ║
# ╚═════════════════════════════════════════════════════════╝

import task_1
import task_2
import task_3
import task_4
import task_5

from utils import get_int_input


# ----------------------------
# Contains user interface functions
# ----------------------------

def display_main_menu():
    """Display the main task selection menu."""
    print("""
╔═════════════════════════════════════════════════════════╗
║  LR3: Standard Types, collections, functions, modules.  ║
║                                                         ║
║  Developer: Borisov A.V.                                ║
║  Date: 2026-04-08                                       ║
╚═════════════════════════════════════════════════════════╝

Select a task to execute:
  1. Power Series Calculation (ln(1-x))
  2. Count Even Numbers in Sequence
  3. Text Analysis - Whitespace Characters
  4. String Analysis - Predefined Text
  5. Real-valued List Processing
  6. Exit Program

""")


# ----------------------------
# Main program
# ----------------------------

def main():
    """Main program entry point."""
    task_map = {
        1: task_1.main,
        2: task_2.main,
        3: task_3.main,
        4: task_4.main,
        5: task_5.main,
    }

    while True:
        try:
            display_main_menu()
            choice = get_int_input("Your choice (1-6): ", min_val=1, max_val=6)

            if choice == 6:
                print("\nThank you for using LR3. Goodbye!")
                break

            task_map[choice]()

        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user")
            break
        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()