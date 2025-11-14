"""Factory class for generating shape objects."""

from itertools import zip_longest
from numbers import Number
from typing import ClassVar

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes

from ..data.dataset import Dataset
from ..plotting.style import plot_with_custom_style
from .bases.shape import Shape
from .circles import Bullseye, Circle, Rings
from .lines import (
    Diamond,
    HighLines,
    HorizontalLines,
    Rectangle,
    SlantDownLines,
    SlantUpLines,
    Star,
    VerticalLines,
    WideLines,
    XLines,
)
from .points import (
    Club,
    DotsGrid,
    DownParabola,
    Heart,
    LeftParabola,
    RightParabola,
    Scatter,
    Spade,
    Spiral,
    UpParabola,
)


class ShapeFactory:
    """
    Factory for generating shape objects based on data.

    .. plot::
       :caption:
            Target shapes currently available.

        from data_morph.data.loader import DataLoader
        from data_morph.shapes.factory import ShapeFactory

        dataset = DataLoader.load_dataset('panda')
        _ = ShapeFactory(dataset).plot_available_shapes()

    Parameters
    ----------
    dataset : Dataset
        The starting dataset to morph into other shapes.
    """
    _SHAPE_CLASSES: tuple[type[Shape]] = (Bullseye, Circle, Club, Diamond,
        DotsGrid, DownParabola, Heart, HighLines, HorizontalLines,
        LeftParabola, Rectangle, RightParabola, Rings, Scatter,
        SlantDownLines, SlantUpLines, Spade, Spiral, Star, UpParabola,
        VerticalLines, WideLines, XLines)
    """New shape classes must be registered here."""
    _SHAPE_MAPPING: ClassVar[dict[str, type[Shape]]] = {shape_cls.get_name(
        ): shape_cls for shape_cls in _SHAPE_CLASSES}
    """Mapping of shape display names to classes."""
    AVAILABLE_SHAPES: list[str] = sorted(_SHAPE_MAPPING.keys())
    """The list of available shapes, which can be visualized with
    :meth:`.plot_available_shapes`."""

    def __init__(self, dataset: Dataset) -> None:
        self.dataset = dataset

    def generate_shape(self, shape: str, **kwargs: Number) -> Shape:
        if shape not in self._SHAPE_MAPPING:
            raise ValueError(f'Shape "{shape}" not found. Available shapes: {self.AVAILABLE_SHAPES}')
        shape_cls = self._SHAPE_MAPPING[shape]
        return shape_cls(self.dataset, **kwargs)

    @plot_with_custom_style
    def plot_available_shapes(self) -> Axes:
        n_shapes = len(self.AVAILABLE_SHAPES)
        n_cols = min(4, n_shapes)
        n_rows = (n_shapes + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(12, 3 * n_rows))
        if n_rows == 1:
            axes = axes.reshape(1, -1)
        
        for ax, shape_name in zip_longest(axes.flatten(), self.AVAILABLE_SHAPES):
            if shape_name is None:
                ax.axis('off')
                continue
            
            shape = self.generate_shape(shape_name)
            shape.plot(ax=ax)
            ax.set_title(shape_name)
            ax.set_xticks([])
            ax.set_yticks([])
        
        plt.tight_layout()
        return axes.flatten()[0] if n_shapes == 1 else axes
