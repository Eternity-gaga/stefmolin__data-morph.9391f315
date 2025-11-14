"""Class representing a dataset for morphing."""

from __future__ import annotations

from numbers import Number
from typing import TYPE_CHECKING

import matplotlib.pyplot as plt

from ..bounds.bounding_box import BoundingBox
from ..bounds.interval import Interval
from ..plotting.style import plot_with_custom_style

if TYPE_CHECKING:
    import pandas as pd
    from matplotlib.axes import Axes


class Dataset:
    """
    Class for representing a starting dataset and bounds.

    .. plot::
        :caption:
            Upon creation, these bounds are automatically calculated.
            Use :meth:`plot` to generate this visualization.

        from data_morph.data.loader import DataLoader
        _ = DataLoader.load_dataset('panda').plot(show_bounds=True)

    Parameters
    ----------
    name : str
        The name to use for the dataset.
    data : pandas.DataFrame
        DataFrame containing columns x and y.
    scale : numbers.Number, optional
        The factor to scale the data by (can be used to speed up morphing).
        Values in the data's x and y columns will be divided by this value.

    See Also
    --------
    :class:`.DataLoader`
        Utility for creating :class:`Dataset` objects from CSV files.
    """
    _REQUIRED_COLUMNS = 'x', 'y'

    def __init__(self, name: str, data: pd.DataFrame, scale: (Number | None
        )=None) -> None:
        """Initialize the Dataset with name, data, and optional scaling."""
        self.name = name
        self._data = self._validate_data(data)
        
        if scale is not None:
            self._data = self._scale_data(self._data, scale)
            
        self._data_bounds = self._derive_data_bounds()
        self._morphing_bounds = self._derive_morphing_bounds()
        self._plotting_bounds = self._derive_plotting_bounds()

    def __repr__(self) -> str:
        """Return string representation of the Dataset."""
        return f"Dataset(name='{self.name}', points={len(self._data)})"

    def _derive_data_bounds(self) -> BoundingBox:
        """
        Derive bounds based on the data.

        Returns
        -------
        BoundingBox
            The bounds of the data.
        """
        x_min, x_max = self._data['x'].min(), self._data['x'].max()
        y_min, y_max = self._data['y'].min(), self._data['y'].max()
        return BoundingBox(Interval(x_min, x_max), Interval(y_min, y_max))

    def _derive_morphing_bounds(self) -> BoundingBox:
        """
        Derive morphing bounds based on the data.

        Returns
        -------
        BoundingBox
            The bounds of the morphing process.
        """
        # Morphing bounds are slightly larger than data bounds
        data_bounds = self._data_bounds
        x_padding = (data_bounds.x.max - data_bounds.x.min) * 0.1
        y_padding = (data_bounds.y.max - data_bounds.y.min) * 0.1
        
        return BoundingBox(
            Interval(data_bounds.x.min - x_padding, data_bounds.x.max + x_padding),
            Interval(data_bounds.y.min - y_padding, data_bounds.y.max + y_padding)
        )

    def _derive_plotting_bounds(self) -> BoundingBox:
        """
        Derive plotting bounds based on the morphing bounds.

        Returns
        -------
        BoundingBox
            The bounds of the plot.
        """
        # Plotting bounds maintain aspect ratio based on morphing bounds
        morph_bounds = self._morphing_bounds
        x_center = (morph_bounds.x.min + morph_bounds.x.max) / 2
        y_center = (morph_bounds.y.min + morph_bounds.y.max) / 2
        
        x_range = morph_bounds.x.max - morph_bounds.x.min
        y_range = morph_bounds.y.max - morph_bounds.y.min
        
        max_range = max(x_range, y_range)
        
        return BoundingBox(
            Interval(x_center - max_range/2, x_center + max_range/2),
            Interval(y_center - max_range/2, y_center + max_range/2)
        )

    def _scale_data(self, data: pd.DataFrame, scale: Number) -> pd.DataFrame:
        """
        Apply scaling to the data.

        Parameters
        ----------
        data : pandas.DataFrame
            The data to scale.
        scale : numbers.Number, optional
            The factor to scale the data by (can be used to speed up morphing).
            Values in the data's x and y columns will be divided by this value.

        Returns
        -------
        pandas.DataFrame
            The scaled data.
        """
        scaled_data = data.copy()
        scaled_data['x'] = scaled_data['x'] / scale
        scaled_data['y'] = scaled_data['y'] / scale
        return scaled_data

    def _validate_data(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Validate the data.

        Parameters
        ----------
        data : pandas.DataFrame
            DataFrame for morphing.

        Returns
        -------
        pandas.DataFrame
            DataFrame provided it contains columns x and y.
        """
        missing_cols = [col for col in self._REQUIRED_COLUMNS if col not in data.columns]
        if missing_cols:
            raise ValueError(f"Data is missing required columns: {missing_cols}")
        return data.copy()

    @plot_with_custom_style
    def plot(self, ax: (Axes | None) = None, show_bounds: bool = True, title:
        str = 'default') -> Axes:
        """
        Plot the dataset and its bounds.

        Parameters
        ----------
        ax : matplotlib.axes.Axes, optional
            An optional :class:`~matplotlib.axes.Axes` object to plot on.
        show_bounds : bool, default ``True``
            Whether to plot the bounds of the dataset.
        title : str, optional
            Title to use for the plot. The default will call ``str()`` on the
            Dataset. Pass ``None`` to leave the plot untitled.

        Returns
        -------
        matplotlib.axes.Axes
            The :class:`~matplotlib.axes.Axes` object containing the plot.
        """
        if ax is None:
            ax = plt.gca()
            
        # Plot the data points
        ax.scatter(self._data['x'], self._data['y'], s=5, alpha=0.5)
        
        # Plot bounds if requested
        if show_bounds:
            self._data_bounds.plot(ax, color='green', linestyle='-', label='Data Bounds')
            self._morphing_bounds.plot(ax, color='red', linestyle='--', label='Morphing Bounds')
            self._plotting_bounds.plot(ax, color='blue', linestyle=':', label='Plotting Bounds')
            ax.legend()
            
        # Set title
        if title == 'default':
            ax.set_title(str(self))
        elif title is not None:
            ax.set_title(title)
            
        # Set bounds for the plot
        ax.set_xlim(self._plotting_bounds.x.min, self._plotting_bounds.x.max)
        ax.set_ylim(self._plotting_bounds.y.min, self._plotting_bounds.y.max)
        
        return ax
