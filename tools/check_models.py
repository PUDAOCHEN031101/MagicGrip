#!/usr/bin/env python3
"""Read-only checks for the project's binary STL files. Coordinates use source units."""
from collections import defaultdict
from hashlib import sha256
import json
import math
from pathlib import Path
from struct import Struct


TRIANGLE = Struct("<12fH")
COUNT = Struct("<I")
HARDWARE = Path(__file__).resolve().parents[1] / "hardware"


def inspect_model(path: Path) -> dict:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular model: {path.name}")
    data = path.read_bytes()
    if len(data) < 84:
        raise ValueError(f"Missing binary STL header: {path.name}")
    count, = COUNT.unpack_from(data, 80)
    if not count or len(data) != 84 + count * TRIANGLE.size:
        raise ValueError(f"Triangle count does not match file length: {path.name}")
    low = [math.inf] * 3
    high = [-math.inf] * 3
    for record in TRIANGLE.iter_unpack(memoryview(data)[84:]):
        if not all(map(math.isfinite, record[:12])):
            raise ValueError(f"Non-finite STL coordinate or normal: {path.name}")
        for i in range(3, 12):
            axis = i % 3
            low[axis] = min(low[axis], record[i])
            high[axis] = max(high[axis], record[i])
    return {"file": path.name, "triangles": count,
            "extents": [round(b - a, 5) for a, b in zip(low, high)],
            "sha256": sha256(data).hexdigest()}


def inventory(folder: Path = HARDWARE) -> dict:
    models = [inspect_model(path) for path in sorted(folder.glob("*.stl"))]
    if not models:
        raise ValueError("No binary STL files found")
    names = defaultdict(list)
    for model in models:
        names[model["sha256"]].append(model["file"])
    return {"files": len(models), "distinct_bytes": len(names),
            "identical": [group for group in names.values() if len(group) > 1], "models": models}


if __name__ == "__main__":
    try:
        print(json.dumps(inventory(), indent=2))
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
