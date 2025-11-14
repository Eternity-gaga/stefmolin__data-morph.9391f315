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

    _SHAPE_CLASSES: tuple[type[Shape]] = (
        Bullseye,
        Circle,
        Club,
        Diamond,
        DotsGrid,
        DownParabola,
        Heart,
        HighLines,
        HorizontalLines,
        LeftParabola,
        Rectangle,
        RightParabola,
        Rings,
        Scatter,
        SlantDownLines,
        SlantUpLines,
        Spade,
        Spiral,
        Star,
        UpParabola,
        VerticalLines,
        WideLines,
        XLines,
    )
    """New shape classes must be registered here."""

    _SHAPE_MAPPING: ClassVar[dict[str, type[Shape]]] = {
        shape_cls.get_name(): shape_cls for shape_cls in _SHAPE_CLASSES
    }
    """Mapping of shape display names to classes."""

    AVAILABLE_SHAPES: list[str] = sorted(_SHAPE_MAPPING.keys())
    """The list of available shapes, which can be visualized with
    :meth:`.plot_available_shapes`."""

    def __init__(self, dataset: Dataset) -> None:
        self._dataset: Dataset = dataset

    def generate_shape(self, shape: str, **kwargs: Number) -> Shape:
        """
        Generate the shape object based on the dataset.

        Parameters
        ----------
        shape : str
            The desired shape. See :attr:`.AVAILABLE_SHAPES`.
        **kwargs
            Additional keyword arguments to pass down when creating
            the shape.

        Returns
        -------
        Shape
            An shape object of the requested type.
        """
        try:
            return self._SHAPE_MAPPING[shape](self._dataset, **kwargs)
        except KeyError as err:
            raise ValueError(f'No such shape as {shape}.') from err

    @plot_with_custom_style
    def plot_available_shapes(self) ->Axes:
        """
        Plot the available target shapes.

        Returns
        -------
        matplotlib.axes.Axes
            The :class:`~matplotlib.axes.Axes` object containing the plot.

        See Also
        --------
        AVAILABLE_SHAPES
            The list of available shapes.
        """
        num_shapes = len(self.AVAILABLE_SHAPES)
        cols = int(np.ceil(np.sqrt(num_shapes)))
        rows = int(np.ceil(num_shapes / cols))
    
        fig, axes = plt.subplots(rows, cols, figsize=(cols * 3, rows * 3))
        if num_shapes == 1:
            axes = np.array([[axes]])
        elif rows == 1 or cols == 1:
            axes = axes.reshape(-1, 1) if cols == 1 else axes.reshape(1, -1)
    
        for ax, shape_name in zip_longest(axes.flat, self.AVAILABLE_SHAPES):
            if shape_name is None:
                ax.axis('off')
                continue
            
            shape = self.generate_shape(shape_name)
            shape.plot(ax=ax)
            ax.set_title(shape_name)
            ax.set_xticks([])
            ax.set_yticks([])
    
        plt.tight_layout()
        return axes.flat[0] if num_shapes == 1 else axes
