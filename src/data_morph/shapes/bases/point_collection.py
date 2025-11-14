"""Base class for shapes that are composed of points."""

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


class PointCollection(Shape):
    """
    Class representing a shape formed by a collection of points.

    Parameters
    ----------
    *points : Iterable[numbers.Number]
        An iterable of (x, y) values representing an arrangement of points.
    """

    def __init__(self, *points: Iterable[Number]) -> None:
        """Initialize the PointCollection with given points."""
        self.points = np.array([np.array(p) for p in points])

    def __repr__(self) -> str:
        """Return string representation of the point collection."""
        return f"PointCollection({', '.join(str(p.tolist()) for p in self.points)})"

    def distance(self, x: Number, y: Number) -> float:
        """
        Calculate the minimum distance from the points of this shape
        to a point (x, y).

        Parameters
        ----------
        x, y : numbers.Number
            Coordinates of a point in 2D space.

        Returns
        -------
        float
            The minimum distance from the points of this shape
            to the point (x, y).
        """
        target = np.array([x, y])
        distances = np.sqrt(np.sum((self.points - target)**2, axis=1))
        return float(np.min(distances))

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
        
        x_coords = self.points[:, 0]
        y_coords = self.points[:, 1]
        ax.scatter(x_coords, y_coords)
        return ax
