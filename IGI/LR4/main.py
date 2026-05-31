# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Main entry point for Lab 4 — all tasks.           ║
# ║  LR4: Files, classes, serializers, regex, std libraries.    ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import task_1.task1
import task_2.task2
import task_3.task3
import task_4.task4
import task_5.task5
import task_6.task6

task_map = {
    1: task_1.task1.main,
    2: task_2.task2.main,
    3: task_3.task3.main,
    4: task_4.task4.main,
    5: task_5.task5.main,
    6: task_6.task6.main,
}


def print_menu() -> None:
    """Print the main application menu."""
    print("\n" + "═" * 48)
    print("  Лабораторная работа №4")
    print("═" * 48)
    print("""
  1. History Catalog (CSV/Pickle)     — Task 1
  2. Text Analysis (Regex)            — Task 2
  3. Series Calculation & Plot        — Task 3
  4. Triangle Builder                 — Task 4
  5. NumPy Matrix Analysis            — Task 5
  6. Pandas Digit Recognizer          — Task 6
  ────────────────────────────────────────────
  0. Exit
""")


def main() -> None:
    """Main entry point — task selection loop."""
    while True:
        print_menu()
        try:
            choice = int(input("  Your choice: ").strip())
        except ValueError:
            print("  [!] Please enter a number.")
            continue

        if choice == 0:
            print("  Goodbye!")
            break

        if choice in task_map:
            try:
                task_map[choice]()
            except KeyboardInterrupt:
                print("\n  [!] Task interrupted. Returning to menu...")
            except Exception as exc:
                print(f"  [!] Error: {exc}")
        else:
            print(f"  [!] Invalid choice: {choice}. Choose 0–6.")


if __name__ == "__main__":
    main()