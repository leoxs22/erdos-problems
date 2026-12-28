# Erdős 528 · Upper bounds for lattice connective constants

[Problem](https://erdosproblemaday.com/problem/528) · [Proof](PROOF.md) · [Research notes](RESEARCH.md)

For nearest-neighbour self-avoiding walks from the origin in $\mathbb Z^d$,
write $c_n$ for the number of walks of length $n$. The question asks
for the exact value of $\mu=\lim_{n\to\infty}c_n^{1/n}$.
Here we give strict upper bounds by counting long polygons that lead
to a repeated vertex and controlling how many times each failure is charged.

| Dimension | Upper bound |
|---:|---:|
| 6 | 10.883420 |
| 7 | 12.904562 |
| 8 | 14.919820 |
| 9 | 16.931100 |
| 10 | 18.939610 |
| 11 | 20.946242 |
| 12 | 22.951549 |

These are partial results pending external review. See the proof for
the memory-14 computation of [backlands420](https://erdosproblemaday.com/submission/dctawe)
and the comparison with [Hernandez](https://doi.org/10.5281/zenodo.24986341).

## Reproduce

Run from this folder with Python 3.8+ and a C++17 compiler with
unsigned 128-bit integers. The memory-14 computation needs about 1 GB.

~~~sh
c++ -std=c++17 -O3 memory.cpp -o /tmp/memory528
/tmp/memory528
python3 check.py
~~~

The C++ program regenerates the finite-memory bounds. The Python
program uses exact rational arithmetic and the [polygon data](polygons.txt)
from the [Clisby, Liang and Slade tables](https://personal.math.ubc.ca/~slade/lacecounts/).
Their enumeration was not repeated.

## Attribution and review

Leandro Narosky. OpenAI Codex (GPT-6) developed the argument and ran
both verifiers. A separate GPT-6 reviewer examined the proof, checked
endpoint counts using a second method and compared the numerical inputs
with published data. No human peer review or formal verification is claimed.
