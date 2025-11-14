"""Rectangle shape."""

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class Rectangle(LineCollection):
    """
    Class for the rectangle shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        import matplotlib.pyplot as plt
        from data_morph.data.loader import DataLoader
        from data_morph.shapes.polygons import Rectangle

        _ = Rectangle(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    def __init__(self, dataset: Dataset) ->None:
        """Initialize a rectangle shape based on the input dataset's bounds."""
        min_x, max_x = dataset.x_bounds
        min_y, max_y = dataset.y_bounds
    
        lines = [
            [(min_x, min_y), (min_x, max_y)],  # left side
            [(min_x, max_y), (max_x, max_y)],  # top side
            [(max_x, max_y), (max_x, min_y)],  # right side
            [(max_x, min_y), (min_x, min_y)],  # bottom side
        ]
    
        super().__init__(lines)
