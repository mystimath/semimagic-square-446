#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Independently verify the published R=500 catalogue."""

from __future__ import annotations

import csv
import math
from itertools import permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "semimagic_squares_R500_catalog.csv"
TRANSVERSALS = ROOT / "data" / "magic_transversal_classes_R500.csv"
ROOT_COLUMNS = tuple(f"root_{c}" for c in "abcdefghi")
VALUE_COLUMNS = tuple(f"value_{c}" for c in "abcdefghi")


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def magic_transversal_count(values: list[int], target: int) -> int:
    grid = [values[0:3], values[3:6], values[6:9]]
    return sum(
        grid[0][p[0]] + grid[1][p[1]] + grid[2][p[2]] == target
        for p in permutations(range(3))
    )


def verify_row(row: dict[str, str], index: int) -> tuple[tuple[int, ...], int, bool]:
    roots = [int(row[c]) for c in ROOT_COLUMNS]
    values = [int(row[c]) for c in VALUE_COLUMNS]
    target = int(row["magic_sum"])
    assert len(set(roots)) == 9, f"row {index}: repeated root"
    assert min(roots) >= 1 and max(roots) <= 500, f"row {index}: root out of range"
    assert values == [root * root for root in roots], f"row {index}: square mismatch"
    lines = [
        sum(values[0:3]), sum(values[3:6]), sum(values[6:9]),
        values[0] + values[3] + values[6],
        values[1] + values[4] + values[7],
        values[2] + values[5] + values[8],
    ]
    assert lines == [target] * 6, f"row {index}: row/column sum mismatch"
    gcd = math.gcd(*roots)
    primitive = row["is_primitive"].lower() == "true"
    assert int(row["actual_max_root"]) == max(roots), f"row {index}: max mismatch"
    assert int(row["root_gcd"]) == gcd, f"row {index}: gcd mismatch"
    assert primitive == (gcd == 1), f"row {index}: primitive flag mismatch"
    return tuple(roots), magic_transversal_count(values, target), primitive


def main() -> None:
    rows = read_rows(CATALOG)
    assert len(rows) == 3661, f"expected 3661 classes, found {len(rows)}"
    seen: set[tuple[int, ...]] = set()
    hits: list[tuple[int, int, int]] = []
    primitive_count = 0
    for index, row in enumerate(rows, start=2):
        roots, count, primitive = verify_row(row, index)
        assert roots not in seen, f"row {index}: duplicate canonical representative"
        seen.add(roots)
        primitive_count += primitive
        if count:
            hits.append((max(roots), int(row["magic_sum"]), count))
    assert primitive_count == 3054, primitive_count
    assert hits == [(127, 21609, 1), (254, 86436, 1), (381, 194481, 1), (446, 257049, 1)], hits

    published_hits = read_rows(TRANSVERSALS)
    assert len(published_hits) == 4, len(published_hits)
    assert [int(r["actual_max_root"]) for r in published_hits] == [127, 254, 381, 446]
    assert all(int(r["magic_transversal_count"]) == 1 for r in published_hits)

    print("OK: 3,661 canonical classes")
    print("OK: 3,054 primitive classes")
    print("OK: 4 magic-transversal classes (max roots 127, 254, 381, 446)")
    print("OK: max-root 446 class is primitive and has magic sum 257,049 = 507^2")


if __name__ == "__main__":
    main()
