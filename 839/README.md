# Erdős 839 — partial density bound

[Proof](proof.md) · [Problem and recent submissions](https://erdosproblemaday.com/problem/839) · [Earlier interval result](https://erdosproblemaday.com/submission/7s27im)

The [two questions](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/839.lean)
concern a strictly increasing sequence of positive integers with no entry
equal to a sum of consecutive earlier entries. Must $\limsup a_n/n$ be
infinite? Must $\sum_{a_n<x}1/a_n=o(\log x)$? We obtain a smaller positive
coefficient, without settling either question.

## Reproduce the proof computation

From this directory run `python3 verify.py`. It uses integer arithmetic
and the standard library. No optimization solver, network or floating
point data is needed. It checks all 245,376 cases and the signs of all
inequality coefficients. It fails if the resulting numerator exceeds the
stated value. This checks local inequalities only. The mathematical
reduction is in the proof.

## Reproduce the search

Optionally, with Python 3.12, NumPy 2.5.5 and highspy 1.16.1 installed,
run `python3 search.py`, then `python3 verify.py candidate.json`.
The discovery program normalizes each layer to unit mass and maximizes
the fraction of positions in $A$ subject to the listed row constraints
with boundary terms dropped. It rounds the dual coefficients to integers
after multiplication by $10^{10}$. The objective near 0.616501562765
is numerical evidence only. Solver versions and platforms can affect
the choice of dual weights. The proof uses the bundled coefficients,
independently of how they were found.

## Research log, December 27, 2026

* Pair sums and isolated triple-gap inequalities were too weak. One
  particularly persistent word pattern repeats two entries of $A$ and
  one pair sum. A period-three set can satisfy the pair constraints
  while triple sums eliminate it.
* We therefore imposed a second layer of triple sums. Width 9 with phase
  modulo 6 gave about 0.62029. Width 10 with phase modulo 2 gave about
  0.62036. Neither improved the published summary. Width 10 with a
  shared phase modulo 6 did. Reproduce smaller relaxations with
  `python3 search.py 9 6` and `python3 search.py 10 2`. The verifier is
  deliberately fixed to the proof parameters.
* A genuine obstruction to a full solution by this route is that any
  finite list of excluded lengths up to $K$ allows the positive-density
  residue class $1\bmod K$. A sum of $j$ entries lies in class $j$ for
  $2\le j\le K$. Thus no fixed finite list suffices.
* A next step is to incorporate simultaneous higher layers $P_{2k}$ and
  $P_{3k}$, using the two decompositions of a $6k$-sum. A useful target
  would be a recurrence forcing the best coefficient to decrease to zero
  as the number of layers grows. No such recurrence is established.

## Attribution and review

Leandro Narosky. OpenAI Codex (GPT-6) developed the proof and code,
searched for the dual weights and checked the integer certificate.
A separate GPT-6 reviewer independently enumerated the 245,376 cases
and checked the weighted transports. The result awaits external review.
No human peer review or formal verification is claimed.
