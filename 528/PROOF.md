# Correcting finite-memory upper bounds by long polygons

## Scope

[Erdős problem 528](https://erdosproblemaday.com/problem/528) asks for
the exponential growth rate of nearest-neighbor self-avoiding walks
from the origin in the integer lattice. This note gives **partial upper
bounds**. It does not determine the exact constants.

Write $c_n$ for the number of such walks of length $n$ on $\mathbb Z^d$,
and $\mu=\lim c_n^{1/n}=\inf_{n\ge1} c_n^{1/n}$ by submultiplicativity.
Write $\lambda$ for the analogous growth rate when only repeated visits
separated by at most 14 steps are forbidden. Call these walks legal.
Consider the following upper bounds $U$ on $\lambda$ and new bounds $T$
on $\mu$.

| $d$ | $U$ (input) | $T$ (output) |
|---:|---:|---:|
| 6 | 10.883942380 | 10.883420 |
| 7 | 12.905418117 | 12.904562 |
| 8 | 14.920468772 | 14.919820 |
| 9 | 16.931474000 | 16.931100 |
| 10 | 18.939827220 | 18.939610 |
| 11 | 20.946368343 | 20.946242 |
| 12 | 22.951623933 | 22.951549 |

**Claim.** Given the polygon counts of Clisby, Liang and Slade,
$\mu<T$ in each row. The key step is to count the loss from longer
polygons while controlling the multiplicity with which an earlier
self-intersection can be counted. This avoids building a larger
finite-memory automaton.

## A weight for legal histories

Suppose $\mu\ge T$, so $U\ge\lambda\ge\mu\ge T$. Set $b=1/T$.
For each legal history $h$ let $G_h(u)$ count its legal extensions by
length, including the empty extension. Each continuation is itself legal,
so $G_h(u)\le G_\varnothing(u)$ for $0<u<1/\lambda$. As
$u\uparrow1/\lambda$, $G_\varnothing(u)$ diverges because the legal
counts are submultiplicative. Along a common subsequence the ratios
$G_h/G_\varnothing$ converge to weights $V(h)$ in $[0,1]$. Only the
last 14 steps can matter, so there are finitely many distinct histories
up to truncation and translation. The one-step recursion gives

$$
V(\varnothing)=1,\qquad
\sum_{e:\,he\text{ legal}} V(he)=\lambda V(h).
$$

Let $N_t(x)$ count nonbacktracking $t$-step walks from 0 to $x$ and put
$M_t=\max_{x\ne0}N_t(x)$. Write $q_j$ for the displacement from the tip of
$h$ to its position $j$ steps ago, omitting absent terms. A legal walk
from a fresh start can be rejected upon attachment to $h$ only if at
some time $t\ge1$ it reaches a $q_j$ with $j\ge1$ and $j+t\le14$.
After the first such collision, its remaining suffix is itself legal.
Consequently, bounding the prefix by $N_t(q_j)$ and the suffix series
by $G_\varnothing$, then dividing and passing to the limit, gives

$$
1-V(h)\le \sum_{j,t\ge1,\ j+t\le14} b^t N_t(q_j).
\tag{1}
$$

We also use the uniform bound

$$
V(h)\ge c=1-7b-
\sum_{t=3}^{13}\left\lfloor(15-t)/2\right\rfloor b^t M_t>0.
\tag{2}
$$

Indeed, parity gives the displayed number of possible ages for $t\ge3$.
For $t=1$ let $m$ of the seven odd ages $1,3,\ldots,13$ be present at
unit distance. For $t=2$ a nonzero target of age $2i$, $1\le i\le6$,
has at most two paths. Each adjacent age $2i\pm1$ present at unit distance
excludes a distinct one by a collision at time 1. The points are distinct
by legality. For absent even targets take zero paths. Thus at most
$2(7-m)$ paths survive to a first collision at time 2, as each missing
or nonunit odd age occurs in at most two adjacent pairs.
Now $mb+2(7-m)b^2\le7b$.

## First failures

Use $z$ with $0<z<1/\mu$. Let $C(z)=\sum c_nz^n$ and let $W(z)$
weight each of these walks by $V$ in the same sum. A failure is a legal
walk which repeats a vertex on its last step and whose proper prefix is
self-avoiding. The gap $r$ between the two visits is uniquely defined
and exceeds 14. Let $D(z)$ sum $z^{|h|}V(h)$ over failures. The one-step
identity implies

$$
D(z)=1+(\lambda z-1)W(z).
\tag{3}
$$

All series converge here, since failures extend self-avoiding walks by
one step. As $z\uparrow1/\mu$, $C(z)$ diverges and $W(z)\le C(z)$, so

$$
\limsup_{z\uparrow1/\mu}D(z)/C(z)\le \lambda/\mu-1.
\tag{4}
$$

## Proposals ending in a polygon

Take $H=22$ for $d=6,7$ and $H=24$ otherwise. Take $B=14$ for $d=6$
and $B=H$ otherwise. For each even $16\le L\le H$, append a rooted
oriented simple polygon of length $L$ to any self-avoiding prefix.
Let $X_L=2L p_L$ count such polygons starting at the origin, where
$p_L$ counts polygons up to translation, forgetting the traversal and
initial vertex. A nontrivial translation cannot stabilize a finite set.

For $1\le t<L$ let $E_{L,t}(x)$ bound the number passing through $x$
at time $t$. Set $E_{L,t}(0)=0$ and, writing $w(x)$ for the size of
the signed coordinate permutation orbit of $x$, use

$$
E_{L,t}(x)=\min\{X_L/w(x),N_t(x)N_{L-t}(x)\}\quad (x\ne0).
$$

The two bounds follow by symmetry and by splitting at $x$.
For $s=14,B$ put

$$
A_{L,s}=\sum_{\substack{1\le t<L,\ j\ge1\\t+j\le s}}
 b^j\sum_x E_{L,t}(x)N_j(x).
$$

Discard a proposal if an interior polygon vertex at time $t$ hits the
prefix at age $j\ge1$ from its tip with $t+j\le B$. The total discarded
mass, giving each proposal of total length $n+L$ weight $z^{n+L}$, is
at most $C(z)z^L A_{L,B}$. Indeed, for displacement $x$ of the hit,
the prefix consists of an arbitrary self-avoiding part followed by at
most $N_j(-x)=N_j(x)$ possibilities for its last $j$ steps, and $z\le b$.

All remaining proposals are legal. Weight each additionally by its
terminal $V$. The loss from this weighting is at most
$C(z)z^L A_{L,14}$ by (1), since the last 13 previous sites belong
to the polygon and reversing traversal preserves the polygon family.
Explicitly, the polygon vertex $t$ steps before the end has at most
$E_{L,t}(x)$ choices of polygon for displacement $x$, and a future
collision $j$ steps later costs $b^jN_j(x)$. The total weighted mass $P$
of retained proposals therefore satisfies

$$
P\ge C(z)\sum_L z^L (X_L-A_{L,B}-A_{L,14}).
\tag{5}
$$

## Multiplicity of a first failure

Charge each retained proposal to its prefix ending at its first repeated
vertex. This is a failure. If the repeat is terminal, its gap is $L$,
and the failure determines the proposal uniquely. This part of the
charge is bounded by the terms in $D$ with $r\le H$.

Otherwise the gap satisfies $r>B$. Write $k$ for the remaining number
of steps, $1\le k<L$. Given the failure and $L,k$, the beginning of
the polygon is fixed, $L-k$ steps before the failure ends. It is distinct
from the failure tip by simplicity of the polygon. The remaining portion
has at most $M_k$ choices to reach that prescribed point. Since terminal
weights are at most 1 and the failure has weight at least $c$, this
charge is bounded by the terms in $D$ with $r>B$ multiplied by $O/c$,
where

$$
O=\sum_L\sum_{k=1}^{L-1} b^k M_k.
$$

For $B=H$ the two gap classes are disjoint. Thus $P\le F D(z)$ with
$F=\max(1,O/c)$ if $B=H$ and $F=1+O/c$ if $B=14$.

Combining (4) and (5) and multiplying by $\mu$ yields

$$
U-T \ge \lambda-\mu
\ge \frac{1}{F}\sum_L \frac{X_L-A_{L,B}-A_{L,14}}{U^{L-1}}.
$$

Here each numerator is positive, as checked in the script. In each
row the right side strictly exceeds $U-T$, a contradiction.

## Reproduction and inputs

From the directory containing this note, use GCC or Clang with
128-bit integer support and Python 3.8 or later.

~~~sh
c++ -std=c++17 -O3 memory.cpp -o /tmp/memory528
/tmp/memory528
python3 check.py
~~~

The C++ program checks the input column $U$ independently. To describe
the state, read the history backwards from its tip and retain successive
steps as long as $j+\|q_j\|_1\le14$. This quantity is nondecreasing
as $j$ increases. For a fixed old vertex it also cannot decrease under
a future extension. Hence every discarded vertex is permanently
irrelevant. A zero displacement at positive age at most 14 means a
collision. The procedure stops before reading beyond the stored word,
or after consuming it, with no need to recover older steps.

Rename axes by first appearance, reversing their signs to make each
first occurrence positive. If an axis occurs $a\ge1$ times in the
retained word of length $j$, its contribution to $j+\|q_j\|_1$ is at
least 2. Thus at most seven axes are retained. Each of the two steps on
each of the $u$ represented axes is tried. All $2(d-u)$ steps using a
new axis give the same successor by symmetry. The union graph uses one
fresh-axis transition per row and has 9,209,674 states, including the
empty state, and 75,720,192 stored transitions. In a fixed dimension,
states with $u>d$ can be ignored, since a transition from $u=d$ using
a fresh axis has weight zero.

Let $A$ be the resulting transition matrix on nonempty states for
one dimension. The program starts an integer vector $v$ at $2^{53}$
in each entry and iterates $\lfloor Av/(2d-1)\rfloor$ until it verifies
$Av\le Uv$ with $v>0$. Row sums are at most $2d-1$ because immediate
backtracking is forbidden, so the iterates never grow above $2^{53}$,
row totals fit in 64 bits, and cross products fit in 128 bits.
The verified inequality implies $A^nv\le U^nv$ and bounds the number
of extensions by a constant times $U^n$. After the first step the
empty state cannot recur, proving $\lambda\le U$.

The Python program groups lattice endpoints by sorted absolute coordinates,
using orbit size $2^{\#\{i:x_i\ne0\}}d!/\prod_a m_a!$, where $m_a$ is
the multiplicity of the absolute value $a$, including zero. To count
nonbacktracking walks at step $t$, extend all previous walks by one
edge and subtract immediate reversals. At each endpoint subtract
$2d N_0(x)$ for $t=2$ and $(2d-1)N_{t-2}(x)$ for $t\ge3$, according
to the choices of the penultimate step. The code checks the resulting
total against $2d(2d-1)^{t-1}$. All decisive inequalities use exact
rational arithmetic. The polygon counts themselves are taken from
the published enumeration and are not regenerated.

* [backlands420, memory-14 code and bounds, commit 5499fb4](https://github.com/backlands420/erdos-528-connective-constant-upper-bounds/tree/5499fb4)
  and [the original run log for all seven dimensions](https://github.com/backlands420/erdos-528-connective-constant-upper-bounds/blob/5499fb4/run_log.txt).
  [Erdős Problem a Day](https://erdosproblemaday.com/submission/dctawe)
  reviewed the submission for dimensions 6–8 and discusses 9–12
  under “Controls”. We use the bounds on legal walks, a stronger input
  than bounds on self-avoiding walks alone. The memory method goes back
  to [Pönitz and Tittmann](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r21).
* [Clisby, Liang and Slade, enumeration tables](https://personal.math.ubc.ca/~slade/lacecounts/),
  associated with [J. Phys. A 40 (2007)](https://doi.org/10.1088/1751-8113/40/36/003).
  The file polygons.txt transcribes the five relevant entries per
  dimension in the polygon tables.

For comparison see also [J. Hernandez, December 2026 version](https://doi.org/10.5281/zenodo.24986341).
The exact connective constants remain open in these dimensions.
