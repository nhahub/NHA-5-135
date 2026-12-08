"""8-way dihedral perceptual hash near-duplicate clustering (REV-06)."""

from __future__ import annotations

from pathlib import Path

import imagehash
from PIL import Image


def compute_dihedral_phashes(image_path: Path, hash_size: int = 8) -> list[imagehash.ImageHash]:
    """Return all 8 dihedral pHashes (4 rotations x 2 mirror flips) for an image."""
    with Image.open(image_path) as img:
        gray = img.convert("L")
        variants = []
        for k in range(4):
            rotated = gray.rotate(90 * k)
            variants.append(rotated)
            variants.append(rotated.transpose(Image.Transpose.FLIP_LEFT_RIGHT))
        return [imagehash.phash(v, hash_size=hash_size) for v in variants]


def cluster_near_duplicates(
    image_paths: list[Path],
    max_hamming_dist: int = 4,
    hash_size: int = 8,
) -> dict[Path, int]:
    """Group images sharing any dihedral pHash within max_hamming_dist via Union-Find."""
    n = len(image_paths)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    hashes = [compute_dihedral_phashes(p, hash_size=hash_size) for p in image_paths]
    for i in range(n):
        base_h = hashes[i][0]
        for j in range(i + 1, n):
            if any((base_h - h_j) <= max_hamming_dist for h_j in hashes[j]):
                union(i, j)

    roots = {find(i) for i in range(n)}
    root_to_cluster = {r: idx for idx, r in enumerate(sorted(roots))}
    return {image_paths[i]: root_to_cluster[find(i)] for i in range(n)}
