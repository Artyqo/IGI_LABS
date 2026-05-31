# ╔═══════════════════════════════════════════════════════════╗
# ║  Program: Interactive text analysis app — variant 4.      ║
# ║  LR4: Files, classes, serializers, regex, std libraries.  ║
# ║  Version: 1.0                                             ║
# ║  Developer: Borisov A.V.                                  ║
# ║  Date: 2026-05-06                                         ║
# ╚═══════════════════════════════════════════════════════════╝

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from task_2.text_general    import build_general_report
from task_2.text_individual import build_individual_report
from task_2.file_zip        import archive_file, print_archive_info, save_report
from task_2.validation      import (
    input_filepath,
    input_menu_choice,
    input_non_empty_str,
    input_single_char,
)

# ── Default output paths ──────────────────────────────────────
_RESULT_FILE = "task2_results.txt"
_ZIP_FILE    = "task2_results.zip"

# ── Built-in sample text ──────────────────────────────────────
_SAMPLE_TEXT = (
    "The Grand Duchy of Lithuania was one of the largest states in Europe. "
    "Did you know that Francysk Skaryna printed the first Belarusian book in 1517? "
    "Amazing achievements were made in science and culture! "
    "The city of Minsk was completely destroyed during World War II. "
    "Explore the history of ancient Polotsk and amazing Novogrudok. "
    "Zero tolerance for injustice was a key principle of Kalinowski. "
    "An artist from Vitebsk, Marc Chagall, became world-famous. "
    "Architects and builders created outstanding monuments across the land. "
    "Are there any zebras in the Belarusian zoos? Yes, there are! "
    "Always remember the heroes who fought for freedom ;-) :) ;---((( "
    "The last partition of Poland in 1795 ended an era. "
    "What a remarkable journey through centuries of history! "
)


# ─────────────────────────────────────────────
#  Internal helpers
# ─────────────────────────────────────────────

class TextAnalysisSession:
    """
    Holds the state for a single text analysis session.

    Static attributes:
        default_text (str): Fallback sample text used when no file is loaded.

    Dynamic attributes:
        _text        (str): The current working text.
        _source      (str): Label describing where the text came from.
        _last_report (str): The last generated report string.
    """

    default_text: str = _SAMPLE_TEXT   # static attribute

    def __init__(self) -> None:
        """Initialise the session with the built-in sample text."""
        self._text: str        = self.__class__.default_text
        self._source: str      = "built-in sample"
        self._last_report: str = ""

    # ── Properties ────────────────────────────────────────────

    @property
    def text(self) -> str:
        """str: Current working text (read-only from outside)."""
        return self._text

    @property
    def source(self) -> str:
        """str: Label of the text source."""
        return self._source

    @property
    def last_report(self) -> str:
        """str: Most recently generated report."""
        return self._last_report

    # ── Methods ───────────────────────────────────────────────

    def load_from_file(self, filepath: str) -> None:
        """
        Load text from a UTF-8 file into the session.

        Args:
            filepath: Path to the source text file.

        Raises:
            FileNotFoundError: If the file does not exist.
            OSError:           If the file cannot be read.
        """
        with open(filepath, "r", encoding="utf-8") as fh:
            self._text   = fh.read()
            self._source = filepath
        print(f"  [OK] Loaded {len(self._text)} characters from '{filepath}'.")

    def load_sample(self) -> None:
        """Reset the session text to the built-in sample."""
        self._text   = self.__class__.default_text
        self._source = "built-in sample"
        print("  [OK] Sample text loaded.")

    def build_report(self, replace_char: str, guid_string: str) -> str:
        """
        Generate the full analysis report (general + individual sections).

        Args:
            replace_char: Character to substitute for spaces (individual task 1).
            guid_string:  String to validate as GUID (individual task 2).

        Returns:
            str: Combined report string.
        """
        general    = build_general_report(self._text)
        individual = build_individual_report(self._text, replace_char, guid_string)
        self._last_report = "\n\n".join([
            f"Source: {self._source}",
            general,
            individual,
        ])
        return self._last_report

    def __str__(self) -> str:
        """Return a brief session description."""
        return f"TextAnalysisSession(source='{self._source}', chars={len(self._text)})"

    def __repr__(self) -> str:
        """Return developer representation."""
        return (
            f"TextAnalysisSession(source={self._source!r}, "
            f"text_len={len(self._text)})"
        )


# ─────────────────────────────────────────────
#  Menu helpers
# ─────────────────────────────────────────────

def _print_header() -> None:
    """Print the application title banner."""
    print("\n" + "═" * 49)
    print("  📄  Text Analysis App  —  Task 2  (Variant 4)")
    print("═" * 49)


def _print_menu(session: TextAnalysisSession) -> None:
    """
    Print the main interactive menu showing the active text source.

    Args:
        session: Current TextAnalysisSession instance.
    """
    print(f"\n  Active text: {session.source}  ({len(session.text)} chars)")
    print("""
  ┌─────────────────────────────────────────────────┐
  │  1. Use built-in sample text                    │
  │  2. Load text from file                         │
  │  3. View current text                           │
  │─────────────────────────────────────────────────│
  │  4. Run full analysis & show report             │
  │  5. Save last report to file                    │
  │  6. Archive result file (ZIP)                   │
  │  7. Show ZIP archive info                       │
  │─────────────────────────────────────────────────│
  │  0. Back to main menu / exit task               │
  └─────────────────────────────────────────────────┘""")


# ─────────────────────────────────────────────
#  Action handlers
# ─────────────────────────────────────────────

def _handle_load_sample(session: TextAnalysisSession) -> None:
    """Load the built-in sample text."""
    session.load_sample()


def _handle_load_file(session: TextAnalysisSession) -> None:
    """Ask the user for a file path and load its content."""
    path = input_filepath("  Enter path to text file: ", must_exist=True)
    try:
        session.load_from_file(path)
    except OSError as exc:
        print(f"  [!] Cannot read file: {exc}")


def _handle_view_text(session: TextAnalysisSession) -> None:
    """Print the current working text to stdout."""
    print(f"\n  {'─'*56}")
    print(f"  Text ({len(session.text)} chars):")
    print(f"  {'─'*56}")
    # Print at most 1000 characters to avoid flooding the console
    preview = session.text[:1000]
    print(f"  {preview}{'  [... truncated]' if len(session.text) > 1000 else ''}")
    print(f"  {'─'*56}")


def _handle_run_analysis(session: TextAnalysisSession) -> None:
    """Prompt for required inputs, run analysis, and print the report."""
    print("\n  ── Analysis parameters ─────────────────────────")
    replace_char = input_single_char(
        "  [Task 1] Character to replace spaces with: "
    )
    guid_string = input_non_empty_str(
        "  [Task 2] String to validate as GUID: "
    )
    report = session.build_report(replace_char, guid_string)
    print("\n" + report)


def _handle_save_report(session: TextAnalysisSession) -> None:
    """Save the last generated report to a text file."""
    if not session.last_report:
        print("  [!] No report yet. Please run analysis first (option 4).")
        return
    try:
        save_report(session.last_report, _RESULT_FILE)
    except OSError as exc:
        print(f"  [!] {exc}")


def _handle_archive(session: TextAnalysisSession) -> None:
    """Archive the result file into a ZIP archive."""
    if not os.path.exists(_RESULT_FILE):
        print(f"  [!] Result file '{_RESULT_FILE}' not found. Save the report first (option 5).")
        return
    try:
        archive_file(_RESULT_FILE, _ZIP_FILE)
    except (FileNotFoundError, OSError) as exc:
        print(f"  [!] {exc}")


def _handle_zip_info(_session: TextAnalysisSession) -> None:
    """Display metadata about the ZIP archive."""
    try:
        print_archive_info(_ZIP_FILE)
    except (FileNotFoundError, Exception) as exc:
        print(f"  [!] {exc}")


# ─────────────────────────────────────────────
#  Main entry point
# ─────────────────────────────────────────────

def main() -> None:
    """
    Entry point for Task 2: interactive text analysis application.

    Creates a TextAnalysisSession and runs an interactive menu loop
    allowing the user to load text, run general and individual analyses,
    save the report to a file, and archive it using zipfile.
    """
    session = TextAnalysisSession()
    _print_header()

    handlers = {
        1: _handle_load_sample,
        2: _handle_load_file,
        3: _handle_view_text,
        4: _handle_run_analysis,
        5: _handle_save_report,
        6: _handle_archive,
        7: _handle_zip_info,
    }
    valid_choices = list(handlers.keys()) + [0]

    while True:
        _print_menu(session)
        choice = input_menu_choice("  Your choice: ", valid_choices)

        if choice == 0:
            print("  Returning to main menu...\n")
            break

        try:
            handlers[choice](session)
        except KeyboardInterrupt:
            print("\n  [!] Interrupted.")
        except Exception as exc:
            print(f"  [!] Unexpected error: {exc}")


if __name__ == "__main__":
    main()
