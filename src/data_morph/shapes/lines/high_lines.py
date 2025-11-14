"""High lines shape."""

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class HighLines(LineCollection):
    """
    Class for the high lines shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.lines import HighLines

        _ = HighLines(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    name = 'high_lines'

    def __init__(self, dataset: Dataset) ->None:
        """Initialize the high lines shape from the dataset."""
        x_coords = [dataset.x.min(), dataset.x.max()]
        y_coords = [dataset.y.max(), dataset.y.max()]
        super().__init__([x_coords, y_coords])
