#!/bin/sh
set -eu
src=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for name in independent_bound independent_tables ranked_markets; do
    "${CXX:-g++}" -std=c++17 -O2 "$src/$name.cpp" -o "$work/$name"
done
python3 -B "$src/window_bound.py" > "$work/window"
"$work/independent_bound" > "$work/seven"
"$work/independent_tables" > "$work/tables"
"$work/ranked_markets" 8 1 > "$work/chains"
python3 - "$work" <<'PY'
import ast
from pathlib import Path
import sys

work = Path(sys.argv[1])
rows = [ast.literal_eval(line.split("upper by defects ")[1])
        for line in (work/"window").read_text().splitlines()]
assert len(rows) == 7
assert list(map(max, zip(*rows))) == [284,288,268,256,244,216,188,166]
assert (work/"seven").read_text().strip().endswith("284 288 268")
by_position = [tuple(map(int,line.split())) for line in (work/"tables").read_text().splitlines()]
assert [row[:3] for row in by_position] == list(zip(range(8),
    [512,386,3120,632,6300,632,3120,386],[268,226,248,214,248,214,248,226]))
assert "tables=15088 max=268 ties=8" in (work/"chains").read_text().splitlines()[0]
print("PASS: order-eight Latin upper bound 268, with direct attainment.")
PY
