# Reusing incidences in the Property B prefix inequality

## Statement and scope

Write $m(n)$ for the least number of edges in a simple $n$-uniform
hypergraph of chromatic number three. The following finite bounds are
partial results on [Erdős 901](https://erdosproblemaday.com/problem/901).

| $n$ | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Ledesma Márquez | 145 | 300 | 620 | 1275 | 2616 | 5361 |
| Here | 146 | 302 | 624 | 1283 | 2634 | 5391 |

We exclude all non-two-colourable families with at most one fewer edge
than the second row. The minimum for non-two-colourability equals $m(n)$
since an edge-minimal such family can be three-coloured by deleting an
edge, two-colouring, and giving one point of that edge a third colour.
The asymptotic question is left open.

We build on [Grill and Linzmayer](https://arxiv.org/abs/2403.05674) and
especially the disjoint-witness and clustered-prefix method of
[Ledesma Márquez, December 2026, §4](https://doi.org/10.5281/zenodo.25378480)
(LM), [previous bounds](https://erdosproblemaday.com/submission/qxbbf8).
The new step is to group the rows several times, retaining one more
incidence per row each time. A change of measure controls the cost of
the dependencies left by earlier groups. The proof below includes the
reductions used from LM for ease of checking.

## A bound for a union of row events

Fix $6\le k=n-1\le11$, put $p=x^k$, $c=1-p$, $y=1-x$,
$E=x^{2k-1}y$, where $0<x<1$. Colour labels independently red
with probability $x$, blue otherwise. Consider $t$ rows of $k$ distinct
labels each. The rows collectively use at most $r\ge k$ labels. For each layer
$0\le l<\min(k-2,5)$ put $b=k-l$ and define

$$
a_{li}=\min\{k,2^{b-2},\lfloor(bi-1)/r\rfloor\},\quad
f_b(a)=\tfrac a2(1-(a-1)_+2^{1-b}),\quad
W_l=(1-x^b)^{2(k+1)l}.
$$

Set $\delta_i=\sum_l W_l f_{k-l}(a_{li})$ and
$D_t=\sum_{i=1}^t\delta_i$.
We claim that the probability of at least one all-red row is at most
$H_t=1-c^t-D_t E c^{t-1}$ for $t\ge1$, with $H_0=0$.

Start with all occurrences private, retaining their original names in
a separate list. At layer $l$ each row still has $b$ unused occurrences.
Partition the rows into groups. With $i$ ungrouped rows choose a name
appearing at least $\lceil bi/r\rceil$ times among their unused
occurrences. Take $h=1+a_{li}$ such rows, mark one occurrence of this
name in each and remove those rows from the current pool. Repeat until
the pool is empty. Identify the marked occurrences within each group,
giving it a fresh independent bit, even for repeated names in different
groups. Process all rows anew at the next layer using their unused slots.
Completing the identifications to recover the original names can only
increase the probability of avoiding red. Indeed, conditional on bits
outside a name, every copy which can finish a red row must be blue,
and requiring one common bit to be blue costs less than requiring
several independent bits. No row contains a repeated name.

Here is a quantitative comparison between successive layers.
Before layer $l$, condition on the old group bits. A row is live if
all its $l$ old bits are red. Given these bits the probability of
avoiding red is $(1-x^b)^N$ for $N$ live rows, since all remaining
slots are private. Tilt the law of the old bits by this weight,
normalizing to probability. The ratio of the new avoidance probability
to the old one equals the tilted expectation of the product, over new
groups with $s$ live rows, of

$$
R_s=\frac{y+x(1-x^{b-1})^s}{(1-x^b)^s}.
$$

Indeed, the groups use disjoint private bits and independent new bits.
The following moment bound is the star estimate of LM, used here
conditionally, with $s\le h$ and $s\ge2$,

$$
R_s\ge 1+\binom{s}{2}(1-(h-2)2^{1-b})x^{2b-1}y/c.
$$

For a proof let $Z$ equal $1$ with probability $y$ and $1-x^{b-1}$
otherwise. Its mean is $1-x^b$ and variance $x^{2b-1}y$.
If $x\ge1/2$ the centred moments of orders at least two are
nonnegative, so expansion of $\mathbb E Z^s$ about the mean suffices.
If $x\le1/2$ use the minimum second derivative of $z^s$ on the
support interval and $(1-2^{1-b})^{s-2}\ge1-(s-2)2^{1-b}$.
Upon division by the mean to power $s$, the variance contribution
thus retains a factor $(1-x^b)^{-2}$ in the first case and
$(1-x^b)^{-s}$ in the second. Both dominate $1/c$ since $b\le k$.
For $s=0,1$ the ratio is one.

Under the tilted law, fixing every other old bit, the probability of
red for any one old bit is at least $x(1-x^b)^{k+1}$. Its change to
red creates at most $k+1$ additional live rows, so the conditional
probability is $xA/(y+xA)$ with $A=(1-x^b)^j$, $0\le j\le k+1$.
The same lower bound holds with partial conditioning by averaging.
Consequently any two rows are both live with probability at least
$x^{2l}W_l$, by the chain rule on at most $2l$ bits.

Keep only the constant and the single-group terms in the product of
the lower bounds for $R_s$. Each group therefore adds at least
$E W_l h f_b(h-1)/c$ to the lower bound on the ratio, by summing over
its pairs. The function $f_b$ is nondecreasing up to the chosen cap
by taking finite differences. Thus $h f_b(h-1)$ pays for the sum of
$f_b(a_{lj})$ over $i-h+1\le j\le i$. Multiplying the ratios over
layers and again discarding nonnegative products gives an avoidance
probability at least $c^t(1+E D_t/c)$ as claimed.

## Decreasing increments

Write $h_i=H_i-H_{i-1}$. Then $h_1=p$ and for $i\ge2$,

$$h_i=p c^{i-1}+E c^{i-2}(pD_i-\delta_i).$$

The $\delta_i$ are nondecreasing and
$2\delta_i\le k\sum_l W_l\le pc/E=\sum_{a=0}^{k-1}x^{-a}$.
For the second inequality the verifier compares the left sum at the
left endpoint with the right sum at the right endpoint on each interval
of length $1/100$ through $0.99$. For $x\ge0.99$ the nonconstant
weights sum to at most $4(10y)^{14}\le(k-1)y/2$, and
$x^{-a}\ge1+ay$. Thus $h_i\ge0$ since $pD_i-\delta_i\ge-c\delta_i$.
Also $h_2\le h_1$ and for $i\ge2$,

$$h_{i+1}-h_i\le -p^2 c^{i-1}+E c^{i-2}p(1+c)\delta_i\le0.$$

## From prefixes to a numerical test

Assume an obstruction with at most $M$ edges. Merge any two vertices
occurring in no common edge, erasing duplicate edges, until every pair
is covered. A colouring would pull back. The order $v$ satisfies
$2n-1\le v$ by a balanced colouring, and $v(v-1)\le nkM$ by pair
coverage. Pad to $M$ distinct edges, possible since
$M\le\binom{2n-1}{n}$. In a uniformly random order call a vertex
critical when it is first in one edge and last in another. Greedily
use red unless that would complete a red edge. There is a blue edge,
and its first vertex is critical. The expected number of critical
vertices is at least one.

For a vertex of degree $d$ remove it from its incident edges to obtain
the link of $d$ rows. Assign independent uniform ranks, conditioning
on the vertex rank $x$. Preceding points are now called red and
following ones blue, independently. Criticality requires a row of
each colour. We recall LM's argument. Choose one monochromatic row of
each colour uniformly and independently given the colours, if possible.
For disjoint rows $A,C$ let $u_{AC}$ be the probability of choosing
red $A$ conditional on blue $C$, and $w_{AC}$ the probability of
choosing blue $C$ conditional on red $A$. Given both row events, the
reciprocals of the numbers of red and blue rows are oppositely
monotone in the remaining independent bits. Their expected product is
at most the product of their expectations, by conditioning on one bit
at a time. These expectations are $u_{AC}/x^k$ and $w_{AC}/y^k$.
Thus criticality has probability at most $\sum u_{AC}w_{AC}$.

Suppose $L\le v\le V$ and take $r=V-n$. Each column of $u$ for
fixed $C$ has $s_C$ entries, the number of rows disjoint from $C$.
Any $t$ entries sum to at most $H_t(x)$ since the rows avoid $C$
and use at most $r$ points. Likewise use $H_t(y)$ in the rows of
$w$. Sort both arrays in descending order after flattening. This
only increases the scalar product. The sorted list of all the
$h_j(x)$ for $1\le j\le s_C$ over all $C$ dominates every prefix
sum of the sorted $u$, by summing the column bounds. The analogous
statement holds for $w$. By summation by parts we can replace each
list by its dominating list in turn. The two lists have the same
multiplicities by symmetry and both are ordered by increasing $j$.

Consequently, with $S=10^{21}$, let $G(0)=0$ and let the successive
slopes of the piecewise linear function $G$ be nonincreasing upper
bounds on $S\int_0^1 h_j(x)h_j(1-x)\,dx$. We can repeat the last
slope forever after $J=\lfloor3M/(2n)\rfloor$. The integrated
probability of criticality times $S$ is at most
$\sum_C G(s_C)\le dG(t/d)$ where $t=\sum_C s_C$.

For $a=\lfloor kd/(V-1)\rfloor$ the sum of falling squares of label
multiplicities in the link is at least $2akd-(V-1)a(a+1)$, using
$(b-a)(b-a-1)\ge0$ for each integer multiplicity $b$, padding with
zeros. Distinct rows meet in at most $k-1$ points. Hence

$$0\le t\le T=d(d-1)-\left\lceil\frac{2akd-(V-1)a(a+1)}{k-1}\right\rceil.$$

Over all vertices, $\sum d=nM$ and
$\sum(d(d-1)+(k-1)t)\le kM(M-1)$ since each ordered pair of distinct
edges meeting in $j$ points contributes $j+(k-1)[j=1]\le k$.

For each band the verifier checks for all
$\lceil(L-1)/k\rceil\le d\le M$ (the minimum follows from pair coverage)

$$dG(t/d)\le A(d(d-1)+(k-1)t)+Bd+C.$$

It uses the proposed $A\ge0,B,C$ from planes.txt and raises $C$ as
needed. For each $d$ the residual is maximized at the first change
from positive to nonpositive slope, clipped to $[0,T]$, or at $T$
if all slopes are positive. The code then checks the strict inequality

$$AkM(M-1)+BnM+\max(CL,CV)< S.$$

This contradicts the expected critical count. See VERIFY.md for
the integral error proof and reproduction commands.
