# ╔══════════════════════════════════════════════════════════════╗
# ║  Program: Geometric figures — base classes & Triangle.       ║
# ║  LR4: Files, classes, serializers, regex, std libraries.     ║
# ║  Version: 1.0                                                ║
# ║  Developer: Borisov A.V.                                     ║
# ║  Date: 2026-05-07                                            ║
# ╚══════════════════════════════════════════════════════════════╝

import math
from abc import ABC, abstractmethod
from typing import Tuple


# ─────────────────────────────────────────────
#  Mixin: provides string formatting capability
# ─────────────────────────────────────────────
class FigureInfoMixin:
    """Mixin that adds a formatted description method to geometric figures."""

    def describe(self) -> str:
        """
        Return a human-readable description of the figure using format().

        The method relies on the implementing class to provide:
            - figure_name() (classmethod)
            - color
            - specific parameters (overridden in subclasses)

        Returns:
            str: Formatted description string.
        """
        return "{name} цвета {color}".format(
            name=self.__class__.figure_name(),
            color=self.color,
        )


# ─────────────────────────────────────────────
#  Color class — property for color description
# ─────────────────────────────────────────────
class Color:
    """
    Represents a color with a human-readable name.

    Attributes:
        _name (str): Internal color name storage.
    """

    def __init__(self, color_name: str = "black"):
        """
        Initialize the color.

        Args:
            color_name: Name of the color (e.g., 'red', 'blue').
        """
        self._name = color_name.strip().lower()

    @property
    def name(self) -> str:
        """str: The color name (read/write)."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """
        Set a new color name.

        Args:
            value: New color name string.

        Raises:
            ValueError: If value is empty.
        """
        if not value.strip():
            raise ValueError("Color name cannot be empty.")
        self._name = value.strip().lower()

    def __str__(self) -> str:
        """Return the color name."""
        return self._name

    def __repr__(self) -> str:
        """Return developer representation."""
        return f"Color(name={self._name!r})"


# ─────────────────────────────────────────────
#  Abstract base class: GeometricFigure
# ─────────────────────────────────────────────
class GeometricFigure(ABC, FigureInfoMixin):
    """
    Abstract base class for all geometric figures.

    Static attribute:
        figure_type (str): Human-readable type name of the figure.

    Dynamic attributes:
        _color (Color): The fill color of the figure.
    """

    figure_type: str = "Фигура"

    def __init__(self, color: Color = None):
        """
        Initialize a geometric figure.

        Args:
            color: Color instance; defaults to black if not provided.
        """
        self._color = color if color is not None else Color("black")

    @property
    def color(self) -> str:
        """str: Current color name."""
        return self._color.name

    @color.setter
    def color(self, value: str) -> None:
        """
        Set the figure color.

        Args:
            value: New color name.
        """
        self._color.name = value

    @classmethod
    def figure_name(cls) -> str:
        """
        Class method that returns the figure type name.

        Returns:
            str: The figure type.
        """
        return cls.figure_type

    @abstractmethod
    def area(self) -> float:
        """
        Calculate and return the area of the figure.

        Returns:
            float: Area value.
        """

    @abstractmethod
    def vertices(self) -> list:
        """
        Return the list of (x, y) vertices for plotting.

        Returns:
            list: List of (x, y) coordinate tuples.
        """

    def __str__(self) -> str:
        """Return a user-friendly string representation using format()."""
        return "{}: area = {:.4f}".format(self.describe(), self.area())


# ─────────────────────────────────────────────
#  Triangle class — inherits from GeometricFigure
# ─────────────────────────────────────────────
class Triangle(GeometricFigure):
    """
    Triangle defined by two sides and the angle between them (in degrees).

    Static attributes:
        figure_type (str): 'Треугольник'.

    Dynamic attributes:
        _a (float):    First side length.
        _b (float):    Second side length.
        _angle_C (float): Angle between sides a and b (in degrees).
        _c (float):    Third side (calculated via law of cosines).
        _color (Color): Fill color.
    """

    figure_type: str = "Треугольник"

    def __init__(self, a: float, b: float, angle_C: float, color: str = "blue"):
        """
        Initialize a triangle.

        Args:
            a:       Length of side a (> 0).
            b:       Length of side b (> 0).
            angle_C: Angle between sides a and b, in degrees (0 < angle < 180).
            color:   Fill color name.

        Raises:
            ValueError: If any parameter is invalid.
        """
        super().__init__(Color(color))

        # Validate sides
        if a <= 0 or b <= 0:
            raise ValueError("Sides must be positive.")
        if angle_C <= 0 or angle_C >= 180:
            raise ValueError("Angle must be between 0 and 180 degrees.")

        self._a = a
        self._b = b
        self._angle_C = angle_C

        # Calculate third side via law of cosines
        angle_rad = math.radians(angle_C)
        self._c = math.sqrt(a**2 + b**2 - 2 * a * b * math.cos(angle_rad))

        # Check triangle inequality for the remaining sides
        if self._c <= 0 or a + b <= self._c or a + self._c <= b or b + self._c <= a:
            raise ValueError(
                "Invalid triangle: sides do not satisfy triangle inequality."
            )

    # ── Getters / setters via property ──────────────────────────

    @property
    def a(self) -> float:
        """float: Length of side a (read/write)."""
        return self._a

    @a.setter
    def a(self, value: float):
        """Set side a and recalculate side c."""
        if value <= 0:
            raise ValueError("Side a must be positive.")
        self._a = value
        self._recalc_c()

    @property
    def b(self) -> float:
        """float: Length of side b (read/write)."""
        return self._b

    @b.setter
    def b(self, value: float):
        """Set side b and recalculate side c."""
        if value <= 0:
            raise ValueError("Side b must be positive.")
        self._b = value
        self._recalc_c()

    @property
    def angle_C(self) -> float:
        """float: Angle between a and b in degrees (read/write)."""
        return self._angle_C

    @angle_C.setter
    def angle_C(self, value: float):
        """Set angle C and recalculate side c."""
        if value <= 0 or value >= 180:
            raise ValueError("Angle must be between 0 and 180 degrees.")
        self._angle_C = value
        self._recalc_c()

    @property
    def c(self) -> float:
        """float: Length of the third side (read-only, calculated)."""
        return self._c

    # ── Private helpers ─────────────────────────────────────────

    def _recalc_c(self) -> None:
        """Recalculate the third side using the law of cosines."""
        angle_rad = math.radians(self._angle_C)
        self._c = math.sqrt(
            self._a**2 + self._b**2 - 2 * self._a * self._b * math.cos(angle_rad)
        )
        if self._c <= 0:
            raise ValueError("Resulting third side is invalid (triangle may be degenerate).")

    # ── Abstract method implementations ─────────────────────────

    def area(self) -> float:
        """
        Calculate the area of the triangle.

        Uses formula: Area = 0.5 * a * b * sin(C).

        Returns:
            float: Area value.
        """
        return 0.5 * self._a * self._b * math.sin(math.radians(self._angle_C))

    def vertices(self) -> list:
        """
        Return the three vertices of the triangle for plotting.

        Vertices are positioned as:
            - A at origin (0, 0)
            - B along the x-axis at (a, 0)
            - C calculated from angle C and side b

        Returns:
            list: List of three (x, y) tuples.
        """
        angle_rad = math.radians(self._angle_C)
        # Vertex A at origin
        ax, ay = 0.0, 0.0
        # Vertex B at the end of side a along x-axis
        bx, by = self._a, 0.0
        # Vertex C: from B, go back along side b at angle C
        cx = self._b * math.cos(angle_rad)
        cy = self._b * math.sin(angle_rad)

        return [(ax, ay), (bx, by), (cx, cy)]

    # ── String representation using format() ────────────────────

    def describe(self) -> str:
        """
        Return a formatted description with all parameters.

        Uses the format() method as required.

        Returns:
            str: Formatted description.
        """
        return (
            "{name} {color} цвета: "
            "a = {a:.2f}, b = {b:.2f}, c = {c:.2f}, "
            "угол C = {angle:.2f}°".format(
                name=self.__class__.figure_name(),
                color=self.color,
                a=self._a,
                b=self._b,
                c=self._c,
                angle=self._angle_C,
            )
        )

    # ── Magic methods ───────────────────────────────────────────

    def __str__(self) -> str:
        """Return user-friendly string."""
        return "{}; площадь = {:.4f}".format(self.describe(), self.area())

    def __repr__(self) -> str:
        """Return developer representation."""
        return (
            "Triangle(a={a!r}, b={b!r}, angle_C={angle!r}, "
            "color={color!r})".format(
                a=self._a, b=self._b, angle=self._angle_C, color=self.color
            )
        )