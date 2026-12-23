"""Rational checks for the finite endpoints and the uniform contraction.

The geometric input is Section 7 of de Winter, Eight Deletions (T-458).
Only the Python standard library is needed. Decimal strings are exact.
"""

import csv
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SIGMA = Q(2197817169088645079, 312500000000000000)
G = Q("1.175961869")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def guard(k, w, beta, eps):
    """Hypotheses for the contraction, including slack in the chord guards."""
    require(k >= 29 and w > 0 and 2*w <= k-Q("21.44"), "ramp")
    require(0 < beta <= Q(".014") and 0 < eps <= Q(".015"), "rates")
    rhs = Q(".0325")/w + eps*(Q(".13")+Q(".208")*beta)
    require(beta > rhs, "inscribed tile")
    slope = 1-eps*(1+beta)
    require(Q(".72")*slope > Q(".708"), "extent")
    require(Q(".51")*slope > Q(".5"), "midpoint")
    require(k-Q("21.44")-w > (1+1/w)/2, "shortening")


def coefficients(k, w, beta):
    """Return M, 2C, D. Keep only the documented lower bound on the rails."""
    t = k-31
    area = Q(1819128491899484409, 6250000000000000) + t*(t+Q("34.287901684"))
    jumps = Q(428685403287138747, 6250000000000000) + t*Q("3.999999948")
    column = k-Q("13.856049158")
    rails = Q("31.06575")+(k-29)*G
    W = k-Q("21.44")-w
    m = W+k*beta

    linear = 2*(beta*area + W*column)
    linear += 2*beta*rails + G*(W-(1+1/w)/2)
    linear -= Q(".708")*beta*jumps + Q(".2639")*(W+1+Q(".51")/w)
    cost = W**2 + beta*(2*W*column + beta*(area+2*Q(".708")**2*jumps))
    return m, linear, cost


def rows():
    with (ROOT/"bounds.csv").open(encoding="ascii", newline="") as stream:
        yield from csv.DictReader(stream)


def finite(row):
    k, d, n = (int(row[t]) for t in ("k", "d", "n"))
    w, beta, side, old = (Q(row[t]) for t in ("w", "beta", "L", "previous"))
    require(k*k-d == n and side > old, "claim")
    m, linear, cost = coefficients(k, w, beta)
    eps = (k-side)/m
    guard(k, w, beta, eps)
    gap = SIGMA+eps*(linear-eps*cost)-d
    require(gap > 0, "exclusion")
    return gap


def uniform():
    """The two slacks are affine in k, as shown in the note."""
    w, b = Q(4), Q(".0103")
    guard(32, w, b, Q(".015"))

    def slack(k):
        m, p, q = coefficients(k, w, b)
        require(m == Q("1.0103")*k-Q("25.44"), "width")
        return p-2*(k-Q("13.864"))*m, m*m-q

    s0, s1, s2 = map(slack, (32, 33, 34))
    for a, b, c in zip(s0, s1, s2):
        require(0 < a < b and c-b == b-a, "affine slacks")
        print("positive affine slack at 32", a, "increment", b-a)

    for k, offset, r in ((32, "13.92", 5), (42, "13.99", 2)):
        x = Q(1, 2*r)
        m = Q("1.0103")*k-Q("25.44")
        require(x < Q(".015")*m, "range")
        require(x < 2*(Q(offset)-Q("13.864")), "linearization")
        print("linear corollary from", k, "with offset", offset, "and divisor", r)


def main():
    counts = []
    for row in rows():
        gap = finite(row)
        n = int(row["n"])
        counts.append(n)
        print("s(%d) > %s   margin x 10^9 >= %d" % (n, row["L"], gap*10**9))
    require(counts == [832, 833, 891, 892, 952, 953], "counts")
    uniform()
    print("PASS six endpoints and uniform arithmetic")


if __name__ == "__main__":
    main()
