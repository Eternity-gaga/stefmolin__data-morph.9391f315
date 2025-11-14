"""Shapes that are circular in nature."""

from __future__ import annotations

from typing import TYPE_CHECKING

import matplotlib.pyplot as plt
import numpy as np

from ..plotting.style import plot_with_custom_style
from .bases.shape import Shape

if TYPE_CHECKING:
    from numbers import Number

    from matplotlib.axes import Axes

    from ..data.dataset import Dataset


class Circle(Shape):
    """
    Class representing a hollow circle.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.circles import Circle

        _ = Circle(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    radius : numbers.Number, optional
        The radius of the circle.
    """

    def __init__(self, dataset: Dataset, radius: Number | None = None) -> None:
        self.center: np.ndarray = dataset.data[['x', 'y']].mean().to_numpy()
        """numpy.ndarray: The (x, y) coordinates of the circle's center."""

        self.radius: Number = radius or dataset.data[['x', 'y']].std().mean() * 1.5
        """numbers.Number: The radius of the circle."""

    def __repr__(self) -> str:
        x, y = self.center
        return f'<{self.__class__.__name__} center={(float(x), float(y))} radius={self.radius}>'

    def distance(self, x: Number, y: Number) -> float:
        """
        Calculate the absolute distance between this circle's edge and a point (x, y).

        Parameters
        ----------
        x, y : numbers.Number
            Coordinates of a point in 2D space.

        Returns
        -------
        float
            The absolute distance between this circle's edge and the point (x, y).
        """
        return abs(
            self._euclidean_distance(self.center, np.array([x, y])) - self.radius
        )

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
        _ = ax.add_patch(plt.Circle(self.center, self.radius, ec='k', fill=False))
        _ = ax.autoscale()
        return ax


class Rings(Shape):
    """
    Class representing rings comprising multiple concentric circles.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.circles import Rings

        _ = Rings(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    num_rings : int, default 4
        The number of rings to include. Must be greater than 1.

    See Also
    --------
    Circle : The individual rings are represented as circles.
    """

    def __init__(self, dataset: Dataset, num_rings: int=4) ->None:
        self.center: np.ndarray = dataset.data[['x', 'y']].mean().to_numpy()
        """numpy.ndarray: The (x, y) coordinates of the rings' center."""

        base_radius = dataset.data[['x', 'y']].std().mean() * 1.5
        self.radii: list[Number] = [base_radius * (i + 1) / num_rings for i in range(num_rings)]
        """list[numbers.Number]: The radii of the concentric circles."""

    def __repr__(self) ->str:
        x, y = self.center
        return f'<{self.__class__.__name__} center={(float(x), float(y))} radii={[float(r) for r in self.radii]}>'

    def distance(self, x: Number, y: Number) ->float:
        """
        Calculate the minimum absolute distance between any of this shape's
        circles' edges and a point (x, y).

        Parameters
        ----------
        x, y : numbers.Number
            Coordinates of a point in 2D space.

        Returns
        -------
        float
            The minimum absolute distance between any of this shape's
            circles' edges and the point (x, y).

        See Also
        --------
        Circle.distance :
            Rings consists of multiple circles, so we use the minimum
            distance to one of the circles.
        """
        point = np.array([x, y])
        center_distance = self._euclidean_distance(self.center, point)
        return min(abs(center_distance - radius) for radius in self.radii)

    @plot_with_custom_style
    def plot(self, ax: (Axes | None)=None) ->Axes:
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
        for radius in self.radii:
            _ = ax.add_patch(plt.Circle(self.center, radius, ec='k', fill=False))
        _ = ax.autoscale()
        return ax


class Bullseye(Rings):
    """
    Class representing a bullseye shape comprising two concentric circles.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.circles import Bullseye

        _ = Bullseye(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.

    See Also
    --------
    Rings : The Bullseye is a special case where we only have 2 rings.
    """

    def __init__(self, dataset: Dataset) -> None:
        super().__init__(dataset=dataset, num_rings=2)
