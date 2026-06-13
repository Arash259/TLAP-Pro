"""
graph_cluster.py
Graph‑based clustering of atoms using a cutoff radius and minimum cluster size.
"""

import argparse
import numpy as np
from scipy.spatial import cKDTree
from ase.io import read

def compute_grain_size(atoms, threshold, min_cluster):
    positions = atoms.get_positions()
    tree = cKDTree(positions)
    # Build adjacency matrix based on distance < threshold
    adj_list = tree.query_pairs(threshold)
    # Union‑find clustering
    parent = list(range(len(positions)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x,y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[ry] = rx
    for i,j in adj_list:
        union(i,j)
    # Count cluster sizes
    clusters = {}
    for i in range(len(positions)):
        root = find(i)
        clusters[root] = clusters.get(root, 0) + 1
    # Filter clusters by minimum size
    valid_clusters = [sz for sz in clusters.values() if sz >= min_cluster]
    # Approximate grain size assuming spherical grains: diameter = 2 * (3*vol/(4π))^(1/3), volume = n_atoms * atomic_volume
    atomic_volume = 12.0  # Ang^3 (approx)
    total_volume = sum(sz * atomic_volume for sz in valid_clusters)
    n_grains = len(valid_clusters)
    if n_grains == 0:
        return 0.0
    avg_vol = total_volume / n_grains
    avg_diameter_nm = 2.0 * (3.0 * avg_vol / (4.0 * np.pi)) ** (1.0/3.0) / 10.0  # to nm
    return avg_diameter_nm

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--threshold", type=float, default=0.8)
    parser.add_argument("--min_cluster", type=int, default=20)
    args = parser.parse_args()
    
    atoms = read(args.input)
    size = compute_grain_size(atoms, args.threshold, args.min_cluster)
    with open(args.output, "w") as f:
        f.write(f"{size:.3f}\n")

if __name__ == "__main__":
    main()