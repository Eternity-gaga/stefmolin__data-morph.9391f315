"""Heart shape."""

import numpy as np

from ...data.dataset import Dataset
from ..bases.point_collection import PointCollection


class Heart(PointCollection):
    """
    Class for the heart shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.points import Heart

        _ = Heart(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.

    Notes
    -----
    The formula for the heart shape is inspired by
    `Heart Curve <https://mathworld.wolfram.com/HeartCurve.html>`_:

        Weisstein, Eric W. "Heart Curve." From `MathWorld <https://mathworld.wolfram.com/>`_
        --A Wolfram Web Resource. https://mathworld.wolfram.com/HeartCurve.html
    """

    def __init__(self, dataset: Dataset) ->None:
        """Initialize the heart shape from a dataset."""
        # Get the points from the dataset
        points = dataset.points.copy()
        
        # Normalize points to range [-1, 1]
        min_x, min_y = points.min(axis=0)
        max_x, max_y = points.max(axis=0)
        points[:, 0] = 2 * (points[:, 0] - min_x) / (max_x - min_x) - 1
        points[:, 1] = 2 * (points[:, 1] - min_y) / (max_y - min_y) - 1
        
        # Apply heart curve transformation
        t = np.linspace(0, 2 * np.pi, len(points))
        heart_x = 16 * np.sin(t)**3
        heart_y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)
        
        # Scale the heart points to match the normalized dataset points
        heart_points = np.column_stack([heart_x, heart_y])
        heart_min = heart_points.min(axis=0)
        heart_max = heart_points.max(axis=0)
        heart_points = 2 * (heart_points - heart_min) / (heart_max - heart_min) - 1
        
        # Sort points to create a continuous heart shape
        angles = np.arctan2(heart_points[:, 1], heart_points[:, 0])
        sort_idx = np.argsort(angles)
        heart_points = heart_points[sort_idx]
        
        # Initialize the parent class with the heart points
        super().__init__(heart_points)
