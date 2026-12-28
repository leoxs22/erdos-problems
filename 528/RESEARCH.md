# Erdős 528 · research record

27 December 2026. Partial bounds, local draft. For a statement, references, proof and reproduction instructions see [PROOF.md](PROOF.md).

## Choice and scope

I filtered the [community database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) for open geometry entries without Lean solutions and inspected the corresponding [tracker](https://erdosproblemaday.com/board). A reader already claimed a full answer to [653](https://erdosproblemaday.com/problem/653), and the tracker marked it verified. I set that aside. For [959](https://erdosproblemaday.com/problem/959), optimizing disk overlap via a multiplicative divisor function could improve a classical lattice estimate, but would fall well short of a general comparison with the unit-distance extremum. I did not pursue that route.

[528](https://erdosproblemaday.com/problem/528) asks for the exact exponential growth rate. The memory-14 bounds [reviewed on 24 December](https://erdosproblemaday.com/submission/dctawe) allowed for a new correction without increasing the automaton size. I found no tighter upper bounds than our proposed ones in the sources consulted, including searches of arXiv, DataCite and [Hernandez's December preprint](https://doi.org/10.5281/zenodo.24986341). This search cannot establish priority.

## Attempts and tests

* Forbidding only a family of length-16 returns with eight distinct axes in the first half wastes most polygons. Applying this test to disjoint blocks would also lose a factor of 16 in the improvement.
* A uniform union bound on the proportion of blocked polygon starts exceeded one for dimension 6. Aggregating over self-avoiding prefixes and charging the first repeat instead controls the loss. The first-hit bound in (2) is important in dimension 6.
* The split by the first failure gap saves an overlap penalty in dimensions 7–12. Charging all collisions at gaps up to 24 against the prefix was too expensive in dimension 6. We used the simpler overlapping charge there.
* The C++ check rebuilt the 9,209,674 states and 75,720,192 stored transitions. The integer inequalities passed after 27, 26, 24, 22, 21, 20 and 20 iterations in dimensions 6 through 12 respectively. The Python check passed all seven exact rational inequalities. The Clisby–Liang–Slade polygon data were transcribed from their published tables. Their enumeration was not independently repeated.
* An independent AI reviewer examined the argument, the endpoint counts and the additional C++ code. The references now distinguish the original run log and the tracker review. No human or formal verification is claimed.

## Remaining obstacle

An upper bound cannot determine the exact constant without a matching lower bound. Even the full count of simple polygons of each tested length leaves interactions between a polygon and the previous walk. The next concrete step is to replace the product bound on the two polygon arcs by the exact counts of nonbacktracking arc pairs whose first and last directions differ at both joins. The state space for this check only needs signed permutation orbits with two marked directions. This may improve the bounds further. It would still leave the exact-value question open.
