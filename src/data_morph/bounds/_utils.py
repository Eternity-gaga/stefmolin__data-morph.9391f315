"""Utility functions for working with intervals."""

from collections.abc import Iterable
from numbers import Number


def _validate_2d(data: Iterable[Number], name: str) ->Iterable[Number]:
    """
    Validate the data is exactly two-dimensional.

    Parameters
    ----------
    data : Iterable[numbers.Number]
        Data in two dimensions (e.g., a point or bounds).
    name : str
        The name of the value being passed in as ``data`` (for error messages).

    Returns
    -------
    Iterable[numbers.Number]
        The validated data.
    """
    data_list = list(data)
    if len(data_list) != 2:
        raise ValueError(f"{name} must be two-dimensional, got {len(data_list)} elements")
    if not all(isinstance(x, Number) for x in data_list):
        raise ValueError(f"{name} must contain only numbers")
    return data_list
