# Erdős Problem 838: an upper bound for the convex-subset constant (superseded)

Let $f(N)$ be the minimum number of subsets in convex position among $N$ points of the plane, no three collinear.
Erdős and J. Hammer (1978) asked to estimate $f(N)$ and whether $\log f(N)/(\log N)^2$ tends to a constant.

> **Correction (27 December 2026): this bound is not new and not the best known.** After publishing this page we found two earlier results that are stronger:
> [C. Ibáñez Sánchez, 21 December 2026](https://zenodo.org/records/25490913) proves limsup < 0.466, and [wispiANt, lean-proofs, 22 December 2026](https://github.com/wispiANt/lean-proofs/tree/main/erdos-hammer-838) states that the limit exists and lies between 3/8 and 0.45374, with Lean files.
> We read their statements but did not check their proofs. This folder stays only as a record of a different construction with a weaker bound.

**Result (partial, superseded).** With logarithms to base 2,
$$\limsup_{N\to\infty}\frac{\log f(N)}{(\log N)^2}<0.4886 .$$
This is below the $1/2$ of Savova but weaker than the earlier bounds in the correction above. It does **not** determine the constant and does not prove that the limit exists.

- [PROOF.md](PROOF.md): statement, complete proof, relation to earlier work.
- [RESEARCH.md](RESEARCH.md): state of the problem, attempts that failed, open directions.
- [experiments/](experiments): numerical checks. The proof does not depend on them.

## Earlier work

| Result | Source |
| --- | --- |
| the limit exists and lies between $3/8$ and $0.45374$ (Lean) | [wispiANt, lean-proofs, 22 December 2026](https://github.com/wispiANt/lean-proofs/tree/main/erdos-hammer-838) |
| limsup $<0.466$; liminf $\ge 3267/13000$ | [C. Ibáñez Sánchez, 21 December 2026](https://zenodo.org/records/25490913) |
| limsup $\le 1/2$; $1/2$ is optimal for mirror-decomposable sets | N. Savova, [erdos-838-convex-subsets](https://github.com/NikolSavova/erdos-838-convex-subsets) |
| liminf $>0.25054$; $1/2$ is optimal for a class of cluster trees | C. Davis, [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/tree/main/results/erdos-hammer-838) |
| the limit exists (unrefereed manuscript) | W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer, [erdos-838](https://github.com/Ghuffy1/erdos-838) |

## Running the checks

Python 3 with NumPy, from the folder `experiments`:

```
python3 constants.py                 # the constants c_K
python3 check_recursion_points.py    # Lemma 1 against direct counting (under a minute)
python3 evaluate_construction.py     # Lemma 3 and the total bound at large scale (under a minute)
```

`python3 evaluate_construction.py 1000,400000,0` evaluates plain blocks only, for comparison.

## Use of AI

The construction, the proof, the programs and the text were produced by Claude (Anthropic, model Claude Opus 5.6), working on the author's instructions.
Drafts were refereed by separate Claude instances that were not told the expected verdict. No human expert has refereed the proof yet, and there is no formal (Lean) verification.

## Author

Leandro Narosky (services@narosky.com)
