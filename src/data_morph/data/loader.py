"""Load data for morphing."""

from __future__ import annotations

from importlib.resources import files
from itertools import zip_longest
from pathlib import Path
from typing import TYPE_CHECKING, ClassVar

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .. import MAIN_DIR
from ..plotting.style import plot_with_custom_style
from .dataset import Dataset

if TYPE_CHECKING:
    from numbers import Number

    from matplotlib.axes import Axes


class DataLoader:
    """
    Class for loading datasets for morphing.

    .. plot::
       :caption:
            Datasets currently included in Data Morph. The ``dino``
            shape is Alberto Cairo's `Datasaurus`_. All logos are used
            with permission (see below). Note that CSV files are also supported
            by the :meth:`.load_dataset` method.

        from data_morph.data.loader import DataLoader
        DataLoader.plot_available_datasets()

    .. _Datasaurus: https://web.archive.org/web/20240620205540/http://www.thefunctionalart.com/2016/08/download-datasaurus-never-trust-summary.html

    .. important:: All logos are used with permission.

        * The Python logo is a `trademark of the Python Software Foundation (PSF)
          <https://www.python.org/psf/trademarks/>`_, used with permission from
          the Foundation.
        * The `SuperDataScience (SDS) <https://www.superdatascience.com/podcast>`_
          logo is used with permission.
    """
    _DATA_PATH: str = 'data/starter_shapes/'
    _DATASETS: ClassVar[dict[str, str]] = {'bunny': 'bunny.csv', 'cat':
        'cat.csv', 'dino': 'dino.csv', 'dog': 'dog.csv', 'gorilla':
        'gorilla.csv', 'music': 'music.csv', 'panda': 'panda.csv', 'pi':
        'pi.csv', 'Python': 'python.csv', 'SDS': 'superdatascience.csv',
        'sheep': 'sheep.csv', 'soccer': 'soccer_ball.csv'}
    AVAILABLE_DATASETS = sorted(_DATASETS.keys(), key=str.lower)
    """list[str]: List of available built-in starter datasets,
    which can be visualized with :meth:`plot_available_datasets`."""

    def __init__(self) -> None:
        """Initialize the DataLoader."""
        pass

    @classmethod
    def load_dataset(cls, dataset: str, scale: (Number | None) = None) -> Dataset:
        """
        Load dataset.

        Parameters
        ----------
        dataset : str
            Either one of :attr:`AVAILABLE_DATASETS` or a path to a
            CSV file containing two columns: x and y.
        scale : numbers.Number, optional
            The factor to scale the data by (can be used to speed up morphing).
            Values in the data's x and y columns will be divided by this value.

        Returns
        -------
        Dataset
            The starting dataset for morphing.

        Notes
        -----
        If you are looking to create a :class:`.Dataset` from a
        :class:`~pandas.DataFrame` object, use the :class:`.Dataset`
        class directly.
        """
        if dataset in cls._DATASETS:
            file_path = files(MAIN_DIR) / cls._DATA_PATH / cls._DATASETS[dataset]
        else:
            file_path = Path(dataset)
        
        df = pd.read_csv(file_path)
        
        if scale is not None:
            df['x'] = df['x'] / scale
            df['y'] = df['y'] / scale
            
        return Dataset(df)

    @classmethod
    @plot_with_custom_style
    def plot_available_datasets(cls) -> Axes:
        """
        Plot the built-in datasets.

        Returns
        -------
        matplotlib.axes.Axes
            The :class:`~matplotlib.axes.Axes` object containing the plot.

        See Also
        --------
        AVAILABLE_DATASETS
            The list of available datasets built into Data Morph.
        """
        n_datasets = len(cls.AVAILABLE_DATASETS)
        n_cols = 3
        n_rows = (n_datasets + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(12, 4 * n_rows))
        axes = axes.flatten()
        
        for ax, dataset_name in zip_longest(axes, cls.AVAILABLE_DATASETS):
            if dataset_name is None:
                ax.axis('off')
                continue
                
            dataset = cls.load_dataset(dataset_name)
            ax.scatter(dataset.df['x'], dataset.df['y'], s=5)
            ax.set_title(dataset_name)
            ax.set_aspect('equal')
            ax.set_xticks([])
            ax.set_yticks([])
            
        plt.tight_layout()
        return axes[0] if n_datasets == 1 else axes
