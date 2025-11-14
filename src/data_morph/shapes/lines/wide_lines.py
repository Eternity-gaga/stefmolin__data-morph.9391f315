"""Wide lines shape."""

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class WideLines(LineCollection):
    """
    Class for the wide lines shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.lines import WideLines

        _ = WideLines(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """
    name = 'wide_lines'

    def __init__(self, dataset: Dataset) ->None:
        """Initialize the WideLines shape with a dataset."""
        super().__init__(dataset)
