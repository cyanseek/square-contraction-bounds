"""Recompute the aggregate cost directly from Vachharajani's pinned board.

Usage: python3 board_check.py path/to/incumbent.board.json
For a network-free first pass use check.py instead.
"""

import csv
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

SHA = "923dac7316257cad3248797fb6646a9b252202c57d8a1011e7e0d46c343fc3e8"
BASE = Path(__file__).resolve().parent


def check(test, label):
    if not test:
        raise ValueError(label)


def board_inputs(data):
    check(hashlib.sha256(data).hexdigest() == SHA, "board hash")
    raw = json.loads(data)
    u = raw["unit"]
    h = raw["wall"]
    check(u == 100*h["unit"] and u % raw["corner_unit"] == 0, "units")
    scale = u // raw["corner_unit"]

    corner = [[scale*y for y in row] for row in raw["corner_pixels"]]
    for a, b, mass in raw["repairs"]:
        corner[a][b] += mass
        if a != b:
            corner[b][a] += mass
    corner = [[100*x for x in row] for row in corner]
    edge = [100*x for x in h["area"]]

    # Each horizontal rail is a left cap, a periodic middle and a
    # reversed right cap. Each entry is mass on a tenth of a unit.
    caps = [[scale*y for y in row] for row in raw["corner_segments"]]
    for y, x, extra in raw["line_additions"]:
        caps[y][x] += extra
    for i in range(6):
        factor = 100 if i in (0, 5) else 50
        caps.append([factor*r[i] for r in h["transverse"]])
    along = [[50*x for x in row+row[::-1]] for row in h["horizontal"]]
    return u, corner, edge, caps, along


def totals(k, inputs):
    u, corner, edge, caps, along = inputs
    r = k-20
    side = edge+[u]*r+edge[::-1]
    walls = [row+[w]*r+row[::-1] for row, w in zip(corner, edge)]
    mat = walls+[side]*r+walls[::-1]
    check(all(len(row) == k and min(row) >= 0 for row in mat), "cells")
    variation = 0
    for lines in (mat, zip(*mat)):
        for line in lines:
            variation += sum(abs(x-y) for x, y in zip(line, line[1:]))

    total = reserve = minima = 0
    for y in range(10*k+1):
        dy = min(y, 10*k-y)
        if dy <= 100:
            cap, period = caps[dy], along[dy]
        else:
            cap, period = caps[100+min(y % 10, -y % 10)], [0]*10
        rail = cap+period*r+cap[::-1]
        check(len(rail) == 10*k and min(rail) >= 0, "rails")
        total += sum(rail)
        if dy <= 100:
            minima += 10*min(period)
            for x in range(len(rail)):
                reserve += min(rail[max(0, x-15):x+16])

    a, v, s, h, j, g = [F(x, u) for x in
                         (sum(map(sum, mat)), variation, sum(side),
                          total, reserve, minima)]
    check(a+2*h == k*k-F(2197817169088645079, 312500000000000000), "mass")
    check(g == F("1.175961869"), "minima")
    check(j >= F("31.06575")+(k-29)*g, "reserve")
    t = k-31
    check(a == F(1819128491899484409, 6250000000000000)+t*(t+F("34.287901684")), "area")
    check(v == F(428685403287138747, 6250000000000000)+t*F("3.999999948"), "jumps")
    check(s == k-F("13.856049158"), "column")
    return a, v, s, h, j, g


def audit(row, boards):
    k, n = int(row["k"]), int(row["n"])
    a, v, s, h, j, g = boards[k]
    w, beta, L = (F(row[key]) for key in ("w", "beta", "L"))
    W = k-F("21.44")-w
    e = (k-L)/(W+k*beta)
    b = beta*e
    check(k >= 29 and w > 0 and W >= w, "ramps")
    check(0 < e <= F(3, 200) and 0 < beta <= F(7, 500), "shape")
    check((b-e*e*(F(13, 100)+F(26, 125)*beta))*w > F(13, 400)*e, "fit")
    check(1-b-e > max(F(59, 60), F(50, 51)), "slope")
    check(2*W > 1+1/w, "shortened chord")
    # Integrate the Jacobian, add step and rotation errors, then
    # subtract the unused mass on both families of rails.
    integral = (1-b)**2*a - 2*(1-b)*e*W*s + (e*W)**2
    strip = F(177, 250)*b
    steps = strip*(1+2*strip)*v
    rotation = F(13, 50)*F(203, 200)*e*(W+1+F(51, 100)/w)
    unspent = 2*b*j + e*g*(W-F(1, 2)-F(1, 2)/w)
    gap = n - (integral+steps+rotation+2*h-unspent)
    check(gap > 0, "direct budget")
    print(n, "direct margin x 10^9 >=", int(gap*10**9))


def main(file):
    inputs = board_inputs(Path(file).read_bytes())
    boards = {k: totals(k, inputs) for k in range(29, 35)}
    with (BASE/"bounds.csv").open(encoding="ascii", newline="") as stream:
        data = list(csv.DictReader(stream))
    check([r["n"] for r in data] == "832 833 891 892 952 953".split(), "rows")
    for row in data:
        audit(row, boards)
    print("PASS reference totals for k=29..34 and six direct budgets")


if __name__ == "__main__":
    main(sys.argv[1])
