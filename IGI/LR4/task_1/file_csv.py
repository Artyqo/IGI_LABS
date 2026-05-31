# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: CSV serialization for Belarusian history catalog.  ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-06                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import csv
import os

from models import AnnotatedEvent, HistoryCatalog, HistoryEvent

# Column names used in the CSV file
_CSV_FIELDS = ["year", "description", "location", "note"]
_DEFAULT_PATH = "history_events.csv"


def save_catalog_csv(catalog: HistoryCatalog, filepath: str = _DEFAULT_PATH) -> None:
    """
    Save all events from a HistoryCatalog to a CSV file.

    Each row corresponds to one event. AnnotatedEvent rows include the 'note'
    field; plain HistoryEvent rows leave it empty.

    Args:
        catalog:  HistoryCatalog instance to serialise.
        filepath: Destination CSV file path (created or overwritten).

    Raises:
        OSError: If the file cannot be opened for writing.
    """
    try:
        with open(filepath, "w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=_CSV_FIELDS)
            writer.writeheader()
            for event in catalog:
                row = event.to_dict()
                # Ensure the 'note' key is always present
                row.setdefault("note", "")
                writer.writerow(row)
        print(f"  [OK] Catalog saved to CSV: {os.path.abspath(filepath)}")
    except OSError as exc:
        raise OSError(f"Cannot write CSV file '{filepath}': {exc}") from exc


def load_catalog_csv(filepath: str = _DEFAULT_PATH) -> HistoryCatalog:
    """
    Load events from a CSV file and return a populated HistoryCatalog.

    Rows with a non-empty 'note' column are loaded as AnnotatedEvent objects;
    the rest are loaded as plain HistoryEvent objects.

    Args:
        filepath: Path to the CSV file to read.

    Returns:
        HistoryCatalog: Catalog populated with events from the file.

    Raises:
        FileNotFoundError: If filepath does not exist.
        ValueError:        If a row contains an invalid year value.
        KeyError:          If required columns are missing from the CSV.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"CSV file not found: '{filepath}'")

    catalog = HistoryCatalog()
    try:
        with open(filepath, "r", newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            for line_num, row in enumerate(reader, start=2):   # start=2: row 1 is header
                try:
                    note = row.get("note", "").strip()
                    if note:
                        event = AnnotatedEvent.from_dict(row)
                    else:
                        event = HistoryEvent.from_dict(row)
                    catalog.add_event(event)
                except (KeyError, ValueError) as exc:
                    raise ValueError(
                        f"Invalid data on CSV line {line_num}: {exc}"
                    ) from exc
    except OSError as exc:
        raise OSError(f"Cannot read CSV file '{filepath}': {exc}") from exc

    print(f"  [OK] Loaded {len(catalog)} event(s) from CSV: {os.path.abspath(filepath)}")
    return catalog
