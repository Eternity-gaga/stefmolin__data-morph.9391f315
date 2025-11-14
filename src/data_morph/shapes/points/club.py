"""Club shape."""

from numbers import Number

import numpy as np

from ...data.dataset import Dataset
from ..bases.point_collection import PointCollection


class Club(PointCollection):
    """
    Class for the club shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.points import Club

        _ = Club(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    def __init__(self, dataset: Dataset) -> None:
        """Initialize the Club shape by scaling the dataset points."""
        scale_factor = dataset.scale_factor
        x_lobes, y_lobes = self._get_lobes(scale_factor)
        x_stem, y_stem = self._get_stem(scale_factor)
        
        x_coords = np.concatenate([*x_lobes, *x_stem])
        y_coords = np.concatenate([*y_lobes, *y_stem])
        
        super().__init__(np.column_stack([x_coords, y_coords]))

    @staticmethod
    def _get_arc(r: Number, t: np.ndarray, angle_offset: np.float64,
        x_offset: Number, y_offset: Number) -> tuple[np.ndarray, np.ndarray]:
        """
        Get arc of a circle.

        Parameters
        ----------
        r : Number
            The radius of the circle.
        t : numpy.ndarray
            The values to sample at in radians.
        angle_offset : numpy.float64
            Angle at which to start the arc in radians.
        x_offset : Number
            A constant value to shift the *x* coordinates by.
        y_offset : Number
            A constant value to shift the *y* coordinates by.

        Returns
        -------
        tuple[numpy.ndarray, numpy.ndarray]
            The *x* and *y* coordinates for the arc.
        """
        x = r * np.cos(t + angle_offset) + x_offset
        y = r * np.sin(t + angle_offset) + y_offset
        return x, y

    @classmethod
    def _get_lobes(cls, scale_factor: Number) -> tuple[list[np.ndarray],
        list[np.ndarray]]:
        """
        Get the lobes of the club.

        Parameters
        ----------
        scale_factor : Number
            The factor to scale up/down the radius of the arcs used to calculate the lobes.

        Returns
        -------
        tuple[list[numpy.ndarray], list[numpy.ndarray]]
            The *x* and *y* coordinates for the lobes.
        """
        r = 1.0 * scale_factor
        t = np.linspace(0, 2 * np.pi, 100)
        
        # Main lobe (top)
        x_main, y_main = cls._get_arc(r, t, 0, 0, r)
        
        # Left lobe
        x_left, y_left = cls._get_arc(r/2, t, np.pi/2, -r, 0)
        
        # Right lobe
        x_right, y_right = cls._get_arc(r/2, t, -np.pi/2, r, 0)
        
        return ([x_main, x_left, x_right], [y_main, y_left, y_right])

    @classmethod
    def _get_stem(cls, scale_factor: Number) -> tuple[list[np.ndarray], list
        [np.ndarray]]:
        """
        Get the stem of the club.

        Parameters
        ----------
        scale_factor : Number
            The factor to scale up/down the stem.

        Returns
        -------
        tuple[list[numpy.ndarray], list[numpy.ndarray]]
            The *x* and *y* coordinates for the stem.
        """
        r = 1.0 * scale_factor
        t = np.linspace(0, 1, 50)
        
        # Vertical stem
        x_stem = np.zeros_like(t)
        y_stem = -r * t - r
        
        return ([x_stem], [y_stem])
