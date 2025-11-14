"""Slant down lines shape."""

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class SlantDownLines(LineCollection):
    """
    Class for the slant down lines shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.lines import SlantDownLines

        _ = SlantDownLines(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    name = 'slant_down'

    def __init__(self, dataset: Dataset) ->None:
        """TODO: Implement this function"""
        bounds = dataset.bounds
        x_min, x_max = bounds.x_range
        y_min, y_max = bounds.y_range
    
        # Create downward slanting lines from top-right to bottom-left
        # with some spacing between them
        num_lines = 10
        x_step = (x_max - x_min) / num_lines
        y_step = (y_max - y_min) / num_lines
    
        lines = []
        for i in range(num_lines + 1):
            x_start = x_min + i * x_step
            y_start = y_max
            x_end = x_min
            y_end = y_min + i * y_step
            lines.append([(x_start, y_start), (x_end, y_end)])
    
        super().__init__(lines)
