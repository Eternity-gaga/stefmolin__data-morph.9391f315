"""Spade shape."""

from numbers import Number

import numpy as np

from ...data.dataset import Dataset
from ..bases.point_collection import PointCollection
from .heart import Heart


class Spade(PointCollection):
    """
    Class for the spade shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.points import Spade

        _ = Spade(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    def __init__(self, dataset: Dataset) -> None:
        """Initialize the spade shape by combining an inverted heart and base."""
        # Get the inverted heart points
        heart_points = self._get_inverted_heart(dataset, y_shift=0.1)
        
        # Get the base points
        xmax = dataset.x.max()
        x_base, y_base = self._get_base(xmax, x_shift=0, y_shift=-0.2)
        
        # Combine all points
        all_points = np.vstack([heart_points, np.column_stack([x_base, y_base])])
        
        # Initialize the PointCollection with these points
        super().__init__(all_points)

    @staticmethod
    def _get_inverted_heart(dataset: Dataset, y_shift: Number) -> np.ndarray:
        """
        Get points for an inverted heart.

        Parameters
        ----------
        dataset : Dataset
            The starting dataset to morph into other shapes.
        y_shift : Number
            The constant value to shift the *y* up/down by.

        Returns
        -------
        numpy.ndarray
            The points for the upside-down heart.
        """
        # Create a heart shape and flip it vertically
        heart = Heart(dataset).points
        heart[:, 1] = -heart[:, 1] + y_shift
        return heart

    @staticmethod
    def _get_base(xmax: Number, x_shift: Number, y_shift: Number) -> tuple[
        np.ndarray, np.ndarray]:
        """
        Get the base of the spade.

        Parameters
        ----------
        xmax : Number
            The maximum *x* value for the shape.
        x_shift : Number
            The constant value to shift the *x* left/right by.
        y_shift : Number
            The constant value to shift the *y* up/down by.

        Returns
        -------
        tuple[numpy.ndarray, numpy.ndarray]
            The *x* and *y* coordinates for the base of the spade.
        """
        # Create a simple triangular base
        x = np.linspace(-xmax/2 + x_shift, xmax/2 + x_shift, 100)
        y = np.linspace(y_shift - 0.2, y_shift - 0.4, 100)
        
        # Add a stem
        x_stem = np.array([0, 0]) + x_shift
        y_stem = np.array([y.min(), y.min() - 0.3]) + y_shift
        
        # Combine all base points
        x_base = np.concatenate([x, x_stem])
        y_base = np.concatenate([y, y_stem])
        
        return x_base, y_base
