# A quadratic consequence of the contraction bound

Let `k` be an integer at least 29 and write `n = k² − d`. Every decimal below denotes the exact rational with the indicated digits.

## Input inequality

We use the cost inequality in Section 7 of [de Winter, Eight Deletions](https://github.com/JoostdeWinter/square-packing/blob/f3e1105391d6889626bdf975f6d111bbdcd1a269/eight_deletions_dec20/SquareMath-Eight-Deletions.tex), reviewed for [T-458](https://github.com/jlevy/squares/blob/e640fb85a9a40c2dc4e28666920c95df067760e5/docs/project/reviews/review-2026-12-20-de-winter-1352-k2-minus-8-family.md). This is a written geometric input. We state the algebraic implication used here so that checking the new steps needs only rational arithmetic.

Put `t = k − 31` and set

```text
σ = 2197817169088645079 / 312500000000000000
A = 1819128491899484409 / 6250000000000000 + 34.287901684 t + t²
V = 428685403287138747 / 6250000000000000 + 3.999999948 t
S = k − 13.856049158
G = 1.175961869
J = 31.06575 + (k − 29) G .
```

The sharper intercept in `J` is the lower bound on the integral stated in Section 6 of the same source. The integral enters only as a lower bound on unused mass with a nonnegative multiplier. Section 6 gives the increment `G` per inserted central period. The auxiliary check evaluates the integral directly. For instance at 29 its exact value is `1213506207533991391/39062500000000000`.

Choose positive `w, β, e` satisfying

```text
2w ≤ k − 21.44,  β ≤ 0.014,  e ≤ 0.015,
β > 0.0325/w + e(0.13 + 0.208β).
```

The rows also satisfy `0.72(1 − e(1+β)) > 0.708`, `0.51(1 − e(1+β)) > 0.5` and `W > (1 + 1/w)/2`. Define

```text
W = k − 21.44 − w
M = W + kβ
P = 2(β A + W S) + 2β J + G(W − (1 + 1/w)/2)
    − 0.708β V − 0.2639(W + 1 + 0.51/w)
D = W² + 2β W S + β²(A + 2(0.708)² V).
```

Here `P = 2C` in the source notation, using the stated reserve. A strictly separated packing in side `k − eM` would give

```text
d ≥ σ + eP − e²D .
```

Consequently a strictly positive gap `σ + eP − e²D − d` proves `s(n) > k − eM`. Indeed we can decrease `e` slightly and keep that positive gap by continuity. Any packing at the original side becomes strictly separated in the slightly larger square by dilating its centers about the board center with fixed orientations and tile sizes. The minimum is attained by compactness.

## The six substitutions

In each row of [bounds.csv](bounds.csv) take `e = (k − L)/M`. In table order the lower integer bounds on one billion times the gap are

```text
832     833     891     892     952     953
3069    1708    3233    2171    3749    1670
```

The first checker evaluates the formulas above. The second checker sums the area and rail arrays and uses the uncollected Jacobian, loss and reserve terms of Sections 4–7, including the full reserve.

## A uniform quadratic inequality

For `k ≥ 32`, set `w = 4` and `β = 0.0103`. Then `M = 1.0103k − 25.44`. All the guards hold for every `0 < e ≤ 0.015`, since the tightest checks occur at `k = 32, e = 0.015`. Write `x = eM`.

The expressions

```text
P − 2(k − 13.864)M      and      M² − D
```

are affine in `k`. Indeed the leading quadratic coefficient of `P` is `2(1+β)`, and that of `D` is `(1+β)²`. At 32 the slacks exceed 0.005 and 1.93 respectively. Their increments exceed 0.63 and 0.28. The exact rationals are printed by [check.py](check.py). Both slacks are therefore positive on the entire half-line. Substitution gives the following test, allowing equality on its second line.

```text
0 < x ≤ 0.015(1.0103k − 25.44)
d ≤ σ + 2(k − 13.864)x − x²
                         implies    s(k² − d) > k − x .
```

The retained quadratic term avoids a fixed loss chosen for the largest contraction. Equivalently, for `x` in this range, a packing into side `k − x` leaves more than `σ − 27.728x` units of area empty.

## Two linear corollaries

Use either row below.

| Minimum k | a | r |
|---:|---:|---:|
| 32 | 13.92 | 5 |
| 42 | 13.99 | 2 |

Suppose `8 ≤ d ≤ 7 + floor((k − a)/r)`. Take `x = (d − σ)/(2(k − a))`. Since `7 < σ < 8`, we have `0 < x < 1/(2r)`. In each row this upper bound is less than both `0.015 M` at the minimum k and `2(a − 13.864)`. Thus

```text
σ + 2(k − 13.864)x − x² = d + x(2(a − 13.864) − x) > d .
```

The quadratic test proves the claims for all integers in these ranges. Comparing with Section 7 of T-458, `a < 14` strictly increases the lower endpoint wherever both formulas apply, and `r < 6` increases the asymptotic range of deletions.
