# ╔═══════════════════════════════════════════════════════════╗
# ║  Program: Classes for Belarusian history events catalog.  ║
# ║  LR4: Files, classes, serializers, regex, std libraries.  ║
# ║  Version: 1.0                                             ║
# ║  Developer: Borisov A.V.                                  ║
# ║  Date: 2026-05-06                                         ║
# ╚═══════════════════════════════════════════════════════════╝

from abc import ABC, abstractmethod


# ─────────────────────────────────────────────
#  Mixin: provides search capability to a class
# ─────────────────────────────────────────────
class SearchMixin:
    """Mixin that adds keyword search over catalog records."""

    def search_by_keyword(self, keyword: str) -> list:
        """
        Search events whose description contains the given keyword (case-insensitive).

        Args:
            keyword: Word or phrase to look for inside event descriptions.

        Returns:
            list: List of HistoryEvent objects matching the keyword.
        """
        keyword_lower = keyword.strip().lower()
        return [e for e in self._events if keyword_lower in e.description.lower()]


# ─────────────────────────────────────────────
#  Mixin: provides sorting capability
# ─────────────────────────────────────────────
class SortMixin:
    """Mixin that adds sorting capability over catalog records."""

    def sort_by_year(self, reverse: bool = False) -> list:
        """
        Return events sorted by year.

        Args:
            reverse: If True — sort descending, otherwise ascending.

        Returns:
            list: Sorted list of HistoryEvent objects.
        """
        return sorted(self._events, key=lambda e: e.year, reverse=reverse)


# ─────────────────────────────────────────────
#  Abstract base: GeographicRecord
# ─────────────────────────────────────────────
class GeographicRecord(ABC):
    """Abstract base class for any record tied to a place and time."""

    # Static attribute — shared by all instances of all subclasses
    record_type: str = "generic"

    @abstractmethod
    def get_summary(self) -> str:
        """
        Return a short human-readable summary of the record.

        Returns:
            str: Summary string.
        """

    @abstractmethod
    def get_century(self) -> int:
        """
        Return the century (1-based) this record belongs to.

        Returns:
            int: Century number, e.g. 20 for years 1901-2000.
        """


# ─────────────────────────────────────────────
#  Core entity: HistoryEvent
# ─────────────────────────────────────────────
class HistoryEvent(GeographicRecord):
    """
    Represents a single historical event in Belarusian history.

    Static attributes:
        record_type (str): Identifies the kind of record.
        _count (int):      Tracks total number of created instances.

    Dynamic attributes:
        _year (int):        Year of the event.
        _description (str): Description of the event.
        _location (str):    Location where the event took place.
    """

    # Static attribute — counts instances across the class
    record_type: str = "history_event"
    _count: int = 0

    def __init__(self, year: int, description: str, location: str = "Belarus") -> None:
        """
        Initialise a HistoryEvent instance.

        Args:
            year:        Year of the event (any integer, negative = BCE).
            description: Short text describing the event.
            location:    Place name; defaults to "Belarus".
        """
        self._year = year
        self._description = description
        self._location = location
        HistoryEvent._count += 1   # dynamic update of static counter

    # ── Getters / setters via property ────────────────────────────

    @property
    def year(self) -> int:
        """int: Year of the event (read/write)."""
        return self._year

    @year.setter
    def year(self, value: int) -> None:
        """
        Set the year of the event.

        Args:
            value: New year value.

        Raises:
            ValueError: If value is not an integer.
        """
        if not isinstance(value, int):
            raise ValueError("Year must be an integer.")
        self._year = value

    @property
    def description(self) -> str:
        """str: Description of the event (read/write)."""
        return self._description

    @description.setter
    def description(self, value: str) -> None:
        """
        Set the description of the event.

        Args:
            value: New description string.

        Raises:
            ValueError: If value is empty or not a string.
        """
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Description must be a non-empty string.")
        self._description = value.strip()

    @property
    def location(self) -> str:
        """str: Location of the event (read/write)."""
        return self._location

    @location.setter
    def location(self, value: str) -> None:
        """
        Set the location of the event.

        Args:
            value: New location string.

        Raises:
            ValueError: If value is empty or not a string.
        """
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Location must be a non-empty string.")
        self._location = value.strip()

    # ── Class method ──────────────────────────────────────────────

    @classmethod
    def get_count(cls) -> int:
        """
        Return the total number of HistoryEvent instances created.

        Returns:
            int: Instance counter.
        """
        return cls._count

    # ── Abstract method implementations ──────────────────────────

    def get_summary(self) -> str:
        """
        Return a formatted one-line summary of this event.

        Returns:
            str: Summary in the format 'YEAR | Location | Description'.
        """
        return f"{self._year:>6} | {self._location:<20} | {self._description}"

    def get_century(self) -> int:
        """
        Calculate the century this event belongs to.

        Returns:
            int: Century number (positive integer).
        """
        if self._year > 0:
            return (self._year - 1) // 100 + 1
        # For BCE years return century as negative
        return (self._year) // 100

    # ── Magic (dunder) methods ────────────────────────────────────

    def __str__(self) -> str:
        """Return a user-friendly string representation."""
        return (
            f"[{self.get_century()} cent.] "
            f"{self._year} — {self._description} ({self._location})"
        )

    def __repr__(self) -> str:
        """Return an unambiguous developer representation."""
        return (
            f"HistoryEvent(year={self._year!r}, "
            f"description={self._description!r}, "
            f"location={self._location!r})"
        )

    def __eq__(self, other: object) -> bool:
        """Two events are equal if year, description and location all match."""
        if not isinstance(other, HistoryEvent):
            return NotImplemented
        return (
            self._year == other._year
            and self._description == other._description
            and self._location == other._location
        )

    def __lt__(self, other: "HistoryEvent") -> bool:
        """Support sorting by year."""
        if not isinstance(other, HistoryEvent):
            return NotImplemented
        return self._year < other._year

    def __hash__(self) -> int:
        """Make HistoryEvent usable in sets and as dict keys."""
        return hash((self._year, self._description, self._location))

    def to_dict(self) -> dict:
        """
        Serialise the event to a plain dictionary.

        Returns:
            dict: Keys — 'year', 'description', 'location'.
        """
        return {
            "year": self._year,
            "description": self._description,
            "location": self._location,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "HistoryEvent":
        """
        Deserialise a HistoryEvent from a plain dictionary.

        Args:
            data: Dict with keys 'year', 'description', and optionally 'location'.

        Returns:
            HistoryEvent: New instance populated from data.
        """
        return cls(
            year=int(data["year"]),
            description=data["description"],
            location=data.get("location", "Belarus"),
        )


# ─────────────────────────────────────────────
#  Extended entity: AnnotatedEvent (inheritance)
# ─────────────────────────────────────────────
class AnnotatedEvent(HistoryEvent):
    """
    HistoryEvent extended with an author note / source annotation.

    Inherits all attributes and methods from HistoryEvent.
    Adds:
        _note (str): Extra annotation or source reference.
    """

    record_type: str = "annotated_event"

    def __init__(
        self, year: int, description: str, location: str = "Belarus", note: str = ""
    ) -> None:
        """
        Initialise an AnnotatedEvent.

        Args:
            year:        Year of the event.
            description: Short text describing the event.
            location:    Place name.
            note:        Optional annotation / source reference.
        """
        super().__init__(year, description, location)   # explicit super() call
        self._note = note

    @property
    def note(self) -> str:
        """str: Annotation text (read/write)."""
        return self._note

    @note.setter
    def note(self, value: str) -> None:
        """
        Set the annotation text.

        Args:
            value: New note string.
        """
        self._note = str(value)

    def get_summary(self) -> str:
        """
        Return summary including the annotation.

        Returns:
            str: Summary string with note appended.
        """
        base = super().get_summary()
        return f"{base} | Note: {self._note}" if self._note else base

    def __str__(self) -> str:
        """Return user-friendly string, appending note if present."""
        base = super().__str__()
        return f"{base} [note: {self._note}]" if self._note else base

    def to_dict(self) -> dict:
        """
        Serialise to dict, including 'note' field.

        Returns:
            dict: Parent dict extended with key 'note'.
        """
        data = super().to_dict()
        data["note"] = self._note
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "AnnotatedEvent":
        """
        Deserialise an AnnotatedEvent from a dictionary.

        Args:
            data: Dict with keys 'year', 'description', 'location', 'note'.

        Returns:
            AnnotatedEvent: New instance.
        """
        return cls(
            year=int(data["year"]),
            description=data["description"],
            location=data.get("location", "Belarus"),
            note=data.get("note", ""),
        )


# ─────────────────────────────────────────────
#  Catalog: HistoryCatalog (uses both mixins)
# ─────────────────────────────────────────────
class HistoryCatalog(SearchMixin, SortMixin):
    """
    Container for a collection of HistoryEvent objects.

    Uses SearchMixin and SortMixin for extended query capabilities.

    Attributes:
        _events (list): Internal list of HistoryEvent instances.
    """

    def __init__(self) -> None:
        """Initialise an empty catalog."""
        self._events: list[HistoryEvent] = []

    # ── Polymorphic add ───────────────────────────────────────────

    def add_event(self, event: HistoryEvent) -> None:
        """
        Add a HistoryEvent (or any subclass) to the catalog.

        Args:
            event: HistoryEvent or AnnotatedEvent instance to add.

        Raises:
            TypeError: If event is not a HistoryEvent instance.
        """
        if not isinstance(event, HistoryEvent):
            raise TypeError("Only HistoryEvent instances can be added.")
        self._events.append(event)

    def get_by_century(self, century: int) -> list:
        """
        Return all events belonging to the given century.

        Args:
            century: Century number, e.g. 20 for the 20th century.

        Returns:
            list: Filtered list of HistoryEvent objects.
        """
        return [e for e in self._events if e.get_century() == century]

    def all_events(self) -> list:
        """
        Return a copy of all events in the catalog.

        Returns:
            list: All HistoryEvent objects.
        """
        return list(self._events)

    def clear(self) -> None:
        """Remove all events from the catalog."""
        self._events.clear()

    # ── Magic methods ─────────────────────────────────────────────

    def __len__(self) -> int:
        """Return the number of events in the catalog."""
        return len(self._events)

    def __iter__(self):
        """Allow iteration over the catalog directly."""
        return iter(self._events)

    def __contains__(self, event: HistoryEvent) -> bool:
        """Support 'in' operator for membership test."""
        return event in self._events

    def __str__(self) -> str:
        """Return a brief description of the catalog."""
        return f"HistoryCatalog({len(self._events)} events)"

    def __repr__(self) -> str:
        """Return developer representation."""
        return f"HistoryCatalog(events={self._events!r})"
