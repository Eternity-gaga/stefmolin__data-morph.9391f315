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
        x_min, x_max = dataset.bounds.x
        y_min, y_max = dataset.bounds.y
    
        # Create 10 slanting up lines
        num_lines = 10
        lines = []
        for i in range(num_lines + 1):
            ratio = i / num_lines
            x_start = x_min
            y_start = y_min + (y_max - y_min) * ratio
            x_end = x_max
            y_end = y_max - (y_max - y_min) * ratio
            lines.append([(x_start, y_start), (x_end, y_end)])
    
        super().__init__(lines)
