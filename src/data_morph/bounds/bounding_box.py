"""Class for working with two-dimensional bounds."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ._utils import _validate_2d
from .interval import Interval

if TYPE_CHECKING:
    from collections.abc import Iterable
    from numbers import Number


class BoundingBox:
    """
    Class representing 2-dimensional range of numeric values.

    Parameters
    ----------
    x_bounds, y_bounds : Interval | Iterable[numbers.Number]
        A 2-dimensional numeric iterable or an :class:`.Interval` object.
    inclusive : bool, default ``False``
        Whether the bounds include the endpoints. Default
        is exclusive. If :class:`.Interval` objects are provided,
        their settings are used.
    """

    def __init__(self, x_bounds: (Interval | Iterable[Number]), y_bounds: (
        Interval | Iterable[Number]), inclusive: Iterable[bool]=False) -> None:
        if not isinstance(x_bounds, Interval):
            x_bounds = Interval(x_bounds, inclusive=inclusive)
        if not isinstance(y_bounds, Interval):
            y_bounds = Interval(y_bounds, inclusive=inclusive)
        self._x_bounds = x_bounds
        self._y_bounds = y_bounds

    def __contains__(self, value: Iterable[Number]) -> bool:
        _validate_2d(value)
        return value[0] in self._x_bounds and value[1] in self._y_bounds

    def __eq__(self, other: BoundingBox) -> bool:
        if not isinstance(other, BoundingBox):
            return False
        return self._x_bounds == other._x_bounds and self._y_bounds == other._y_bounds

    def __repr__(self) -> str:
        return f"BoundingBox(x_bounds={self._x_bounds}, y_bounds={self._y_bounds})"

    def adjust_bounds(self, x: (Number | None)=None, y: (Number | None)=None) -> None:
        if x is not None:
            self._x_bounds.adjust_bounds(x)
        if y is not None:
            self._y_bounds.adjust_bounds(y)

    def align_aspect_ratio(self) -> None:
        ratio = self.aspect_ratio
        if ratio > 1:
            # x range is larger, expand y
            adjustment = (self._x_bounds.range - self._y_bounds.range) / 2
            self._y_bounds.adjust_bounds(adjustment * 2)
        elif ratio < 1:
            # y range is larger, expand x
            adjustment = (self._y_bounds.range - self._x_bounds.range) / 2
            self._x_bounds.adjust_bounds(adjustment * 2)

    @property
    def aspect_ratio(self) -> Number:
        return self._x_bounds.range / self._y_bounds.range

    def clone(self) -> BoundingBox:
        return BoundingBox(self._x_bounds.clone(), self._y_bounds.clone())

    @property
    def range(self) -> Iterable[Number]:
        return (self._x_bounds.range, self._y_bounds.range)

    @property
    def center(self) -> Iterable[Number]:
        return (self._x_bounds.center, self._y_bounds.center)
