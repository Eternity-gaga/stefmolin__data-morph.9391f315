"""Slant up lines shape."""

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class SlantUpLines(LineCollection):
    """
    Class for the slant up lines shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.lines import SlantUpLines

        _ = SlantUpLines(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """
    name = 'slant_up'

    def __init__(self, dataset: Dataset) ->None:
        """TODO: Implement this function"""
        x_min, x_max = dataset.bounds.x_range
        y_min, y_max = dataset.bounds.y_range
        
        # Create multiple slanting up lines from bottom-left to top-right
        lines = []
        for i in range(10):  # Create 10 lines
            x_start = x_min + i * (x_max - x_min) / 10
            y_start = y_min
            x_end = x_max - i * (x_max - x_min) / 10
            y_end = y_max
            lines.append([(x_start, y_start), (x_end, y_end)])
            
        super().__init__(dataset, lines)
