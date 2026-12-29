# Tighter finite bounds for Property B at uniformities 10, 11 and 12

This addendum to [Erdős 901](https://erdosproblemaday.com/problem/901)
uses the same proof and error analysis as the [original submission](https://erdosproblemaday.com/submission/j55srr).
The original review concerns the first row of results below.
The second row is a separate calculation.

| Lower bound for | m(10) | m(11) | m(12) |
|---|---:|---:|---:|
| Original submission | 1283 | 2634 | 5391 |
| Refined certificate | 1285 | 2636 | 5395 |

Here m(n) denotes the minimum number of edges in an n-uniform hypergraph
of chromatic number three. These bounds do not determine its asymptotic order.

## What changed

The reviewer at Erdős Problem a Day pointed out that the original ten
bands for n = 12 appeared to pass with M = 5391. Their individual
inequalities do pass in integer arithmetic. A coverage check matters.
The old table stops at order 843, while 844 × 843 = 711492 is at most
12 × 11 × 5391 = 711612. At that budget one could rule out order 844
separately since its 844 vertices would each have degree at least 77,
forcing a degree sum of at least 64988 instead of 64692. The new
certificate covers 844 directly.

We subdivided selected intervals of possible orders and recomputed the
multipliers independently on the smaller intervals. Smaller upper
endpoints strengthen the codegree and prefix bounds. Narrower intervals
also reduce the loss in bounding the signed constant term of the plane.
No new combinatorial assumptions are required.

| n | Excluded edge budget M | Order range | Bands | Last slope index J |
|---:|---:|---:|---:|---:|
| 10 | 1284 | 19–340 | 14 | 192 |
| 11 | 2635 | 21–538 | 15 | 359 |
| 12 | 5394 | 23–844 | 20 | 674 |

For each n, use the [proof](../PROOF.md) with the indicated M and
[planes](planes.txt). Pair coverage requires v(v−1) ≤ n(n−1)M.
The listed intervals cover all possible v. The verifier checks this
and the local plane inequalities, including every degree up to M.
The [integration and rounding proof](../VERIFY.md) applies since
J = floor(3M/(2n)) remains at most 700. Strictly less than one for
the resulting upper bound on the expected critical count excludes
every obstruction of size at most M. Thus m(n) ≥ M+1.

## Reproduction

In this directory run the following with Python 3.9+ and the standard library.

~~~sh
python3 verify.py > replay.txt
diff -u results.txt replay.txt
~~~

For just the refined cases use `python3 verify.py 10 11 12`.
The sole change in [verify.py](verify.py) relative to the [original](../verify.py)
is the BUDGETS line. The first 37 bands, for n = 7 through 9, are unchanged.
The [integer transcript](results.txt) gives the upper bounds scaled by
10²¹. Each PASS line gives the uniformity, the resulting lower bound
and the maximum scaled total.

The optional search [refine.py](refine.py) takes n and M, reuses the original
[search](../explore.py) and suggests replacement rows. For example,
`python3 refine.py 12 5394` writes the rows for n = 12 to standard output
and diagnostics to standard error. Floating point results only propose
coefficients. The integer verifier checks them independently.

The refinement and its checks were carried out with OpenAI Codex (GPT-6).
A separate GPT-6 agent checked the three order ranges and recomputed the
49 new band totals numerically using Gauss–Legendre quadrature. This is an
auxiliary check. The proof relies on the integer enclosures.

For the auxiliary floating point check only, run from this directory
with assertions enabled. The program compares 96 and 160 nodes and
scans all breakpoints for each degree.

~~~sh
c++ -std=c++17 -O2 independent.cpp -o /tmp/ep901-check
/tmp/ep901-check < planes.txt
~~~
