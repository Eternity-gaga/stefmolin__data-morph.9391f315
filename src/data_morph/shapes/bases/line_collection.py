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
        # check that lines with the same starting and ending points raise an error
        for line in lines:
            if np.allclose(*line):
                raise ValueError(f'Line {line} has the same start and end point')

        self.lines = np.array(lines)
        """Iterable[Iterable[numbers.Number]]: An iterable
        of two (x, y) pairs representing the endpoints of a line."""

    def __repr__(self) -> str:
        return self._recursive_repr('lines')

    def distance(self, x: Number, y: Number) ->float:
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
        min_distance = np.inf
    
        for line in self.lines:
            # Get start and end points of the line segment
            p1, p2 = np.array(line[0]), np.array(line[1])
        
            # Vector from p1 to p2
            line_vec = p2 - p1
            # Vector from p1 to the point
            point_vec = point - p1
        
            # Calculate projection of point_vec onto line_vec
            line_length = np.dot(line_vec, line_vec)
            if line_length == 0:  # Shouldn't happen due to __init__ check
                continue
            
            projection = np.dot(point_vec, line_vec) / line_length
            projection = np.clip(projection, 0, 1)  # Clamp to line segment
        
            # Find closest point on line segment to the point
            closest_point = p1 + projection * line_vec
        
            # Calculate distance to closest point
            dist = np.linalg.norm(point - closest_point)
        
            if dist < min_distance:
                min_distance = dist
            
        return float(min_distance)

    @plot_with_custom_style
    def plot(self, ax: Axes | None = None) -> Axes:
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
        if not ax:
            fig, ax = plt.subplots(layout='constrained')
            fig.get_layout_engine().set(w_pad=0.2, h_pad=0.2)
        _ = ax.axis('equal')
        for start, end in self.lines:
            ax.plot(*list(zip(start, end)), 'k-')
        return ax
