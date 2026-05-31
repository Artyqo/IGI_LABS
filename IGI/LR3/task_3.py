# ╔═════════════════════════════════════════════════════════╗
# ║  Program: Count whitespace characters in input text.    ║
# ║  LR3: Standard Types, collections, functions, modules.  ║
# ║  Version: 1.0                                           ║
# ║  Developer: Borisov A.V.                                ║
# ║  Date: 2026-04-08                                       ║
# ╚═════════════════════════════════════════════════════════╝

from decorators import validate_not_empty
from utils import get_yes_no_input


# ----------------------------
# Contains text analysis functions
# ----------------------------

def count_whitespaces(text: str) -> int:
    """
    Count all whitespace characters in text.

    Args:
        text: Input string to analyze

    Returns:
        int: Count of whitespace characters
    """
    whitespace_chars = {' ', '\t', '\n', '\r', '\v', '\f'}
    return sum(1 for char in text if char in whitespace_chars)


# ----------------------------
# Contains user interface functions
# ----------------------------

@validate_not_empty
def read_multiline_text() -> str:
    """
    Get multi-line text input from user.
    Input ends on an empty line.

    Returns:
        str: Text entered by user

    Raises:
        ValueError: If resulting text is empty or blank
    """
    print("\nEnter your text (press Enter twice to finish):")
    lines = []
    while True:
        try:
            line = input()
            if line == '' and not lines:
                continue
            if line == '':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)


def display_whitespace_count(text: str, count: int) -> None:
    """
    Display whitespace count results.

    Args:
        text: Analyzed text
        count: Number of whitespace characters found
    """
    print("\nText analysis results:")
    print(f"Input text length: {len(text)} characters")
    print(f"Whitespace count: {count}")
    print(f"Text preview: \n{text[:50]}..." if len(text) > 50 else f"Text: \n{text}")


# ----------------------------
# Main program
# ----------------------------

def main():
    print("""
╔═══════════════════════════════════════════════════════════════════════════════╗
║  В строке, вводимой с клавиатуры, подсчитать количество пробельных символов.  ║
║  LR3: Standard Types, collections, functions, modules.                        ║
║  Version: 1.0                                                                 ║
║  Developer: Borisov A.V.                                                      ║
║  Date: 2026-04-08                                                             ║
╚═══════════════════════════════════════════════════════════════════════════════╝
""")

    while True:
        try:
            text = read_multiline_text()
            whitespace_count = count_whitespaces(text)
            display_whitespace_count(text, whitespace_count)

        except KeyboardInterrupt:
            print("\nProgram interrupted by user")
            break
        except Exception as e:
            print(f"\nAn error occurred: {str(e)}")

        if not get_yes_no_input("\nAnalyze another text? (y/n): "):
            break


if __name__ == "__main__":
    main()