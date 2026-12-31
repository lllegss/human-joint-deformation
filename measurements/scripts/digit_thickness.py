"""Compare corresponding cross sections in two poses. Python 3.9+, standard library."""
import argparse
import json
from math import dist, isfinite
from pathlib import Path


def vector(a, b):
    return [x - y for x, y in zip(a, b)]


def sections(pairs):
    if not isinstance(pairs, (list, tuple)) or len(pairs) < 3:
        raise ValueError("Need at least three ordered pairs per digit")
    centres = []
    for a, b in pairs:
        if any(len(p) != 3 or not all(map(isfinite, p)) for p in (a, b)):
            raise ValueError("Expected finite XYZ points")
        centres.append([(x + y) / 2 for x, y in zip(a, b)])
    for i, (a, b) in enumerate(pairs[1:-1], start=1):
        tangent = vector(centres[i + 1], centres[i - 1])
        span = dist(centres[i + 1], centres[i - 1])
        if not span or not isfinite(span):
            raise ValueError(f"No local direction at section {i}, sample more densely")
        axis = [x / span for x in tangent]
        chord = vector(a, b)
        slide = sum(x * y for x, y in zip(chord, axis))
        thickness = dist(chord, [slide * x for x in axis])
        if not isfinite(thickness):
            raise ValueError(f"Non-finite thickness at section {i}")
        yield thickness


def compare(rest, pose):
    if len(rest) != len(pose):
        raise ValueError("Rest and pose must describe the same material points")
    rows = []
    for i, (a, b) in enumerate(zip(sections(rest), sections(pose)), start=1):
        if not a:
            raise ValueError(f"Zero reference thickness at section {i}")
        if not isfinite(b / a):
            raise ValueError(f"Non-finite thickness ratio at section {i}")
        rows.append(dict(index=i, rest=a, posed=b, ratio=b / a))
    return dict(thinnest=min(rows, key=lambda row: row["ratio"]), sections=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="JSON mapping labels to rest/posed arrays of XYZ pairs")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict) or not data:
            raise ValueError("Expected at least one labelled comparison")
        result = {name: compare(row["rest"], row["posed"]) for name, row in data.items()}
        print(json.dumps(result, allow_nan=False))
    except (OSError, KeyError, TypeError, ValueError, OverflowError) as exc:
        parser.error(str(exc))
