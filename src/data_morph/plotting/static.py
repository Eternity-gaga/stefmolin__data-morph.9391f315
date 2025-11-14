"""Utility functions for static plotting."""

from __future__ import annotations

from functools import partial
from pathlib import Path
from typing import TYPE_CHECKING, Any

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import EngFormatter

from ..data.stats import get_summary_statistics
from .style import plot_with_custom_style

if TYPE_CHECKING:
    from collections.abc import Iterable
    from numbers import Number

    import pandas as pd
    from matplotlib.axes import Axes


@plot_with_custom_style
def plot(data: pd.DataFrame, x_bounds: Iterable[Number], y_bounds: Iterable
    [Number], save_to: (str | Path), decimals: int, **save_kwds: Any) ->(Axes |
    None):
    """
    Plot the dataset and summary statistics.

    Parameters
    ----------
    data : pandas.DataFrame
        The dataset to plot.
    x_bounds, y_bounds : Iterable[numbers.Number]
        The plotting limits.
    save_to : str or pathlib.Path
        Path to save the plot frame to.
    decimals : int
        The number of integers to highlight as preserved.
    **save_kwds
        Additional keyword arguments that will be passed down to
        :meth:`matplotlib.figure.Figure.savefig`.

    Returns
    -------
    matplotlib.axes.Axes or None
        When ``save_to`` is falsey, an :class:`~matplotlib.axes.Axes` object is returned.
    """
    fig, ax = plt.subplots()
    
    # Plot the data
    data.plot(ax=ax)
    
    # Set axis bounds
    ax.set_xlim(x_bounds)
    ax.set_ylim(y_bounds)
    
    # Add summary statistics
    stats = get_summary_statistics(data, decimals=decimals)
    ax.text(0.95, 0.95, stats, transform=ax.transAxes, 
            verticalalignment='top', horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    # Format axes with engineering notation
    ax.xaxis.set_major_formatter(EngFormatter())
    ax.yaxis.set_major_formatter(EngFormatter())
    
    if save_to:
        fig.savefig(save_to, **save_kwds)
        plt.close(fig)
        return None
    return ax
