"""Star shape."""

from ...data.dataset import Dataset
from ..bases.line_collection import LineCollection


class Star(LineCollection):
    """
    Class for the star shape.

    .. plot::
       :scale: 75
       :caption:
            This shape is generated using the panda dataset.

        import matplotlib.pyplot as plt
        from data_morph.data.loader import DataLoader
        from data_morph.shapes.polygons import Star

        _ = Star(DataLoader.load_dataset('panda')).plot()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """

    def __init__(self, dataset: Dataset) ->None:
        """Initialize a star shape based on the input dataset."""
        x_min, x_max = dataset.bounds.x
        y_min, y_max = dataset.bounds.y
    
        center_x = (x_min + x_max) / 2
        center_y = (y_min + y_max) / 2
        width = x_max - x_min
        height = y_max - y_min
        size = min(width, height) * 0.4
    
        # Points for a 5-pointed star
        outer_radius = size
        inner_radius = outer_radius * 0.4
        points = []
    
        for i in range(5):
            # Outer point
            angle = 2 * 3.14159 * i / 5 - 3.14159 / 2
            points.append((
                center_x + outer_radius * math.cos(angle),
                center_y + outer_radius * math.sin(angle)
            ))
        
            # Inner point
            angle = 2 * 3.14159 * (i + 0.5) / 5 - 3.14159 / 2
            points.append((
                center_x + inner_radius * math.cos(angle),
                center_y + inner_radius * math.sin(angle)
            ))
    
        # Create lines by connecting the points
        lines = []
        for i in range(len(points)):
            lines.append([points[i], points[(i + 1) % len(points)]])
    
        super().__init__(lines)
