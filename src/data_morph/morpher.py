"""Module containing data morphing logic."""

from __future__ import annotations

from functools import partial
from numbers import Number
from pathlib import Path
from typing import TYPE_CHECKING

import numpy as np
import tqdm

from .data.stats import get_summary_statistics
from .plotting.animation import (
    ease_in_out_quadratic,
    ease_in_out_sine,
    ease_in_sine,
    ease_out_sine,
    linear,
    stitch_gif_animation,
)
from .plotting.static import plot

if TYPE_CHECKING:
    import pandas as pd

    from .bounds.bounding_box import BoundingBox
    from .data.dataset import Dataset
    from .shapes.bases.shape import Shape


class DataMorpher:
    """
    Class for morphing a dataset into a target shape, preserving summary statistics.

    Parameters
    ----------
    decimals : int
        The number of decimals to which summary statistics should be the preserved.
    in_notebook : bool
        Whether this is running in a notebook.
    output_dir : str or pathlib.Path, optional
        The directory to write output files (CSV, PNG, GIF).
    write_images : bool, default ``True``
        Whether to write image files to :attr:`output_dir`.
        This must be ``True`` for animation.
    write_data : bool, default ``False``
        Whether to write data files to :attr:`output_dir`.
    seed : int, optional
        Provide an integer seed to the random number generator.
    num_frames : int, default 100
        The number of frames to record out of the morphing process.
    keep_frames : bool, default ``False``
        Whether to keep image files written to :attr:`output_dir` after
        stitching the GIF animation.
    forward_only_animation : bool, default ``False``
        Whether to generate the animation in the forward direction only.
        By default, the animation will play forward and then reverse.
    """

    def __init__(self, *, decimals: int, in_notebook: bool, output_dir: (
        str | Path | None)=None, write_images: bool=True, write_data: bool=
        False, seed: (int | None)=None, num_frames: int=100, keep_frames:
        bool=False, forward_only_animation: bool=False) ->None:
        self.decimals = decimals
        self.in_notebook = in_notebook
        self.output_dir = Path(output_dir) if output_dir else None
        self.write_images = write_images
        self.write_data = write_data
        self.num_frames = num_frames
        self.keep_frames = keep_frames
        self.forward_only_animation = forward_only_animation
        
        if seed is not None:
            np.random.seed(seed)
            
        if self.output_dir and not self.output_dir.exists():
            self.output_dir.mkdir(parents=True)

    def _select_frames(self, iterations: int, ramp_in: bool, ramp_out: bool,
        freeze_for: int) ->list:
        frames = []
        if freeze_for > 0:
            frames.extend([0] * freeze_for)
            
        total_frames = self.num_frames - (2 * freeze_for if freeze_for > 0 else 0)
        
        if ramp_in and ramp_out:
            mid = total_frames // 2
            first_half = np.linspace(0, iterations//2, mid, dtype=int)
            second_half = np.linspace(iterations//2, iterations, total_frames - mid, dtype=int)
            frames.extend(first_half)
            frames.extend(second_half)
        elif ramp_in:
            frames.extend(np.linspace(0, iterations, total_frames, dtype=int))
        elif ramp_out:
            frames.extend(np.linspace(0, iterations, total_frames, dtype=int))
        else:
            frames.extend(np.linspace(0, iterations, total_frames, dtype=int))
            
        if freeze_for > 0:
            frames.extend([iterations] * freeze_for)
            
        return sorted(set(frames))

    def _record_frames(self, data: pd.DataFrame, bounds: BoundingBox,
        base_file_name: str, count: int, frame_number: int) ->int:
        if not self.write_images and not self.write_data:
            return frame_number
            
        for _ in range(count):
            if self.write_images:
                plot(data, bounds, self.output_dir / f"{base_file_name}_{frame_number:04d}.png")
            if self.write_data:
                data.to_csv(self.output_dir / f"{base_file_name}_{frame_number:04d}.csv", index=False)
            frame_number += 1
        return frame_number

    def _is_close_enough(self, df1: pd.DataFrame, df2: pd.DataFrame) ->bool:
        stats1 = get_summary_statistics(df1)
        stats2 = get_summary_statistics(df2)
        return np.allclose(stats1, stats2, rtol=0, atol=10**-self.decimals)

    def _perturb(self, data: pd.DataFrame, target_shape: Shape, *, shake:
        Number, allowed_dist: Number, temp: Number, bounds: BoundingBox
        ) ->pd.DataFrame:
        data = data.copy()
        idx = np.random.choice(len(data))
        original_point = data.iloc[idx].copy()
        
        while True:
            perturbation = np.random.normal(0, shake, 2)
            new_point = original_point + perturbation
            
            if bounds.contains(new_point):
                dist = target_shape.distance_to_shape(new_point)
                if dist <= allowed_dist:
                    data.iloc[idx] = new_point
                    if self._is_close_enough(data, data.assign(**{original_point.name: original_point})):
                        return data
                    else:
                        data.iloc[idx] = original_point
                        continue
                        
        return data

    def morph(self, start_shape: Dataset, target_shape: Shape, *,
        iterations: int=100000, max_temp: Number=0.4, min_temp: Number=0,
        min_shake: Number=0.3, max_shake: Number=1, allowed_dist: Number=2,
        ramp_in: bool=False, ramp_out: bool=False, freeze_for: int=0
        ) ->pd.DataFrame:
        data = start_shape.data.copy()
        bounds = start_shape.bounds
        base_file_name = f"morph_{start_shape.name}_to_{target_shape.name}"
        
        frames_to_capture = self._select_frames(iterations, ramp_in, ramp_out, freeze_for)
        frame_number = self._record_frames(data, bounds, base_file_name, 1, 0)
        
        for i in tqdm.tqdm(range(iterations), disable=not self.in_notebook):
            progress = i / iterations
            temp = max_temp + (min_temp - max_temp) * progress
            shake = max_shake + (min_shake - max_shake) * progress
            
            new_data = self._perturb(data, target_shape, shake=shake, 
                                   allowed_dist=allowed_dist, temp=temp, bounds=bounds)
            
            if i in frames_to_capture:
                frame_number = self._record_frames(new_data, bounds, base_file_name, 1, frame_number)
                
            data = new_data
            
        if self.write_images and len(frames_to_capture) > 1:
            stitch_gif_animation(
                self.output_dir,
                base_file_name,
                keep_frames=self.keep_frames,
                forward_only=self.forward_only_animation
            )
            
        return data
