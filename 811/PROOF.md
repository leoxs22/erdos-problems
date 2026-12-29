# A rainbow seven-cycle in every sufficiently large balanced seven-colouring

**Leandro Narosky**

### Claim

There are absolute constants $c>0$ and $N$ such that the following holds.
Suppose $n=7t+1\ge N$ and each vertex of a seven-edge-colouring of $K_n$
has exactly $t$ neighbours in each colour. Then at least $c n^7$ ordered
seven-tuples of distinct vertices trace a rainbow cycle.

This settles the $C_7$ case of [Erdős 811](https://erdosproblemaday.com/problem/811).
The requested classification for arbitrary graphs remains open.
The proof uses a finite lemma with an integer certificate.

### 1. A limiting colouring

If the claim fails we can take a sequence with $n\to\infty$ in which the
proportion of rainbow seven-cycles goes to zero. Pass to a limit in the
sense of [Lovász and Szegedy, Limits of compact decorated graphs](https://arxiv.org/abs/1010.5155)
with the finite palette $V=\{0,\ldots,6\}$ as the decoration space.
One can first take a diagonal subsequence for the densities of all finite
colour patterns. Thus there are symmetric measurable functions
$W_i:[0,1]^2\to[0,1]$, summing to one, giving these densities by
integrating the product of edge weights on independent uniform vertices.
An edge of prescribed colour $i$ contributes $W_i$ and unrestricted edges
contribute one. Sampling with replacement changes each fixed finite
pattern's density by $o(1)$. The edge and two-edge star densities give first
and second moments $1/7$ and $1/49$ for $\int W_i(x,y)\,dy$.
Hence each such integral equals $1/7$ for almost every $x$.
Every ordering of the seven distinct colours around a seven-cycle has
zero density.

Let $\mathcal T_x$ consist of the three-element colour sets of triangles
of positive rooted density at $x$, allowing any order of their colours.
For almost every $x$ no set in $\mathcal T_x$ has its complement on a
four-cycle of positive rooted density at $x$. Indeed if an ordered triangle
and an ordered square of complementary colours both have positive rooted
density on a common set of positive measure, restrict to a positive-measure
subset where both exceed some $\epsilon>0$. Cut each walk open at $x$,
replacing just its final vertex by $y$. Each resulting path density changes
by at most $\sum_i\|W_i(x,\cdot)-W_i(y,\cdot)\|_1$. By separability of
the product of seven $L^1$ spaces, a further positive-measure subset has
all row distances less than $\epsilon/2$. The two paths between $x$ and $y$
then give positive seven-cycle density upon integration over pairs in that
subset, a contradiction.

### 2. The permutation law at a root

For almost every pair $x,y$ put
$$
M_{jk}=7\int W_j(x,z)W_k(y,z)\,dz .
$$
$M=M(x,y)$ is doubly stochastic. Write $M$ as a mixture of permutation
matrices with coefficients $b_p(x,y)$, where a permutation $p$ uses
positions $(j,p(j))$. Choose the mixture so that **every** permutation
with all seven entries positive has positive coefficient. For example
reserve $\min_j M_{j,p(j)}/(2\cdot 7!)$ for each permutation and decompose
the remainder by successively subtracting the minimum entry along the
lexicographically first positive transversal. Such a transversal exists
by Hall's theorem while the common row and column sum is positive, and
each step kills an entry. These finite operations are measurable.

Fix a typical $x$. Use the following masses on pairs of a permutation
and a colour.
$$
w(p,i)=7\int W_i(x,y)b_p(x,y)\,dy .
$$
The total mass for each $i$ is one. Writing
$q(i,j,k)=\sum_{p:p(j)=k}w(p,i)$, we have
$$
q(i,j,k)=49\iint W_i(x,y)W_j(x,z)W_k(y,z)\,dy\,dz=q(j,i,k).
$$
In particular $\sum_i q(i,j,k)=\sum_i q(j,i,k)=1$.
So the mass-weighted sum of fixed point counts is seven.
The identity permutation has positive total mass. Indeed at almost every
$x$ the set of $y$ with arbitrarily small row distance to $x$ has positive
measure for each positive tolerance, by a countable base of the row space.
All diagonal entries of $M(x,x)$ are at least $1/7$ by Cauchy–Schwarz,
so the identity is supported throughout a sufficiently small row ball.
As total mass is seven there must also be positive mass on derangements.

For each pair $(p,i)$ let $E(p)$ be the collection of unordered pairs
$\{j,p(j)\}$ with $j\ne p(j)$. Define
$$
R(p,i)=\{\{i\}\cup e:e\in E(p),\ i\notin e\},\qquad
F(p)=\{V\setminus(e\cup f):e,f\in E(p),\ e\cap f=\varnothing\}.
$$
The union of $R(p,i)$ over positive masses is exactly $\mathcal T_x$,
by the formula for $q$. For each positive mass, $F(p)$ is disjoint
from $\mathcal T_x$. Indeed two disjoint pairs from the same permutation
give two two-step paths between $x$ and $y$, simultaneously of positive
density for a set of $y$ of positive measure. Their product gives a square
rooted at $x$, so Section 1 applies.

### 3. Finite lemma

For any nonnegative masses with equal totals per colour, the exchange
identities for $q$, positive total identity mass, and the disjointness
of the union of all active $R$ from the union of all active $F$, the
following holds. In every positive pair $(p,i)$ with $p$ a derangement,
$p$ is the transposition $(i,e)$ together with a five-cycle on the
other symbols. No triple in the union of active $R$ uses $e$. Those
containing $i$ are exactly $i$ together with two consecutive symbols in
the five-cycle.

Here is the certificate proof. Index all pairs $(p,i)$ with
$R(p,i)\cap F(p)=\varnothing$ in lexicographic order, starting at zero.
There are 24,255. Up to relabelling, the possible derangements are indexed
by the length of the cycle of $i$ and the multiset of remaining lengths.
The following representatives are the last indices of their types.

| Index | Length at $i$ | Other lengths |
|---|---:|---|
| 24210 | 2 | 5 |
| 24214 | 4 | 3 |
| 24218 | 2 | 3, 2 |

For each representative assume positive mass there and eliminate every
pair in conflict with it. Require a positive total in the group of
identities. For 24210 additionally require positive mass in the group
whose $R$ contains a triple violating one of the two asserted restrictions.
The five listed consecutive pairs already occur by positivity of 24210.

The files named by these indices are binary trees of linear certificates.
At a split $[j,L,H]$, the $j$th lexicographic triple is either absent
from the union of active $R$, eliminating all pairs requiring it, or
present, eliminating all pairs forbidding it. Check $L$ and $H$ on those
two smaller sets. An empty leaf means one of the required positive groups
has disappeared. Each other leaf is a sparse integer combination of the
six equal-mass equations (each colour versus 6) and the 147 exchange
equations $q(i,j,k)-q(j,i,k)=0$ for $i<j$. For every remaining column
its coefficient is nonnegative, and all columns in at least one required
positive group have strictly positive coefficient. Summation against
the masses contradicts zero. These checks are implemented by
[model.py](model.py) and [verify.py](verify.py), using only Python integers.
The construction of the certificates is separate from this proof.

### 4. Many exact permutations

Apply the lemma at almost every $x$. There is a unique colour $e=e(x)$
missing from $\mathcal T_x$, since any positive derangement already
produces triples using all six other colours.
At colour $e$, a positive permutation may move only along pairs incident
to $e$. Thus it is the identity or a transposition and fixes at least five
symbols. By the total fixed point count seven, the remaining six units
of mass contain at most two units on permutations having a fixed point.
Consequently derangements have mass at least four.

Consider a typical pair $x,y$ with $W_i(x,y)>0$ supporting a derangement
$p$ in $M(x,y)$. The local lemma applies at $x$ to $(p,i)$ and at $y$
to $(p^{-1},i)$ since $M(y,x)=M(x,y)^\mathsf{T}$.
Indeed for almost every pair positive integrands imply positive integrals
in the corresponding local masses by Fubini, and we chose the
decompositions to give weight to every supported permutation.
Thus $e(x)=p(i)=p^{-1}(i)=e(y)$, denoted by $e$.

For fixed $x,y$, treat a random vertex $z$ as having a label $(a,b)$
chosen with weights $W_a(x,z)W_b(y,z)$. The measure of label $(a,b)$
is $M_{ab}/7$. For almost every pair under consideration, a label
$(e,b)$ has zero measure unless $b\in\{e,i\}$, by the absence of rainbow
triangles through $x$ involving $e$. Likewise $(a,e)$ requires
$a\in\{e,i\}$. These statements use the formula for $q$ and nonnegativity.

Write $t=M_{ee}$. For each of the five directed pairs $(j,k)$ in the
five-cycle of $p$, put $s_j=M_{jk}>0$. A vertex $z$ labelled $(j,k)$
can have neighbours of colour $e$ only among labels in
$\{e,j\}\times\{e,k\}$. Indeed, independently label another vertex
$w$ as above. Any offending label with positive edge weight $W_e(z,w)$
would give a forbidden rainbow triangle rooted at $x$ or $y$ on a set
of positive measure. Throughout, these support statements hold almost
everywhere with respect to the indicated label weights. Only $(e,e)$
and $(j,k)$ remain among the four possibilities. The degree $1/7$ gives
$$
s_j+t\ge 1.
$$
If $t>0$, a vertex labelled $(e,e)$ must join every one of the five
classes $(j,k)$ in colour $e$. The colour of the join must lie in
$\{e,j\}\cap\{e,k\}$, again by the two forbidden triangles.
Hence $\sum_j s_j\le1$ and $t\ge4/5$.
If $t=0$ instead, all five $s_j$ are one, and the support restrictions
on the row and column of $e$ imply that $M$ is exactly the permutation
matrix of $p$.

For $t>0$ the sum of mixture coefficients of all supported derangements
at colour $i$ is at most $M_{ei}=1-t\le t/4$, since all swap $e$ and $i$.
Where none is supported the upper bound $t/4$ is automatic.
Integrating against $7W_i(x,y)$ and summing over $i$, the total mass
of such derangements is at most
$$
\tfrac14\sum_i q(i,e,e)=\tfrac14 .
$$
Thus at least $4-1/4>3$ units of mass come from exact derangement
matrices. At least four distinct colours $i$ therefore have a
positive-measure set of $y$ with $W_i(x,y)>0$ and $M(x,y)$ exactly
a derangement matrix.

### 5. Incompatible orientations

Fix four such colours in a set $S$. For each $i\in S$ fix a derangement
$p_i$ occurring on a positive-measure set $Y_i$ of the preceding kind.
For $y\in Y_i$ almost everywhere, the permutation matrix condition gives
$$
W_j(x,z)>0\quad\Longrightarrow\quad W_{p_i(j)}(y,z)=1
\qquad\text{for almost every }z.
$$
Indeed all positions $(j,b)$ with $b\ne p_i(j)$ vanish.
For distinct $i,j\in S$ apply this on $Y_i\times Y_j$ in both orders.
Symmetry forces $p_i(j)=p_j(i)$.

Fix $i\in S$. The other three symbols of $S$ lie on the five-cycle of
$p_i$. Two of them, say $j,k$, must be consecutive, since a five-cycle
has independence number two. Hence $\{i,j,k\}\in\mathcal T_x$.
By the lemma applied to each of $i,j,k$, the other two are consecutive
on the corresponding directed five-cycle. Exactly one of
$p_i(j)=k$ and $p_i(k)=j$ holds, and similarly at the other two symbols.
This gives three true equalities among the six directed choices.
But $p_a(b)=p_b(a)$ pairs the true equalities, making their number even.
This contradiction proves the claim.
