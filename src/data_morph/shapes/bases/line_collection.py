"""Base class for shapes that are composed of lines."""

from __future__ import annotations

from typing import TYPE_CHECKING

import matplotlib.pyplot as plt
import numpy as np

from ...plotting.style import plot_with_custom_style
from .shape import Shape

if TYPE_CHECKING:
    from collections.abc import Iterable
    from numbers import Number

    from matplotlib.axes import Axes


class LineCollection(Shape):
    """
    Class representing a shape consisting of one or more lines.

    Parameters
    ----------
    *lines : Iterable[Iterable[numbers.Number]]
        An iterable of two (x, y) pairs representing the endpoints
        of a line.
    """

    def __init__(self, *lines: Iterable[Iterable[Number]]) -> None:
        self.lines = [np.array(line, dtype=float) for line in lines]

    def __repr__(self) -> str:
        lines_str = ", ".join(str(line.tolist()) for line in self.lines)
        return f"LineCollection({lines_str})"

    def distance(self, x: Number, y: Number) -> float:
        """
        Calculate the minimum distance from the lines of this shape
        to a point (x, y).

        Parameters
        ----------
        x, y : numbers.Number
            Coordinates of a point in 2D space.

        Returns
        -------
        float
            The minimum distance from the lines of this shape to the
            point (x, y).

        Notes
        -----
        Implementation based on `this Stack Overflow answer`_.

        .. _this Stack Overflow answer: https://stackoverflow.com/a/58781995
        """
        point = np.array([x, y])
        min_distance = float('inf')
        
        for line in self.lines:
            # Line segment points
            a = line[0]
            b = line[1]
            
            # Vector AB
            ab = b - a
            # Vector AP
            ap = point - a
            
            # Projection of AP onto AB
            projection = np.dot(ap, ab) / np.dot(ab, ab)
            
            if projection < 0:  # Closest to point A
                distance = np.linalg.norm(point - a)
            elif projection > 1:  # Closest to point B
                distance = np.linalg.norm(point - b)
            else:  # Closest to projection point on AB
                distance = np.linalg.norm(ap - projection * ab)
                
            if distance < min_distance:
                min_distance = distance
                
        return min_distance

    @plot_with_custom_style
    def plot(self, ax: (Axes | None) = None) -> Axes:
        """
        Plot the shape.

        Parameters
        ----------
        ax : matplotlib.axes.Axes, optional
            An optional :class:`~matplotlib.axes.Axes` object to plot on.

        Returns
        -------
        matplotlib.axes.Axes
            The :class:`~matplotlib.axes.Axes` object containing the plot.
        """
        if ax is None:
            ax = plt.gca()
            
        for line in self.lines:
            ax.plot(line[:, 0], line[:, 1], 'k-')
            
        return ax
