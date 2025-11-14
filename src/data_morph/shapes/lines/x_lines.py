"""X lines shape."""

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class XLines(LineCollection):
    """
    Class for the X shape consisting of two crossing, perpendicular lines.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.lines import XLines

        _ = XLines(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    name = 'x'

    def __init__(self, dataset: Dataset) ->None:
        """TODO: Implement this function"""
        x_min, x_max = dataset.x.min(), dataset.x.max()
        y_min, y_max = dataset.y.min(), dataset.y.max()
        x_center = (x_min + x_max) / 2
        y_center = (y_min + y_max) / 2
    
        # Create two crossing diagonal lines
        lines = [
            [(x_min, y_min), (x_max, y_max)],  # bottom-left to top-right
            [(x_min, y_max), (x_max, y_min)],  # top-left to bottom-right
        ]
    
        super().__init__(lines)
