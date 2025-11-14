"""Horizontal lines shape."""

import numpy as np

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class HorizontalLines(LineCollection):
    """
    Class for the horizontal lines shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.lines import HorizontalLines

        _ = HorizontalLines(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    name = 'h_lines'

    def __init__(self, dataset: Dataset) ->None:
        """Initialize the horizontal lines shape based on the input dataset."""
        x_min, x_max = np.min(dataset.x), np.max(dataset.x)
        y_values = np.linspace(np.min(dataset.y), np.max(dataset.y), num=len(dataset.y))
    
        lines = []
        for y in y_values:
            lines.append([(x_min, y), (x_max, y)])
    
        super().__init__(lines)
