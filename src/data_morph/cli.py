"""Run Data Morph CLI from start shape to end shape preserving summary statistics."""

from __future__ import annotations

import argparse
import sys
from typing import TYPE_CHECKING

from . import __version__
from .data.loader import DataLoader
from .morpher import DataMorpher
from .shapes.factory import ShapeFactory

if TYPE_CHECKING:
    from collections.abc import Sequence

ARG_DEFAULTS = {
    'output_dir': 'morphed_data',
    'decimals': 2,
    'min_shake': 0.3,
    'iterations': 100_000,
    'freeze': 0,
}


def generate_parser() ->argparse.ArgumentParser:
    """
    Generate an argument parser for the CLI.

    Returns
    -------
    argparse.argparse.ArgumentParser
        Argument parser class for the CLI.
    """
    parser = argparse.ArgumentParser(
        description='Morph data from start shape to target shape while preserving statistics.'
    )
    
    # Required arguments
    parser.add_argument(
        'start_shape',
        nargs='+',
        help='Starting shape(s) for the morphing process.',
    )
    parser.add_argument(
        'target_shape',
        nargs='+',
        help='Target shape(s) for the morphing process (use "all" for all available shapes).',
    )
    
    # Optional arguments
    parser.add_argument(
        '--output-dir',
        default=ARG_DEFAULTS['output_dir'],
        help=f"Directory to save output (default: {ARG_DEFAULTS['output_dir']}).",
    )
    parser.add_argument(
        '--scale',
        type=float,
        default=1.0,
        help='Scale factor for the dataset (default: 1.0).',
    )
    parser.add_argument(
        '--write-data',
        action='store_true',
        help='Write intermediate data to files.',
    )
    parser.add_argument(
        '--keep-frames',
        action='store_true',
        help='Keep individual animation frames.',
    )
    parser.add_argument(
        '--forward-only',
        action='store_true',
        help='Only animate forward morph (no reverse).',
    )
    parser.add_argument(
        '--seed',
        type=int,
        help='Random seed for reproducibility.',
    )
    
    # Morphing parameters
    parser.add_argument(
        '--decimals',
        type=int,
        default=ARG_DEFAULTS['decimals'],
        help=f"Number of decimal places to preserve (default: {ARG_DEFAULTS['decimals']}).",
    )
    parser.add_argument(
        '--iterations',
        type=int,
        default=ARG_DEFAULTS['iterations'],
        help=f"Number of iterations for morphing (default: {ARG_DEFAULTS['iterations']}).",
    )
    parser.add_argument(
        '--shake',
        type=float,
        dest='min_shake',
        default=ARG_DEFAULTS['min_shake'],
        help=f"Minimum shake parameter (default: {ARG_DEFAULTS['min_shake']}).",
    )
    parser.add_argument(
        '--ramp-in',
        action='store_true',
        help='Ramp in the shake parameter.',
    )
    parser.add_argument(
        '--ramp-out',
        action='store_true',
        help='Ramp out the shake parameter.',
    )
    parser.add_argument(
        '--freeze',
        type=int,
        dest='freeze',
        default=ARG_DEFAULTS['freeze'],
        help=f"Freeze initial shape for N iterations (default: {ARG_DEFAULTS['freeze']}).",
    )
    
    # Version flag
    parser.add_argument(
        '-v', '--version',
        action='version',
        version=f'%(prog)s {__version__}',
    )
    
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    """
    Run Data Morph as a script.

    Parameters
    ----------
    argv : Sequence[str] | None, optional
        Makes it possible to pass in options without running on
        the command line.
    """

    args = generate_parser().parse_args(argv)

    target_shapes = (
        ShapeFactory.AVAILABLE_SHAPES
        if args.target_shape == 'all' or 'all' in args.target_shape
        else set(args.target_shape).intersection(ShapeFactory.AVAILABLE_SHAPES)
    )
    if not target_shapes:
        raise ValueError(
            'No valid target shapes were provided. Valid options are '
            f"""'{"', '".join(ShapeFactory.AVAILABLE_SHAPES)}'."""
        )

    for start_shape in args.start_shape:
        dataset = DataLoader.load_dataset(start_shape, scale=args.scale)
        print(f"Processing starter shape '{dataset.name}'", file=sys.stderr)

        shape_factory = ShapeFactory(dataset)
        morpher = DataMorpher(
            decimals=args.decimals,
            output_dir=args.output_dir,
            write_data=args.write_data,
            seed=args.seed,
            keep_frames=args.keep_frames,
            forward_only_animation=args.forward_only,
            num_frames=100,
            in_notebook=False,
        )

        total_shapes = len(target_shapes)
        for i, target_shape in enumerate(target_shapes, start=1):
            if total_shapes > 1:
                print(f'Morphing shape {i} of {total_shapes}', file=sys.stderr)
            _ = morpher.morph(
                start_shape=dataset,
                target_shape=shape_factory.generate_shape(target_shape),
                iterations=args.iterations,
                min_shake=args.shake,
                ramp_in=args.ramp_in,
                ramp_out=args.ramp_out,
                freeze_for=args.freeze,
            )
