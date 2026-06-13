"""
ovito_grain.py
Uses OVITO's GrainSegmentation modifier to compute average grain size.
"""

import sys
import argparse
from ovito.io import import_file, export_file
from ovito.modifiers import GrainSegmentationModifier

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--cutoff", type=float, default=0.8)
    parser.add_argument("--min_grain", type=float, default=2.0)
    parser.add_argument("--smooth", type=int, default=5)
    args = parser.parse_args()
    
    pipeline = import_file(args.input)
    modifier = GrainSegmentationModifier(
        cutoff=args.cutoff,
        min_grain_size=args.min_grain,
        smoothing_iterations=args.smooth
    )
    pipeline.modifiers.append(modifier)
    data = pipeline.compute()
    # Compute average grain size from the GrainSize property
    grain_sizes = data.particles['GrainSize']  # in nanometers? OVITO gives in Å? Convert.
    # Assume size in Angstrom; convert to nm:
    sizes_nm = grain_sizes / 10.0
    avg_grain_size = sizes_nm.mean()
    with open(args.output, "w") as f:
        f.write(f"{avg_grain_size:.3f}\n")

if __name__ == "__main__":
    main()