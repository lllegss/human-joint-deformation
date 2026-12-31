"""Read-only geometry checks for posed human meshes. Python standard library only."""

from math import dist, hypot, isfinite
from operator import index
from statistics import median


def _point(point):
    x, y, z = map(float, point)
    if not all(map(isfinite, (x, y, z))):
        raise ValueError("Expected finite XYZ coordinates")
    return x, y, z


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w - z*v, z*u - x*w, x*v - y*u


def face_metrics(points, faces, region=None):
    """Map face IDs to edge ratio and corner diagnostics for triangles and quads.

    IDs are zero-based. Select faces with at least one vertex in region.
    A fold is a local warning, not evidence of interpenetration. A whole face
    reversing as a unit cannot be detected from a single pose.
    """
    selected = None if region is None else set(map(index, region))
    if selected is not None and any(i < 0 or i >= len(points) for i in selected):
        raise IndexError("Region contains an invalid vertex ID")
    results = {}
    for fid, face in enumerate(faces):
        ids = tuple(map(index, face))
        if selected is not None and selected.isdisjoint(ids):
            continue
        if len(ids) not in (3, 4):
            raise ValueError(f"Face {fid} must be a triangle or a quad")
        if min(ids) < 0 or max(ids) >= len(points):
            raise IndexError(f"Face {fid} contains an invalid vertex ID")
        vertices = [_point(points[i]) for i in ids]
        edges = [tuple(b - a for a, b in zip(vertices[i-1], p))
                 for i, p in enumerate(vertices)]
        lengths = [hypot(*e) for e in edges]
        longest, shortest = max(lengths), min(lengths)
        # Divide by the largest edge so the degeneracy check is scale independent.
        scaled = [tuple(x / longest for x in e) for e in edges] if longest else edges
        corners = [_cross(scaled[i-1], e) for i, e in enumerate(scaled)]
        sizes = [hypot(*n) for n in corners]
        degenerate = min(sizes) <= 1e-12
        folded = False
        if not degenerate and len(ids) == 4:
            normals = [tuple(x / size for x in n) for n, size in zip(corners, sizes)]
            total = tuple(map(sum, zip(*normals)))
            folded = hypot(*total) <= 1e-12 or any(_dot(n, total) < 0 for n in normals)
        results[fid] = {
            "edge_ratio": longest / shortest if shortest else None,
            "degenerate": degenerate,
            "folded": folded,
        }
    return results


def bone_deviation(expected, actual):
    """Compare corresponding bone-attached and skinned XYZ positions in one space."""
    if not len(expected) or len(expected) != len(actual):
        raise ValueError("Expected matching nonempty point lists")
    values = sorted(dist(_point(a), _point(b)) for a, b in zip(expected, actual))
    n = len(values)
    return {"count": n, "median": median(values), "p90": values[(9*n - 1)//10]}
