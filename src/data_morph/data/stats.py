"""Utility functions for calculating summary statistics."""

from collections import namedtuple

import pandas as pd

SummaryStatistics = namedtuple(
    'SummaryStatistics', ['x_mean', 'y_mean', 'x_stdev', 'y_stdev', 'correlation']
)
SummaryStatistics.__doc__ = (
    'Named tuple containing the summary statistics for plotting/analysis.'
)


def get_summary_statistics(data: pd.DataFrame) ->SummaryStatistics:
    """
    Calculate the summary statistics for the given set of points.

    Parameters
    ----------
    data : pandas.DataFrame
        A dataset with columns x and y.

    Returns
    -------
    SummaryStatistics
        Named tuple consisting of mean and standard deviations of x and y,
        along with the Pearson correlation coefficient between the two.
    """
    x_mean = data['x'].mean()
    y_mean = data['y'].mean()
    x_stdev = data['x'].std()
    y_stdev = data['y'].std()
    correlation = data['x'].corr(data['y'])
    
    return SummaryStatistics(x_mean, y_mean, x_stdev, y_stdev, correlation)
