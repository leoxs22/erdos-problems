# Erdős 838: state of the research (2026-12-27)

All logarithms are to base 2; $c$ denotes the constant in question, if the limit exists.

## Status
- Proved here (superseded): $\limsup\log f(N)/(\log N)^2<0.4886$ ([PROOF.md](PROOF.md)).
- Best bounds we know of, both earlier than this work and by others: $3/8\le c\le 0.45374$ (wispiANt, lean-proofs). The value of $c$ is open.

## Idea
In iterated Erdős–Szekeres blocks every binary step costs its share of $\frac12(\log N)^2$. Replacing, in each step, the points of the left part by tiny steep cups and those of the right part by tiny steep caps
multiplies the size by $n$. The long chains this creates are absorbed by terms that are present anyway, as long as the set is still large compared with $n^{(n-3)\cdot\text{(number of such steps)}}$.

## Attempts that failed or were weaker
Exploratory; scripts and derivations are not included here.
- Chains with slopes *below* the slopes between the two parts: the long caps are not absorbed and the constant gets worse.
- Chains only in the upper half of the levels of a block, constant $n=6$: gives $0.49504$. Using all levels gives $0.4941$, and letting $n$ decrease inwards gives $0.4886$.
- Templates in which each point has its own replacement direction (small cases, SAT search): no gain over the binomial Erdős–Szekeres values in the cases tried. This is numerical evidence only.

## Earlier work missed by our first search (corrected 27 December 2026)
Our first search found no upper bound below $1/2$. That was wrong. Two stronger results were already public: limsup $<0.466$ ([C. Ibáñez Sánchez, 21 December 2026](https://zenodo.org/records/25490913)) and a limit between $3/8$ and $0.45374$ ([wispiANt, lean-proofs, 22 December 2026](https://github.com/wispiANt/lean-proofs/tree/main/erdos-hammer-838)).

## Directions
Written before we knew of the two results above, which already go further.
- Paying for a small overflow of the absorbed chains: a numerical optimisation suggests about $0.4877$ (not proved; script not included).
- Replacement sets other than single cups and caps.
- A better lower bound for general sets.
