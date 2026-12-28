# Why the prefix test alone does not close the asymptotic gap

The scalar relaxation in this note loses important information about
which link statistics can occur together. To see the obstruction,
extend the displayed layer formulas to large $n$, still taking five
layers. Even if all integrals were available exactly, the plane test
with these formulas could not exclude the following edge budgets.

Let $k=n-1$, $d=\lceil K2^n/\sqrt{n\log n}\rceil$, $M=nd$ and
$v=n^2$, for a sufficiently large fixed constant $K$. Give every
vertex the formal statistics $d$ and $t=2d\lfloor d/4\rfloor$.
No existence of a hypergraph is asserted. These values satisfy the
degree sum and pair coverage inequalities for large $n$. The
codegree deduction from $d(d-1)$ in $T$ is at most
$k^2d^2/((v-1)(k-1))+1=O(d^2/n)$, by completing the square,
also for any band endpoint $V\ge v$. The global pair budget holds
since the ratio of the proposed cost to $kM(M-1)$ tends to $1/2$.

For $|x-1/2|\le(\log n)/(8n)$ both $x^k$ and $(1-x)^k$ are at most
$2^{-k}n^{1/4}$. Uniformly for $j\le d/2$ we have $jp=o(1)$,
$\delta_j\le5k/2$ and $E/(pc)=O(2^{-k}n^{1/4})$. Hence
$h_j(x)\ge(1-o(1))x^k$ by the increment formula, and similarly for
$1-x$. Also $[x(1-x)]^k=(1-o(1))4^{-k}$ on this interval.
The increments are nonnegative on the whole unit interval for large
$k$. Indeed $pD_j-\delta_j\ge-c\delta_j$, and for
$x\le1-4/k$ we have $pc/E=\sum_{a=0}^{k-1} x^{-a}
\ge k+4(k-1)/2\ge 5k/2$ for $k\ge4$.
Above that threshold the four nonconstant weights are exponentially
small in $k$, since $x^{k-l}$ stays bounded away from zero, and
$\delta_j\le (1+o(1))k/2\le pc/E$.

The slopes needed here stop at $2\lfloor d/4\rfloor\le J$. Thus the sum of the unscaled link bounds, even without rounding up,
is at least

$$
(1-o(1))\, 2n^2d\lfloor d/4\rfloor\,4^{-k}\frac{\log n}{4n}
=(1-o(1))\, K^2/2 .
$$

This exceeds one for $K=2$. No affine majorant of the specified type
can give a contradiction at these budgets, even if the other steps
of the finite argument generalize. The obstruction concerns this
particular relaxation. It is not a limitation on other order arguments
or a construction of a non-two-colourable hypergraph.

A next test is to constrain the number of edge pairs meeting in one
point using triples of edges, especially when two of the three share
almost all their vertices. The present pair budget does not see how
such overlaps cluster.
