"""Utility functions for styling Matplotlib plots."""

from collections.abc import Generator
from contextlib import contextmanager
from functools import wraps
from importlib.resources import as_file, files
from pathlib import Path
from typing import Any, Callable

import matplotlib.pyplot as plt

from .. import MAIN_DIR


@contextmanager
def style_context() -> Generator[None, None, None]:
    """Context manager for plotting in a custom style."""

    style = files(MAIN_DIR).joinpath(
        Path('plotting') / 'config' / 'plot_style.mplstyle'
    )
    with (
        as_file(style) as style_path,
        plt.style.context(['seaborn-v0_8-darkgrid', style_path]),
    ):
        yield


def plot_with_custom_style(plotting_function: Callable) ->Callable:
    """
    Wrap a plotting function with a context manager to set the plot style.

    Parameters
    ----------
    plotting_function : Callable
        The plotting function.

    Returns
    -------
    Callable
        The decorated plotting function.
    """
    @wraps(plotting_function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        with style_context():
            return plotting_function(*args, **kwargs)
    return wrapper
