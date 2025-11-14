"""Diamond shape."""

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class Diamond(LineCollection):
    """
    Class for the diamond shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        import matplotlib.pyplot as plt
        from data_morph.data.loader import DataLoader
        from data_morph.shapes.polygons import Diamond

        _ = Diamond(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    def __init__(self, dataset: Dataset) -> None:
        """TODO: Implement this function"""
        x_min, x_max = dataset.bounds.x
        y_min, y_max = dataset.bounds.y
        
        mid_x = (x_min + x_max) / 2
        mid_y = (y_min + y_max) / 2
        
        width = (x_max - x_min) * 0.8
        height = (y_max - y_min) * 0.8
        
        top = (mid_x, mid_y + height/2)
        right = (mid_x + width/2, mid_y)
        bottom = (mid_x, mid_y - height/2)
        left = (mid_x - width/2, mid_y)
        
        lines = [
            (top, right),
            (right, bottom),
            (bottom, left),
            (left, top)
        ]
        
        super().__init__(lines)
