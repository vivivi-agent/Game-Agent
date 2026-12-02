#!/usr/bin/env python3
"""Bounded geometry search for a puzzle transcribed from its visible board."""

import json
import sys


def integer(value, low, high):
    if isinstance(value, bool) or not isinstance(value, int) or not low <= value <= high:
        raise ValueError("Invalid integer in puzzle specification")
    return value


def cells(value, rows, cols):
    result = set()
    for pair in value:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise ValueError("Cells must be row/column pairs")
        point = (integer(pair[0], 0, rows - 1), integer(pair[1], 0, cols - 1))
        if point in result:
            raise ValueError("Duplicate cell; use double_occupied for existing overlaps")
        result.add(point)
    return result


def solve_spec(spec):
    rows = integer(spec["rows"], 1, 30)
    cols = integer(spec["cols"], 1, 30)
    overlap = integer(spec.get("overlap", 0), 0, rows * cols)
    max_nodes = integer(spec.get("max_nodes", 100000), 1, 2000000)
    blocked = cells(spec.get("blocked", []), rows, cols)
    fixed = cells(spec.get("fixed", []), rows, cols)
    doubled = cells(spec.get("double_occupied", []), rows, cols)
    if fixed & blocked or not doubled <= fixed or len(doubled) > overlap:
        raise ValueError("Initial occupied cells violate the board or overlap limit")
    shapes = spec["shapes"]
    sequences = spec["sequences"]
    if not shapes or not isinstance(shapes, dict) or not isinstance(sequences, list) or len(sequences) > 256:
        raise ValueError("Supply named shapes and at most 256 candidate sequences")
    if not isinstance(spec.get("allow_rotation", True), bool):
        raise ValueError("allow_rotation must be boolean")
    normalized = {}
    for name, original in shapes.items():
        shape = cells(original, 30, 30)
        if not isinstance(name, str) or not name or not shape:
            raise ValueError("Every shape needs a name and at least one cell")
        min_row, min_col = min(r for r, _ in shape), min(c for _, c in shape)
        normalized[name] = {(r - min_row, c - min_col) for r, c in shape}
    for sequence in sequences:
        if not isinstance(sequence, list) or len(sequence) > 64 or any(name not in normalized for name in sequence):
            raise ValueError("Invalid candidate piece sequence")

    def mask(points):
        result = 0
        for r, c in points:
            result |= 1 << (r * cols + c)
        return result

    board = mask({(r, c) for r in range(rows) for c in range(cols)} - blocked)
    occupied_mask, doubled_mask = mask(fixed), mask(doubled)
    nodes = 0

    class SearchLimit(Exception):
        pass

    for sequence in sequences:
        for rotations in ((False, True) if spec.get("allow_rotation", True) else (False,)):
            positions = {}
            for name, original in normalized.items():
                shape, seen, placements = original, set(), []
                for rotation in range(4 if rotations else 1):
                    height, width = max(r for r, _ in shape) + 1, max(c for _, c in shape) + 1
                    signature = tuple(sorted(shape))
                    if signature not in seen:
                        seen.add(signature)
                        for r in range(rows - height + 1):
                            for c in range(cols - width + 1):
                                bits = mask({(r + dr, c + dc) for dr, dc in shape})
                                if bits & board == bits:
                                    placements.append((bits, r, c, rotation, height, width))
                    shape = {(c, height - 1 - r) for r, c in shape}
                positions[name] = placements
            visited = set()

            def search(occupied, shared, index, result):
                nonlocal nodes
                if nodes >= max_nodes:
                    raise SearchLimit
                nodes += 1
                if index == len(sequence):
                    return result
                key = (occupied, shared, index)
                if key in visited:
                    return None
                visited.add(key)
                name = sequence[index]
                candidates = sorted(positions[name], key=lambda p: bin(p[0] & occupied).count("1"))
                for bits, r, c, rotation, height, width in candidates:
                    if bits & shared:
                        continue
                    new_shared = shared | (bits & occupied)
                    if bin(new_shared).count("1") > overlap:
                        continue
                    found = search(occupied | bits, new_shared, index + 1,
                                   result + [[name, r, c, rotation, height, width]])
                    if found is not None:
                        return found
                return None

            try:
                result = search(occupied_mask, doubled_mask, 0, [])
            except SearchLimit:
                return {"status": "search_limit", "solution": None, "nodes": nodes}
            if result is not None:
                return {"status": "solved", "solution": result, "sequence": sequence, "nodes": nodes}
    return {"status": "unsatisfiable", "solution": None, "nodes": nodes}


def main():
    try:
        print(json.dumps(solve_spec(json.load(sys.stdin))))
    except (ValueError, TypeError, KeyError) as error:
        print(json.dumps({"status": "invalid_spec", "error": str(error)}))
        sys.exit(1)


if __name__ == "__main__":
    main()
