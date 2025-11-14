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

    def __init__(self, dataset: Dataset) -> None:
        """TODO: Implement this function"""
        import math
        
        # Get bounds from dataset
        x_min, x_max = dataset.bounds.x
        y_min, y_max = dataset.bounds.y
        
        # Calculate center and size
        center_x = (x_min + x_max) / 2
        center_y = (y_min + y_max) / 2
        radius = min(x_max - x_min, y_max - y_min) * 0.4
        
        # Generate points for a 5-pointed star
        points = []
        for i in range(5):
            # Outer points
            angle = 2 * math.pi * i / 5 - math.pi / 2
            outer_x = center_x + radius * math.cos(angle)
            outer_y = center_y + radius * math.sin(angle)
            points.append((outer_x, outer_y))
            
            # Inner points (rotated by 36 degrees)
            inner_angle = angle + math.pi / 5
            inner_radius = radius * 0.4
            inner_x = center_x + inner_radius * math.cos(inner_angle)
            inner_y = center_y + inner_radius * math.sin(inner_angle)
            points.append((inner_x, inner_y))
        
        # Create lines by connecting points (every other point)
        lines = []
        for i in range(5):
            # Connect current point to point two positions ahead (wrapping around)
            start = points[i * 2]
            end = points[(i * 2 + 2) % 10]
            lines.append((start, end))
        
        # Connect the last point back to the first to complete the star
        lines.append((points[-2], points[0]))
        
        super().__init__(lines)
