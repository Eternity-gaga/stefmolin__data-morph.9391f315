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

    def __init__(self, dataset: Dataset) -> None:
        """TODO: Implement this function"""
        bounds = dataset.bounds
        min_x, min_y = bounds.x.min, bounds.y.min
        max_x, max_y = bounds.x.max, bounds.y.max
        
        # Create the two diagonal lines that form an X
        line1 = [(min_x, min_y), (max_x, max_y)]
        line2 = [(min_x, max_y), (max_x, min_y)]
        
        super().__init__([line1, line2])
