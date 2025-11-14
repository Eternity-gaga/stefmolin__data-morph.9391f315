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

    def __init__(self, dataset: Dataset) -> None:
        """Initialize the spiral shape based on the input dataset."""
        # Get the number of points from the dataset
        n_points = len(dataset.points)
        
        # Get the bounds of the original dataset
        x_min, x_max = dataset.points[:, 0].min(), dataset.points[:, 0].max()
        y_min, y_max = dataset.points[:, 1].min(), dataset.points[:, 1].max()
        
        # Calculate center and maximum radius
        center_x = (x_min + x_max) / 2
        center_y = (y_min + y_max) / 2
        max_radius = min(x_max - x_min, y_max - y_min) / 2
        
        # Generate theta values (angles) for each point
        theta = np.linspace(0, 4 * np.pi, n_points)  # 2 full rotations
        
        # Generate radius values for each point (Archimedean spiral)
        radius = np.linspace(0, max_radius, n_points)
        
        # Convert polar to Cartesian coordinates
        x = center_x + radius * np.cos(theta)
        y = center_y + radius * np.sin(theta)
        
        # Combine into points array
        points = np.column_stack([x, y])
        
        # Initialize the parent class with these points
        super().__init__(points)
