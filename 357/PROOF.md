# An upper bound for distinct consecutive sums

Let $A$ be a strictly increasing list of integers in $[1,n]$ in which
all nonempty contiguous blocks have different sums. Write $f(n)$ for the
maximum length. We obtain
$$ f(n)\le (163/336)n+\lceil\sqrt{2n}\rceil+6. $$
This is a partial result on [Erdős 357](https://erdosproblemaday.com/problem/357).
[Sonny's earlier paper](https://doi.org/10.5281/zenodo.25252984)
gives the stronger leading coefficient $16/33$ in Theorem A and
reports $139/288$ in Theorem B. The argument below provides a separate
estimate with an explicit remainder.
It leaves open whether $f(n)=o(n)$.

We use the holes and free slots of [grigiq's 35/72 proof](https://github.com/grigiq/erdos-357-upper-bound/blob/main/EXPLANATION.md).
The changes are a different charging ratio, a comparison rule that tests
all proportional block lengths at staggered reading times, and a direct
crossing argument to handle small entries, related to the
[half-interval bound](https://erdosproblemaday.com/day/357-half-the-runs).
The finite calculation here is independent of the earlier Lean certificate.

## Two counts

Write $H$ for the number of integers in $(n/2,2n/3]$ outside $A$.
Let $F$ count integers in $(3n/4,n]$ outside $A$ which are also
not sums of two consecutive entries both in $(n/3,n/2]$.
Set $X=\lceil n/2\rceil+\lceil\sqrt{2n}\rceil+1$. Then
$$ |A|+H\le X,\qquad |A|+F\le X. $$

For either count use each entry above $n/2$ as a singleton, and for
each entry in $(n/3,n/2]$ except the first in this interval use the pair
ending there. For the first count, for each entry at most $n/3$ with prefix
sum above $n$, take the longest block ending there with sum at most $n$.
Its sum exceeds $2n/3$, since extending it by one more term exceeds $n$.
For the second count use pairs ending in $(n/4,n/3]$ except at the first
entry of that interval. For entries at most $n/4$ use the same longest-block
rule with threshold $3n/4$, again requiring prefix sum above the threshold.
The resulting sums exceed $n/2$ and are at most $3n/4$. For either threshold
there are at most $\lceil\sqrt{2n}\rceil$ early omissions by the triangular
number bound. In the second count there are two possible first-entry
omissions, but the number of early omissions is strictly less than
$\lceil\sqrt{2n}\rceil$ for $n>0$, since $j(j+1)/2\le n$ implies
$j<\sqrt{2n}$. This proves both counts since all selected blocks end at
distinct indices and all their sums are distinct.

## Local comparison

Use three tracks $k=2,3,4$ with offsets $d_k$, memory sizes $w_k$ and
costs $c_k$ as follows.

| k | d | w | c |
|---|---|---|---|
| 2 | 0 | 5 | 5 |
| 3 | 5 | 6 | 9 |
| 4 | 9 | 7 | 5 |

For integer times $t$ in increasing order read the membership in $A$ of
$(t+d_k)/k$ when this is integral. Break ties by increasing $k$.
Charge $c_k$ for an absent entry, zero for a present one. Keep the last
$w_k$ bits per track (most recent first). At a new present entry, before
dropping the oldest bit, form the list of present positions on this track
starting with the new one, in descending order. For every prefix of length
$l$ of this list and every other track $j$, compare the sum of the prefix
with all sums of $h$ consecutive present positions in that track's stored
list whenever $l/k=h/j$. Forbid a transition if any comparison gives
equality. These are contiguous blocks of $A$ since the examined positions
are consecutive integers on each track. The lengths differ, so the blocks
are distinct even if track ranges overlap. Thus the actual data always
give allowed transitions. We extend membership by zero outside $[1,n]$.

The rule repeats every twelve times. Shifting by twelve adds $12/k$
to every position on track $k$, so both sides of each comparison change
by the same amount. In any $m$ successive periods starting just after a
multiple of twelve the total cost is at least $20m-17$.

To verify this last assertion, from each of the $2^{18}$ memory states
at time zero (last positions $\lfloor d_k/k\rfloor$), start with value
$p(s)$. Propagate minimum value plus edge cost through the thirteen
events up to and including time twelve to obtain $Tp$. Starting at $p=0$,
replace $p$ pointwise by $\min(p,Tp-20)$ until $Tp\ge p+20$.
The [integer verifier](verify.cpp) finds this after 14 updates, with
$-17\le p\le0$ and minimum slack zero. Hence a period from $s$ to $s'$
costs at least $20+p(s')-p(s)$, proving the assertion by telescoping.
The code uses low bits for recent positions. It tabulates conflicts by
pairs of masks, always allows zero and scans all allowed one transitions.
The sentinel $10^6$ exceeds every finite path value in this calculation
(there are at most 51 rounds of thirteen events with costs at most nine
and a subtraction of twenty per round). For reproduction, run

~~~sh
c++ -std=c++17 -O3 verify.cpp -o verify
./verify
~~~

Compare with [results.txt](results.txt).

## Combining the counts

For $n\ge72$ take $a=\lceil n/8\rceil$, $b=\lfloor(2n-9)/12\rfloor$
and $m=b-a\ge n/24-11/4$. Read times $12a+1$ through $12b$.
The three intervals of positions read are
$$ (6a,6b],\qquad (4a+1,4b+1],\qquad (3a+2,3b+2]. $$
Write $M_k$ for the missing counts on these intervals. Then $H\ge M_3$.
The first interval lies in $(3n/4,n]$. A pair whose sum belongs there
and specifically to $(6a,6b]$ has smaller entry at most $3b$.
At most one such consecutive pair can straddle $3a$ (smaller entry
at most $3a$, larger entry above $3a$). All others start in $(3a,3b]$,
which contains at most $3m-M_4+2$ entries. Hence
$F\ge M_2+M_4-3m-3$. We get
$$9H+5F\ge 9M_3+5M_2+5M_4-15m-15\ge5m-32.$$
Consequently $|A|\le X-(5m-32)/14$. Substituting the lower bound on
$m$ yields the stated estimate, since $1/2-5/336=163/336$.
For $1\le n<72$ the first count alone suffices.

The argument uses only short tests plus counting. In particular it
cannot force vanishing by the displayed local cost inequality alone.
