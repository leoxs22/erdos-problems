# Rainbow seven-cycles and a triangle meeting a square

Leandro Narosky · Partial result on [Erdős problem 811](https://erdosproblemaday.com/problem/811)

Let $m\ge 7$ be fixed and let each vertex of $K_n$ see each of $m$ edge
colours exactly $(n-1)/m$ times. For each graph $H$ below, we obtain at
least $c_m n^{|V(H)|}$ labelled rainbow copies once $n$ is sufficiently
large, where $c_m>0$ depends only on $m$.

* $C_7$
* A triangle and a square sharing one vertex
* The disjoint union $C_3 \sqcup C_4$ of a triangle and a square

The phrase “their disjoint union” in the [submission summary](https://erdosproblemaday.com/submission/vxnnz3)
refers to this last seven-edge graph. The seven-cycle is a separate case.

The same positive-density conclusion holds with constants depending on
the graph for any fixed graph with one of these 2-cores and at most $m$
edges. Taking $m$ equal to the number of edges gives the rainbow property
asked for in the problem. A classification of all graphs remains open.
The argument does not give explicit values for the constants.

[Proof for seven colours](PROOF.md) · [Further cores and extra colours](EXTENSION.md)

## Earlier work

The [6l5uar project](https://github.com/6l5uar/erdos-811) and its
[research supplement](https://github.com/6l5uar/erdos-811/blob/main/research/v1_5/README.md)
report seven-cycles for $m\ge 8$, the disjoint triangle and square for
$m=7$, and greedy extension through leaves. Their seven-edge census
lists the seven-cycle and the triangle and square meeting in one vertex
(`Core6_222224`) among the remaining open cases. These two cases at
$m=7$ are the focus here.

There is a close methodological precedent in their
[disjoint triangle and square verifier](https://github.com/6l5uar/erdos-811/blob/main/research/v1_5/verifiers/verify_k3c4_m7_exact.py),
including permutations, complementary colour triples, branching with
linear certificates and a parity argument. Here the triangle and square
must coexist **at a common root**. The argument uses row proximity in a
limiting colouring, identifies an exceptional colour at each root and
compares the two roots of an edge to force exact permutation matrices.
The finite certificates here were generated separately.
For the limit theorem see [Lovász and Szegedy](https://arxiv.org/abs/1010.5155).

## Reproduction

Run from this directory with Python 3.9 or later. No external packages
are needed for either check.

~~~sh
python3 verify.py
python3 independent.py
~~~

The first check builds the 24,255 admissible columns in [model.py](model.py)
and verifies all three trees by integer arithmetic. The second rebuilds
the columns, symmetries and certificate tests independently. The numbers
of leaves are 429, 1 and 2,410 in order. Each JSON file is a nested tree,
whose format and soundness are explained in Section 3 of the proof.

To regenerate the JSON files, run `python3 generate.py` in a separate
copy with Python 3.11, NumPy 2.4.6 and SciPy 1.17.1. This step overwrites
the certificates in the working directory. The search uses floating-point
linear programs to choose branches and propose integer combinations.
Different solvers may choose different trees. Always rerun the two
integer checks on any newly generated files.

OpenAI Codex (GPT-6) developed the argument, code and certificates.
A separate AI agent reviewed the proof and wrote the independent audit.
No formal proof or human peer review is claimed.
