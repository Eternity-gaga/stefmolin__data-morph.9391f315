"""Vertical lines shape."""

import numpy as np

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class VerticalLines(LineCollection):
    """
    Class for the vertical lines shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.lines import VerticalLines

        _ = VerticalLines(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """
    name = 'v_lines'

    def __init__(self, dataset: Dataset) ->None:
        """TODO: Implement this function"""
        x_coords = np.unique(dataset.x)
        y_min, y_max = np.min(dataset.y), np.max(dataset.y)
        
        lines = []
        for x in x_coords:
            lines.append(np.array([[x, y_min], [x, y_max]]))
            
        super().__init__(lines)
