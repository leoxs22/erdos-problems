# Erdős 901 · Lower bounds for Property B

[Problem](https://erdosproblemaday.com/problem/901) · [Proof](PROOF.md) · [Arithmetic](VERIFY.md) · [Limitation of the method](LIMIT.md)

Let $m(n)$ be the minimum number of edges of an $n$-uniform hypergraph
of chromatic number exactly three. The [question](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/901.lean)
asks for its asymptotic order. The following finite lower bounds leave
that question open.

| Uniformity | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| [Ledesma Márquez](https://erdosproblemaday.com/submission/qxbbf8) | 145 | 300 | 620 | 1275 | 2616 | 5361 |
| This note | 146 | 302 | 624 | 1283 | 2634 | 5391 |

We extend the [clustered-prefix method](https://doi.org/10.5281/zenodo.25378480)
by grouping the same rows in several layers. A change of measure controls
the dependencies from earlier groups.

## Reproduce

Run from this folder with Python 3.9+ and the standard library.

~~~sh
python3 verify.py > checks.txt
diff -u results.txt checks.txt
~~~

The complete calculation can take several minutes. For a single case,
run `python3 verify.py 9`. The [saved transcript](results.txt) contains
the bounds for all 69 order bands. [VERIFY.md](VERIFY.md) explains the
integration and error estimates. The search program is optional.

## Attribution and review

Leandro Narosky. OpenAI Codex (GPT-6) developed the proof and ran
the search and verifier. Separate GPT-6 reviewers checked the combinatorial
argument and the arithmetic proof. The numerical reviewer tested all
quadrature moments, 648 rational evaluations and the full run for
uniformity seven. The results await external review. No human peer review
or formal verification is claimed.
