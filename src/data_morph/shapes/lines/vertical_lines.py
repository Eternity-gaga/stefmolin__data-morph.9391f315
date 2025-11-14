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
        """Initialize vertical lines from the dataset."""
        x_values = dataset.df.x.unique()
        lines = []
        for x in sorted(x_values):
            y_values = dataset.df[dataset.df.x == x].y.values
            lines.append(np.column_stack([np.full_like(y_values, x), y_values]))
        super().__init__(lines)
