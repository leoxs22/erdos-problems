# A bound of 149/312 for distinct consecutive sums

Leandro Narosky · Partial result on [Erdős problem 357](https://erdosproblemaday.com/problem/357)

Let $A$ be a strictly increasing list of positive integers at most $n$,
with all nonempty consecutive blocks having different sums. For $n\ge1$,
$$
 |A|\le \frac{149}{312}n+\lceil\sqrt n\rceil+6.
$$
This leaves the question $f(n)=o(n)$ open, where $f(n)$ is the maximum
possible length. The coefficient is below $0.480$ and improves the
$139/288$ in Theorem B of [Sonny, 15 December 2026](https://doi.org/10.5281/zenodo.25252984)
by $19/3744$. We use Sonny's windows, weights and potential inequality.
The additional step bounds the total slack in thirteen successive windows
by testing blocks that span several windows. Our checker builds a potential
from scratch. No external certificate is needed.

## Two counts

We use the statistics from [grigiq](https://github.com/grigiq/erdos-357-upper-bound)
and the crossing argument of our [earlier note](https://github.com/leoxs22/erdos-problems/blob/24dc3f0dc178f5d7cf59364eecdeba9047166ba2/357/PROOF.md). Let $H$
count missing integers of $(n/2,2n/3]$ and $F$ count missing integers of
$(3n/4,n]$ which are also **not** sums of a consecutive pair in
$(n/3,n/2]$. Put $X=\lceil n/2\rceil+\lceil\sqrt n\rceil+1$. Then
$$ |A|+H\le X-1,\qquad |A|+F\le X. $$

For both counts place the singletons above $n/2$ and all consecutive
pairs within $(n/3,n/2]$ into $(n/2,n]$. This represents every ending
index $i$ with $A_i>n/3$ except possibly the first in the pair interval.
For $H$, at each index $i$ with $A_i\le n/3$ and prefix sum above $2n/3$,
take the longest block ending there of sum at most $n$.
Its sum exceeds $2n/3$, either because it is the full prefix or by maximality. Thus every selected sum avoids
the $H$ holes. For $F$, instead take all pairs within $(n/4,n/3]$
and, for indices $i$ with $A_i\le n/4$ and prefix sum above $n/2$,
the longest block ending there of sum at most $3n/4$. These additional
sums lie in $(n/2,3n/4]$. Every selected sum avoids the $F$ holes.
In either count the selected blocks have distinct endings and hence
distinct sums. There is at most one first-entry omission
for $H$ and at most two for $F$.

In either count the early omissions form a prefix with sum at most
$2n/3$. If it has $j\ge1$ terms, their $j$ singletons and $j-1$
adjacent pairs have $2j-1$ distinct positive sums. Hence
$$
 j(2j-1)\le 3\sum_{i=1}^j A_i-A_1-A_j\le 2n-1-j.
$$
It follows that $j<\sqrt n$, so there are at most $\lceil\sqrt n\rceil-1$
early omissions. This proves both counts.

## The finite lemma

Use the membership bits of $A$, extended by zeros outside $[1,n]$.
At step $q$, track $i$ reads the integer interval
$[D_i q+Y_i,D_i q+Y_i+W_i+D_i)$ as follows.

| Track | $D_i$ | $Y_i$ | Old bits $W_i$ | New bits $D_i$ | Weight |
|---|---:|---:|---:|---:|---:|
| a | 3 | −9 | 9 | 3 | 1 |
| b | 4 | −9 | 6 | 4 | 2 |
| c | 6 | −11 | 6 | 6 | 1 |

A state consists of the old bits. An edge appends the new bits and
discards the first $D_i$ bits on each track to give the next state.
Let $T$ be the weighted count of **present** new bits.

On each track list the positions carrying a one, relative to $D_i q$.
For each nonempty consecutive sublist of length $h$ and sum $s$,
record $(hD_i,s)$. Reject a crossing of tracks if they have a common
record. Such a crossing means equal actual sums $hD_i q+s$ and unequal
lengths, since the speeds are distinct. Each sublist is a consecutive
block of $A$ since the track covers an integer interval. The rejection
therefore never removes actual data, even when intervals overlap.
Apply this rule to states, to full steps, and to the entire interval
read along a path, using the starting $q$ as reference throughout.

**Lemma.** On the graph of permitted individual steps there is an
integer function $0\le P\le17$ on states such that every edge has
nonnegative integer slack
$$
 d(u,v)=51+P(u)-P(v)-4T.
$$
On any thirteen successive steps from actual data, total slack is at
least **19**.

**Finite proof.** The [C++17 checker](verify.cpp) exhausts the following
finite sets. Its [transcript](results.txt) records the counts.

1. Enumerate the $2^{21}$ states and the $2^{13}$ choices of new bits.
   Precompute compatibility for each pair of tracks by intersecting sets
   of sums at corresponding lengths. There are 635,697 valid states
   and 1,050,839,511 allowed edges. Starting from zero, raise $P(u)$ to
   at least $4T-51+P(v)$ on outgoing edges until stable. For constructing
   $P$ we can skip edges with $4T-51<-17$. The final test checks every
   allowed edge independently of this shortcut and checks the range.
2. Suppose a path has thirteen edges and total slack at most 18. Let
   $I(v),O(v)$ be minimum incoming and outgoing slack. Retain edges
   $uv$ with $I(u)+d(u,v)+O(v)\le18$, giving a set $R$. Every edge
   in positions 2 through 12 of the supposed path belongs to $R$.
3. Compute $I_2(v)=\min_{uv\in R}(I(u)+d(u,v))$ and
   $O_2(u)=\min_{uv\in R}(d(u,v)+O(v))$, with empty minima infinite.
   For positions 3 through 11 we can therefore restrict to edges
   of $R$ satisfying $I_2(u)+d(u,v)+O_2(v)\le18$. At each such position
   the immediately preceding and following edges belong to $R$.
4. Enumerate those nine central edges in order. For a prefix starting
   at $u$ and currently ending at $v$, require $I_2(u)$ plus its slack
   plus $O_2(v)$ to be at most 18. Reject any crossing in the combined
   window. There are 54,249 surviving paths of length nine. Append
   position 12 from $R$, replacing the right estimate by $O$ at the
   new endpoint. 11,615 paths survive. Prepend position 2 from $R$,
   replacing the left estimate by $I$. Check the combined window of
   eleven steps. For each of the 965 survivors, append position 13
   from the full graph, keeping $I$ at the left and charging the actual
   slack of the appended edge in place of the right estimate. Check the
   twelve-step window. No path survives. All these tests are necessary for
   the supposed path, proving the lemma.

## Applying the lemma

For $n\ge72$ set $a=\lceil n/8\rceil+1$, $b=\lfloor n/6\rfloor+1$,
$m=b-a\ge n/24-2$. For $a\le q<b$ the new bits cover precisely
$$ [3a,3b),\qquad [4a-3,4b-3),\qquad [6a-5,6b-5). $$
Denote their numbers of ones by $L,M,N$, respectively. The middle
interval is within $(n/2,2n/3]$ on integers and the last within
$(3n/4,n]$. Thus $H\ge4m-M$. Among consecutive pairs with sum in the
last interval at most one straddles the cut at $3a-2$ (first term below
the cut and second at or above it). If both terms are below that cut
their sum is too small. The smaller term is always below $3b$.
Hence at most $L+3$ such pairs occur, giving $F\ge6m-N-L-3$.

Put $Z=L+2M+N$. Partition the $m$ steps into consecutive groups of
thirteen and a remainder. By telescoping the lemma,
$$
 4Z\le 51m+17-19\lfloor m/13\rfloor
 \le (51-19/13)m+36.
$$
It follows that
$$
 2H+F\ge14m-Z-3\ge ((5+19/13)m-48)/4.
$$
Therefore
$$
 |A|\le X-\frac{2H+F+2}{3}
 \le \left(\frac12-\frac{5+19/13}{288}\right)n
     +\lceil\sqrt n\rceil+6,
$$
using $3/2-2/3+48/12+2(5+19/13)/12<6$. The coefficient equals
$149/312$. For $1\le n<72$ the first count alone suffices.
