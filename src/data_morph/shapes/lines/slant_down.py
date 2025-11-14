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

    def __init__(self, dataset: Dataset) -> None:
        """Initialize the slant down lines shape."""
        x_min, x_max = min(dataset.x), max(dataset.x)
        y_min, y_max = min(dataset.y), max(dataset.y)
        
        # Create lines that slant downward
        lines = [
            [(x_min, y_max), (x_max, y_min)],  # main diagonal
            [(x_min, (y_min + y_max)/2), (x_max, y_min)],  # half height to bottom
            [(x_min, y_max), (x_max, (y_min + y_max)/2)],  # top to half height
        ]
        
        super().__init__(dataset, lines)
