# Distinct consecutive sums

Leandro Narosky · Partial result on [Erdős problem 357](https://erdosproblemaday.com/problem/357)

## New bound

The [addendum](followup/README.md) gives $f(n)\le (149/312)n+\lceil\sqrt n\rceil+6$
using comparisons across multiple windows of [Sonny's automaton](https://doi.org/10.5281/zenodo.25252984).
The coefficient improves $139/288$ by $19/3744$. Both
[the proof](followup/PROOF.md) and [reproduction instructions](followup/README.md#reproduction)
are available. The site review below concerns the original submission only.

## Original submission

For strictly increasing integer sequences in $[1,n]$ with all nonempty
consecutive sums distinct, the maximum length satisfies

$$f(n)\le \frac{163}{336}n+\lceil\sqrt{2n}\rceil+6.$$

**Earlier stronger bounds.** [Sonny's deposit of 15 December 2026](https://doi.org/10.5281/zenodo.25252984)
predates this note. Its Theorem A gives $16/33$, smaller than our
$163/336$ by $1/3696$. The [Erdős Problem a Day reviewers](https://erdosproblemaday.com/submission/guez22)
compiled the Lean proof of Theorem A. The same deposit states $139/288$
in Theorem B, using an integer potential and a hand proof. The reviewers
did not check Theorem B. Both bounds have an $O(\sqrt n)$ remainder.
We missed this reference in the original submission and make no claim
of a new best leading coefficient.

Our coefficient improves [grigiq's 35/72](https://github.com/grigiq/erdos-357-upper-bound)
by $1/1008$. That project gives a Lean proof of its own bound.
We use its two counting statistics with new weights and a different
finite comparison rule. Earlier bounds include [Snively's 44273/90000](https://github.com/dreadpiratechan/erdos-357)
and the [half-interval argument](https://erdosproblemaday.com/day/357-half-the-runs).

[Proof](PROOF.md) · [Integer verifier](verify.cpp) · [Transcript](results.txt) · [Independent check](independent.py)

## Reproduction

From this directory, run the following with a C++17 compiler.

~~~sh
c++ -O3 -std=c++17 verify.cpp -o verify
./verify
~~~

The program generates the whole graph and verifies an integer potential.
It requires no solver or input files. Compare its output with results.txt.
For an independent implementation run `python3 independent.py` with NumPy
(tested with Python 3.12 and NumPy 2.6.0). It reverses the bit convention
and enumerates blocks as pairs of normalized length and sum. It also
checks the rounding inequalities in all 24 residue classes.

## Scope

The question whether $f(n)=o(n)$ remains open. For any fixed $K$, take
all integers in $(Kn/(K+1),n]$. For lengths $j\le K$ the minimum possible
sum of $j+1$ terms exceeds $jn$. Sums of the same length strictly increase.
Thus even forbidding all collisions involving a block of at most $K$ terms
still allows a positive proportion. An argument using only those
collisions cannot establish vanishing density. The proof here also uses
unrestricted lengths in the two initial counts.

OpenAI Codex (GPT-6) developed the argument and program. A separate
AI agent examined the proof and wrote the independent check.
No formalization or human peer review is claimed.
