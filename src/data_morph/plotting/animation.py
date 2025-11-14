"""Utility functions for animations."""

from __future__ import annotations

import math
from functools import wraps
from pathlib import Path
from typing import TYPE_CHECKING, Callable

from PIL import Image

if TYPE_CHECKING:
    from ..shapes.bases.shape import Shape


def stitch_gif_animation(output_dir: (str | Path), start_shape: str,
    target_shape: (str | Shape), keep_frames: bool=False,
    forward_only_animation: bool=False) ->None:
    """
    Stitch frames together into a GIF animation.

    Parameters
    ----------
    output_dir : str or pathlib.Path
        The output directory to save the animation to. Note that the frames to
        stitch together must be in here as well.
    start_shape : str
        The starting shape.
    target_shape : str or Shape
        The target shape for the morphing.
    keep_frames : bool, default ``False``
        Whether to keep the individual frames after creating the animation.
    forward_only_animation : bool, default ``False``
        Whether to only play the animation in the forward direction rather than
        animating in both forward and reverse.

    See Also
    --------
    PIL.Image
        Frames are stitched together with Pillow.
    """
    output_dir = Path(output_dir) if isinstance(output_dir, str) else output_dir
    if not output_dir.exists():
        raise FileNotFoundError(f"Directory {output_dir} does not exist")
    
    # Get all frame files sorted numerically
    frame_files = sorted(
        output_dir.glob("frame_*.png"),
        key=lambda x: int(x.stem.split("_")[1])
    )
    
    if not frame_files:
        raise FileNotFoundError("No frame files found in directory")
    
    # Open all frames
    frames = [Image.open(frame) for frame in frame_files]
    
    # If not forward only, add reversed frames (excluding last to avoid duplicate)
    if not forward_only_animation:
        frames += frames[-2::-1]  # Reverse excluding last frame
    
    # Determine output filename based on shapes
    target_shape_name = target_shape if isinstance(target_shape, str) else target_shape.name
    gif_path = output_dir / f"{start_shape}_to_{target_shape_name}.gif"
    
    # Save as GIF with reasonable defaults
    frames[0].save(
        gif_path,
        format="GIF",
        append_images=frames[1:],
        save_all=True,
        duration=100,  # 100ms per frame
        loop=0,  # Infinite loop
        optimize=True
    )
    
    # Close all frames
    for frame in frames:
        frame.close()
    
    # Delete frames if not keeping them
    if not keep_frames:
        for frame_file in frame_files:
            frame_file.unlink()


def check_step(
    easing_function: Callable[[int | float], int | float],
) -> Callable[[int | float], int | float]:
    """
    Decorator to check if the step is a float or int and if it is between 0 and 1.

    Parameters
    ----------
    easing_function : Callable
        The easing function to be checked.

    Returns
    -------
    Callable
        The easing function with the check for the step.
    """

    @wraps(easing_function)
    def wrapper(step: int | float) -> int | float:
        """
        Wrapper function to check the step.

        Parameters
        ----------
        step : int or float
            The current step of the animation, from 0 to 1.

        Returns
        -------
        int or float
            The eased value at the current step, from 0.0 to 1.0.
        """
        if not (isinstance(step, (int, float)) and 0 <= step <= 1):
            raise ValueError('Step must be an integer or float, between 0 and 1.')
        return easing_function(step)

    return wrapper


@check_step
def ease_in_sine(step: int | float) -> float:
    """
    An ease-in sinusoidal function to generate animation steps (slow to fast).

    Parameters
    ----------
    step : int or float
        The current step of the animation, from 0 to 1.

    Returns
    -------
    float
        The eased value at the current step, from 0.0 to 1.0.
    """
    return -1 * math.cos(step * math.pi / 2) + 1


@check_step
def ease_out_sine(step: int | float) -> float:
    """
    An ease-out sinusoidal function to generate animation steps (fast to slow).

    Parameters
    ----------
    step : int or float
        The current step of the animation, from 0 to 1.

    Returns
    -------
    float
        The eased value at the current step, from 0.0 to 1.0.
    """
    return math.sin(step * math.pi / 2)


@check_step
def ease_in_out_sine(step: int | float) -> float:
    """
    An ease-in and ease-out sinusoidal function to generate animation steps (slow to fast to slow).

    Parameters
    ----------
    step : int or float
        The current step of the animation, from 0 to 1.

    Returns
    -------
    float
        The eased value at the current step, from 0.0 to 1.0.
    """
    return -0.5 * (math.cos(math.pi * step) - 1)


@check_step
def ease_in_out_quadratic(step: int | float) -> int | float:
    """
    An ease-in and ease-out quadratic function to generate animation steps (slow to fast to slow).

    Parameters
    ----------
    step : int or float
        The current step of the animation, from 0 to 1.

    Returns
    -------
    int or float
        The eased value at the current step, from 0.0 to 1.0.
    """
    if step < 0.5:
        return 2 * step**2
    step = step * 2 - 1
    return -0.5 * (step * (step - 2) - 1)


@check_step
def linear(step: int | float) -> int | float:
    """
    A linear function to generate animation steps.

    Parameters
    ----------
    step : int or float
        The current step of the animation, from 0 to 1.

    Returns
    -------
    int or float
        The eased value at the current step, from 0.0 to 1.0.
    """
    return step
