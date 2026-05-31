# ╔═══════════════════════════════════════════════════════════╗
# ║  Program: Interactive Belarusian history catalog app.     ║
# ║  LR4: Files, classes, serializers, regex, std libraries.  ║
# ║  Version: 1.0                                             ║
# ║  Developer: Borisov A.V.                                  ║
# ║  Date: 2026-05-06                                         ║
# ╚═══════════════════════════════════════════════════════════╝

import sys
import os

# Add the task1 directory itself to the path so sibling modules resolve
sys.path.insert(0, os.path.dirname(__file__))

from models import HistoryCatalog
from file_csv import load_catalog_csv, save_catalog_csv
from file_pickle import load_catalog_pickle, save_catalog_pickle
from operations import (
    add_event_to_catalog,
    filter_by_century,
    filter_by_keyword,
    get_sample_data,
    print_event_detail,
    print_events,
    remove_event_by_index,
    sort_events_by_year,
)
from validation import (
    confirm,
    input_century,
    input_int,
    input_menu_choice,
    input_non_empty_str,
    input_year,
)

# ── File paths used by this task ──────────────────────────────
_CSV_PATH    = "history_events.csv"
_PICKLE_PATH = "history_events.pkl"


# ─────────────────────────────────────────────
#  Menu rendering helpers
# ─────────────────────────────────────────────

def _print_header() -> None:
    """Print the application title banner."""
    print("\n" + "═" * 45)
    print("  📜  Belarusian History Catalog  —  Task 1")
    print("═" * 45)


def _print_menu() -> None:
    """Print the main interactive menu."""
    print("""
  ┌─────────────────────────────────────────────────┐
  │  1. Load sample data                            │
  │  2. Add new event                               │
  │  3. Remove event                                │
  │  4. View all events                             │
  │  5. Filter events by century                    │
  │─────────────────────────────────────────────────│
  │  6. Save to CSV                                 │
  │  7. Load from CSV                               │
  │  8. Save to Pickle                              │
  │  9. Load from Pickle                            │
  │─────────────────────────────────────────────────│
  │  0. Back to main menu / exit task               │
  └─────────────────────────────────────────────────┘""")


# ─────────────────────────────────────────────
#  Action handlers
# ─────────────────────────────────────────────

def _handle_load_sample(catalog: HistoryCatalog) -> None:
    """Populate the catalog with built-in sample events."""
    if len(catalog) > 0:
        if not confirm("  Catalog already has data. Overwrite?"):
            return
        catalog.clear()
    for data in get_sample_data():
        add_event_to_catalog(catalog, **data)
    print(f"  [OK] Loaded {len(catalog)} sample events.")


def _handle_add_event(catalog: HistoryCatalog) -> None:
    """Prompt the user for event fields and add a new event to the catalog."""
    print("\n  ── Add new event ──────────────────────────")
    year        = input_year("  Year (non-zero integer): ")
    description = input_non_empty_str("  Description            : ")
    location    = input_non_empty_str("  Location [Belarus]     : ") or "Belarus"
    note        = input("  Note (optional, press Enter to skip): ").strip()

    event = add_event_to_catalog(catalog, year, description, location, note)
    print(f"  [OK] Event added: {event}")


def _handle_remove_event(catalog: HistoryCatalog) -> None:
    """Display the catalog and prompt the user to remove an event by number."""
    if not catalog:
        print("  [!] Catalog is empty.")
        return
    print_events(catalog.all_events(), title="Select event to remove")
    idx = input_int("  Enter event number to remove: ", min_val=1, max_val=len(catalog))
    try:
        removed = remove_event_by_index(catalog, idx)
        print(f"  [OK] Removed: {removed}")
    except IndexError as exc:
        print(f"  [!] {exc}")


def _handle_view_all(catalog: HistoryCatalog) -> None:
    """Display all events currently in the catalog."""
    print_events(catalog.all_events(), title=f"All events  ({len(catalog)} total)")


def _handle_filter_century(catalog: HistoryCatalog) -> None:
    """Prompt for a century and display matching events."""
    century = input_century("  Enter century number (e.g. 20 for XX cent.): ")
    results = filter_by_century(catalog, century)
    print_events(results, title=f"Events of the {century}th century  ({len(results)} found)")


def _handle_save_csv(catalog: HistoryCatalog) -> None:
    """Save the catalog to a CSV file."""
    if not catalog:
        print("  [!] Catalog is empty — nothing to save.")
        return
    try:
        save_catalog_csv(catalog, _CSV_PATH)
    except OSError as exc:
        print(f"  [!] Error: {exc}")


def _handle_load_csv(catalog: HistoryCatalog) -> None:
    """Load events from a CSV file into the catalog."""
    if len(catalog) > 0:
        if not confirm("  This will replace current data. Continue?"):
            return
    try:
        loaded = load_catalog_csv(_CSV_PATH)
        catalog.clear()
        for event in loaded:
            catalog.add_event(event)
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"  [!] Error: {exc}")


def _handle_save_pickle(catalog: HistoryCatalog) -> None:
    """Save the catalog to a pickle file."""
    if not catalog:
        print("  [!] Catalog is empty — nothing to save.")
        return
    try:
        save_catalog_pickle(catalog, _PICKLE_PATH)
    except (OSError, Exception) as exc:
        print(f"  [!] Error: {exc}")


def _handle_load_pickle(catalog: HistoryCatalog) -> None:
    """Load the catalog from a pickle file."""
    if len(catalog) > 0:
        if not confirm("  This will replace current data. Continue?"):
            return
    try:
        loaded = load_catalog_pickle(_PICKLE_PATH)
        catalog.clear()
        for event in loaded:
            catalog.add_event(event)
    except (FileNotFoundError, TypeError, OSError, Exception) as exc:
        print(f"  [!] Error: {exc}")


# ─────────────────────────────────────────────
#  Main entry point
# ─────────────────────────────────────────────

def main() -> None:
    """
    Entry point for Task 1: interactive Belarusian history catalog.

    Creates an in-memory HistoryCatalog and runs an interactive menu loop,
    allowing the user to add, remove, search, filter, sort, and serialise
    historical events.
    """
    catalog = HistoryCatalog()
    _print_header()

    # Map menu choices to (handler_function, requires_catalog_arg)
    handlers = {
        1:  _handle_load_sample,
        2:  _handle_add_event,
        3:  _handle_remove_event,
        4:  _handle_view_all,
        5:  _handle_filter_century,
        6:  _handle_save_csv,
        7: _handle_load_csv,
        8: _handle_save_pickle,
        9: _handle_load_pickle,
    }
    valid_choices = list(handlers.keys()) + [0]

    while True:
        _print_menu()
        choice = input_menu_choice("  Your choice: ", valid_choices)

        if choice == 0:
            print("  Returning to main menu...\n")
            break

        handler = handlers[choice]
        try:
            handler(catalog)
        except KeyboardInterrupt:
            print("\n  [!] Interrupted.")
        except Exception as exc:
            print(f"  [!] Unexpected error: {exc}")

if __name__ == "__main__":
    main()