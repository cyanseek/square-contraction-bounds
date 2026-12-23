# Lower bounds for packing unit squares

For freely rotating unit squares with disjoint interiors, let `s(n)` be the least enclosing square side. This repository gives six strict lower bounds and two uniform corollaries of [Joost de Winter's contraction inequality](https://github.com/jlevy/squares/issues/1352). All decimals below are rational.

| n | Previous reported lower endpoint | New strict lower endpoint | Gain |
|---:|---:|---:|---:|
| 832 | 28.931751402 | 28.9340142 | 0.002262798 |
| 833 | 28.96767 | 28.9676771 | 0.0000071 |
| 891 | 29.93855 | 29.9385699 | 0.0000199 |
| 892 | 29.96988 | 29.9698862 | 0.0000062 |
| 952 | 30.94244 | 30.9424512 | 0.0000112 |
| 953 | 30.97177 | 30.9717737 | 0.0000037 |

For integers `k ≥ 42` and `8 ≤ d ≤ 7 + floor((k − 13.99)/2)` we obtain

```text
s(k² − d) > k − (d − σ) / (2(k − 13.99))
σ = 2197817169088645079 / 312500000000000000 .
```

For `k ≥ 32`, replace both occurrences of 13.99 by 13.92 and the divisor **inside the floor** by 5. Both corollaries improve the endpoint on the common range with the denominator `2(k − 14)` of [T-458](https://github.com/jlevy/squares/issues/1352). The first also triples the asymptotic slope of its allowed deletion count. See [the proof](proof.md) for the stronger quadratic inequality and exact hypotheses.

## Check the arithmetic

Use Python 3.10 or later with the standard library. From this directory run

```sh
python3 -B check.py
```

This offline check reads [six rational witnesses](bounds.csv) and reports exclusion margins. Expect `PASS six endpoints and uniform arithmetic`. For the second check, download [Poojan Vachharajani's board](https://github.com/pj-mathematician/square-packing-proofs/blob/e544dcb0c1961ddb24a6e4e19b081b34cacaec2d/k2minus7-family/board/incumbent.board.json) as raw JSON, then run

```sh
python3 -B board_check.py incumbent.board.json
```

It checks the pinned SHA-256, sums the area and rail data for sides 29 through 34, and evaluates the finite budgets before collecting coefficients. The last line should be `PASS reference totals for k=29..34 and six direct budgets`. The two scripts share the mathematics, the witnesses and the same authorship. They do not rerun the underlying geometric cover or formally verify the contraction argument.

## Sources and credit

The geometric result is Joost de Winter's [Eight Deletions, Sections 2–7](https://github.com/JoostdeWinter/square-packing/blob/f3e1105391d6889626bdf975f6d111bbdcd1a269/eight_deletions_dec20/SquareMath-Eight-Deletions.tex), using [Poojan Vachharajani's periodic cover](https://github.com/pj-mathematician/square-packing-proofs/tree/e544dcb0c1961ddb24a6e4e19b081b34cacaec2d/k2minus7-family). The previous values come from [de Winter's table for #1290](https://github.com/JoostdeWinter/square-packing/blob/c2621e8b51b328610b5322ca800105b0b1b5cdc6/lower_bounds_dec16/best.csv) at 832 and [#1352](https://github.com/jlevy/squares/issues/1352) at the five other counts.

The new contributions are the parameter choices, the wider range obtained by retaining the quadratic term, and the accompanying checks. AI assisted the derivations, implementation, testing and writing.
