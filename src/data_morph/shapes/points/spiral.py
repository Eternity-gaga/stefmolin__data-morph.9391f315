"""Spiral shape."""

import numpy as np

from ...data.dataset import Dataset
from ..bases.point_collection import PointCollection


class Spiral(PointCollection):
    """
    Class for the spiral shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.points import Spiral

        _ = Spiral(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.

    Notes
    -----
    This shape uses the formula for an `Archimedean spiral
    <https://en.wikipedia.org/wiki/Archimedean_spiral>`_.
    """

    def __init__(self, dataset: Dataset) ->None:
        """TODO: Implement this function"""
        num_points = len(dataset.points)
    
        # Generate theta values (angle)
        theta = np.linspace(0, 8 * np.pi, num_points)
    
        # Generate the spiral (r = a + bθ)
        # Using b=1 and a=0 for simplicity, we'll scale later
        r = theta
    
        # Convert polar to Cartesian coordinates
        x = r * np.cos(theta)
        y = r * np.sin(theta)
    
        # Scale to match dataset range
        dataset_x = dataset.points[:, 0]
        dataset_y = dataset.points[:, 1]
    
        x_range = dataset_x.max() - dataset_x.min()
        y_range = dataset_y.max() - dataset_y.min()
    
        spiral_x_range = x.max() - x.min()
        spiral_y_range = y.max() - y.min()
    
        if spiral_x_range > 0:
            x = (x - x.min()) / spiral_x_range * x_range + dataset_x.min()
        if spiral_y_range > 0:
            y = (y - y.min()) / spiral_y_range * y_range + dataset_y.min()
    
        # Initialize the parent class with the spiral points
        super().__init__(np.column_stack([x, y]))
