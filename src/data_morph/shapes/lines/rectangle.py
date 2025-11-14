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

    def __init__(self, dataset: Dataset) -> None:
        """Initialize a rectangle shape from the dataset's bounding box."""
        x_min, x_max = dataset.x.min(), dataset.x.max()
        y_min, y_max = dataset.y.min(), dataset.y.max()
        
        # Create four lines representing the rectangle's sides
        lines = [
            [(x_min, y_min), (x_max, y_min)],  # bottom
            [(x_max, y_min), (x_max, y_max)],  # right
            [(x_max, y_max), (x_min, y_max)],  # top
            [(x_min, y_max), (x_min, y_min)],  # left
        ]
        
        super().__init__(lines)
