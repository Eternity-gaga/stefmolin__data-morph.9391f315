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
        """TODO: Implement this function"""
        t = np.linspace(0, 2 * np.pi, 1000)
    
        # Heart curve equation
        x = 16 * (np.sin(t) ** 3)
        y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
    
        # Combine into points
        points = np.column_stack([x, y])
    
        # Scale to match dataset range
        data_range = dataset.range()
        heart_range = np.ptp(points, axis=0)
        scale = data_range / heart_range
        points *= scale
    
        # Center in dataset
        data_center = dataset.center()
        heart_center = np.mean(points, axis=0)
        points += (data_center - heart_center)
    
        super().__init__(points)
