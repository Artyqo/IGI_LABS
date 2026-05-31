# ╔═══════════════════════════════════════════════════════════╗
# ║  Program: Business-logic operations for history catalog.  ║
# ║  LR4: Files, classes, serializers, regex, std libraries.  ║
# ║  Version: 1.0                                             ║
# ║  Developer: Borisov A.V.                                  ║
# ║  Date: 2026-05-06                                         ║
# ╚═══════════════════════════════════════════════════════════╝

from models import HistoryCatalog, HistoryEvent


# ─────────────────────────────────────────────
#  Filtering
# ─────────────────────────────────────────────

def filter_by_century(catalog: HistoryCatalog, century: int) -> list:
    """
    Return all events from the catalog that belong to the given century.

    Args:
        catalog: HistoryCatalog to search in.
        century: Target century number (e.g. 20 for 1901-2000).

    Returns:
        list: Possibly empty list of matching HistoryEvent objects.
    """
    return catalog.get_by_century(century)


def filter_by_keyword(catalog: HistoryCatalog, keyword: str) -> list:
    """
    Return all events whose description contains the keyword (case-insensitive).

    Args:
        catalog: HistoryCatalog to search in.
        keyword: Substring to look for in event descriptions.

    Returns:
        list: Possibly empty list of matching HistoryEvent objects.
    """
    return catalog.search_by_keyword(keyword)


# ─────────────────────────────────────────────
#  Sorting
# ─────────────────────────────────────────────

def sort_events_by_year(catalog: HistoryCatalog, descending: bool = False) -> list:
    """
    Return all events sorted by year.

    Args:
        catalog:    HistoryCatalog to read from.
        descending: If True — newest first; otherwise oldest first.

    Returns:
        list: Sorted list of HistoryEvent objects.
    """
    return catalog.sort_by_year(reverse=descending)


# ─────────────────────────────────────────────
#  Display helpers
# ─────────────────────────────────────────────

def _divider(width: int = 70) -> str:
    """Return a horizontal divider string of the given width."""
    return "─" * width


def print_events(events: list, title: str = "Events") -> None:
    """
    Pretty-print a list of HistoryEvent objects to stdout.

    Args:
        events: List of HistoryEvent objects to display.
        title:  Section heading shown above the list.
    """
    print(f"\n  {'─'*60}")
    print(f"  {title}")
    print(f"  {'─'*60}")
    if not events:
        print("  (no events found)")
    else:
        for idx, event in enumerate(events, start=1):
            print(f"  {idx:>3}. {event}")
    print(f"  {'─'*60}")


def print_event_detail(event: HistoryEvent) -> None:
    """
    Print a detailed view of a single event with all its attributes.

    Args:
        event: The HistoryEvent (or subclass) to display.
    """
    print(f"\n  {'─'*60}")
    print(f"  Event detail")
    print(f"  {'─'*60}")
    print(f"  Year       : {event.year}")
    print(f"  Century    : {event.get_century()}")
    print(f"  Location   : {event.location}")
    print(f"  Description: {event.description}")
    # Display note if the event is an AnnotatedEvent
    note = getattr(event, "note", None)
    if note:
        print(f"  Note       : {note}")
    print(f"  {'─'*60}")


# ─────────────────────────────────────────────
#  CRUD
# ─────────────────────────────────────────────

def add_event_to_catalog(
    catalog: HistoryCatalog,
    year: int,
    description: str,
    location: str = "Belarus",
    note: str = "",
) -> HistoryEvent:
    """
    Create a new event and add it to the catalog.

    If 'note' is non-empty, an AnnotatedEvent is created; otherwise a plain
    HistoryEvent.

    Args:
        catalog:     Target HistoryCatalog.
        year:        Year of the event.
        description: Description text.
        location:    Location name.
        note:        Optional annotation (creates AnnotatedEvent if provided).

    Returns:
        HistoryEvent: The newly created and added event instance.
    """
    from models import AnnotatedEvent  # local import to avoid circular issues

    if note.strip():
        event = AnnotatedEvent(year, description, location, note)
    else:
        event = HistoryEvent(year, description, location)
    catalog.add_event(event)
    return event


def remove_event_by_index(catalog: HistoryCatalog, index: int) -> HistoryEvent:
    """
    Remove an event from the catalog by its 1-based display index.

    Args:
        catalog: Target HistoryCatalog.
        index:   1-based position of the event to remove.

    Returns:
        HistoryEvent: The removed event.

    Raises:
        IndexError: If index is out of range.
    """
    events = catalog.all_events()
    if index < 1 or index > len(events):
        raise IndexError(
            f"Index {index} is out of range (catalog has {len(events)} events)."
        )
    event = events[index - 1]
    catalog._events.remove(event)   # direct access; catalog has no public remove yet
    return event


def get_sample_data() -> list:
    """
    Return a hard-coded list of sample Belarusian history events for demo purposes.

    Returns:
        list: List of dicts, each with keys 'year', 'description', 'location'.
    """
    return [
        {"year": 862,  "description": "First mention of Polotsk in chronicles",        "location": "Polotsk"},
        {"year": 980,  "description": "Rogneda kidnapped by Vladimir of Kiev",          "location": "Polotsk"},
        {"year": 1067, "description": "Battle on the Nemiga River",                     "location": "Minsk"},
        {"year": 1242, "description": "Belarusian lands join the Grand Duchy of Lithuania", "location": "Novogrudok"},
        {"year": 1410, "description": "Battle of Grunwald — victory over the Teutonic Order", "location": "Grunwald"},
        {"year": 1517, "description": "Francysk Skaryna prints the first Belarusian book",   "location": "Prague"},
        {"year": 1569, "description": "Union of Lublin — formation of the Polish-Lithuanian Commonwealth", "location": "Lublin"},
        {"year": 1654, "description": "Russo-Polish War begins; Belarusian lands devastated", "location": "Belarus"},
        {"year": 1795, "description": "Third Partition of Poland; Belarus joins Russian Empire", "location": "Grodno"},
        {"year": 1812, "description": "Napoleon's army crosses Belarus during Russian campaign", "location": "Minsk"},
        {"year": 1863, "description": "Kastus Kalinowski leads the January Uprising",    "location": "Grodno"},
        {"year": 1918, "description": "Proclamation of the Belarusian People's Republic", "location": "Minsk"},
        {"year": 1919, "description": "Establishment of the Byelorussian Soviet Socialist Republic", "location": "Minsk"},
        {"year": 1941, "description": "Nazi Germany invades Belarus; start of occupation", "location": "Brest"},
        {"year": 1944, "description": "Operation Bagration liberates Belarus from Nazi occupation", "location": "Belarus"},
        {"year": 1945, "description": "Belarus becomes a founding member of the United Nations", "location": "San Francisco"},
        {"year": 1986, "description": "Chernobyl disaster — severe impact on Belarusian territory", "location": "Gomel region"},
        {"year": 1991, "description": "Belarus declares independence from the Soviet Union", "location": "Minsk"},
        {"year": 1994, "description": "First presidential election in independent Belarus", "location": "Minsk"},
        {"year": 2020, "description": "Mass protests following disputed presidential election", "location": "Minsk"},
    ]
