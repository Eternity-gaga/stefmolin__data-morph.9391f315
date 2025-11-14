"""Dots grid shape."""

import itertools

from ...data.dataset import Dataset
from ..bases.point_collection import PointCollection


class DotsGrid(PointCollection):
    """
    Class representing a 3x3 grid of dots.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.points import DotsGrid

        _ = DotsGrid(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    name = 'dots'

    def __init__(self, dataset: Dataset) ->None:
        """TODO: Implement this function"""
        x_min, x_max = dataset.x_bounds
        y_min, y_max = dataset.y_bounds
    
        # Calculate x and y coordinates for 3x3 grid
        x_coords = [x_min + (x_max - x_min) * i / 2 for i in range(3)]
        y_coords = [y_min + (y_max - y_min) * i / 2 for i in range(3)]
    
        # Generate all combinations of x and y coordinates
        points = list(itertools.product(x_coords, y_coords))
    
        # Initialize the parent PointCollection with these points
        super().__init__(points)
