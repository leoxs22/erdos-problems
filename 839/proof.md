# A word-frequency inequality for Erdős problem 839

Let $A$ be a finite or infinite strictly increasing sequence of positive integers,
with no sum of two, three or four consecutive entries in $A$. Write $P_k$
for the strictly increasing sequence of $k$-term consecutive sums. The
hypothesis is $P_k\cap A=\emptyset$ for $k=2,3,4$.

**Theorem.** Uniformly in $A$ and integers $1\le X\le N$,
$$
\sum_{a\in A\cap[X,N]}\frac1a
\le \frac{6165015635}{10^{10}}\log(N/X)+O(1).
$$
This partial result concerns the leading coefficient. In particular, the
upper logarithmic density and the lower natural density are at most
$0.6165015635$. It leaves both vanishing questions in
[Erdős problem 839](https://erdosproblemaday.com/problem/839) open.

For $k=2,3$ and each $n\ge1$, encode the positions $n$ to $n+9$ as a word
$x$ over $0,1,2$ with $1$ marking $A$, $2$ marking $P_k$, and $0$ marking
the remaining positions. Put $r=n\bmod 6$. The $2$'s are at distance at
least $k$ since $s_{i+1}-s_i=a_{i+k}-a_i$ for $s_i\in P_k$.
Offsets and list indices start at zero. For each $(x,r,k)$, form the increasing lists

* $U$ of offsets of $1$, $V$ of offsets of $2$,
* $S$ of sums of $k$ consecutive entries of $U$, and for $k=2$ only,
  $Q_i=V_i+V_{i+2}$ over all available indices $i$.

We call a location before taking consecutive sums a *source* and the
corresponding location after taking them a *target*. In particular, $kn+S$ is a consecutive sublist
of $P_k$. For $k=2$ the list $2n+Q$ consists of members of $P_4$, as
two pair sums two indices apart use four consecutive entries.

## Summation principle

For fixed integers $1\le X\le N$, evaluate each word event at all $n$ in
$[X,N]$ with weight $1/n$. Write $\sim$ for equality of such weighted sums
up to an additive $O(1)$ independent of $A,X,N$, and $\lesssim$ for the
corresponding inequality. Moving a bounded number of positions costs
$O(1)$ by telescoping. A one-to-one transport from $n$ to $kn+O(1)$
preserves these weighted sums if target weights are multiplied by $k$.
Indeed the weight error is $O(n^{-2})$ for large $n$, and the changed
endpoints cost at most a bounded harmonic sum between $X/k$ and $X$
and between $N/k$ and $N$, plus bounded endpoint corrections. This
also applies to boundedly many events per source position.

For the unrestricted transport $a_i\mapsto s_i$, the same conclusion
holds. The weight loss is at most
$1/a_i-1/a_{i+k-1}$ and hence summable with sum at most $k-1$.
Restricting $s_i/k$ and $a_i$ to the same interval changes at most
$2(k-1)$ indices since $a_i\le s_i/k\le a_{i+k-1}$. Replacing the
restriction $s_i/k\in[X,N]$ by $s_i\in[X,N]$ costs $O(1)$ by the same
endpoint comparison. At most $k-1$ final terms lack images.

## Local rows

Each row is evaluated by adding listed increments to an initially zero
entry for its label. Residues in labels are reduced modulo 6. For equality
rows, the total over both $k$ and all weighted positions is $\sim0$.

1. **shift**. Add $+1$ at $(k,(x_0,\ldots,x_8),r)$ and $-1$ at
   $(k,(x_1,\ldots,x_9),r+1)$. Each suffix reappears as the next prefix.
2. **a**. Add $+1$ for $k=2$ and $-1$ for $k=3$ at $(3,U,r)$.
   The same set $A$ is used in both layers.
3. **count**. At label $k$ add $k[0\in V]-[0\in U]$. This is the
   unrestricted transport.
4. **p**. For every prefix $0=V_0<\cdots<V_e$ with $e\ge1$, add $k$
   at $(k,(V_1,\ldots,V_e),r)$. Conversely when $U_0=0$, for each
   $e\ge1$ with $S_e-S_0<10$ subtract $1$ at
   $(k,(S_j-S_0)_{j=1}^e,kr+S_0)$. These are exactly paired events.
   The corresponding consecutive entries $a_i,\ldots,a_{i+k+e-1}$
   have span at most $s_{i+e}-s_i$, since this difference is a sum
   of $e$ overlapping or touching spans $a_{i+j+k}-a_{i+j}$ for
   $0\le j<e$. Thus all required source entries fit in the word.
   Apply the bounded-displacement transport with multiplier $k$.

For inequality rows, the weighted totals are $\lesssim0$.

5. **class**. If $U_0=0$ and $S$ is nonempty, add $1$ at $(k,kr+S_0)$.
   If $V_0=0$, subtract $k$ at $(k,r)$. These encode a subset of the
   possible source blocks, all with distinct images.
6. **extra**, $k=2$ only. If $V_0=0$, $Q$ is nonempty, some member of
   $U$ is less than $Q_0$, and $Q_0\notin S$, add $1$ at $2r+Q_0$.
   If $x_0=0$, subtract $2$ at $r$. Indeed $2n+Q_0\in P_4$ is outside
   $A$. It is also outside $P_2$. A hypothetical pair of consecutive
   entries summing to $2n+Q_0$ either lies entirely in $[n,n+Q_0]$,
   which would put $Q_0$ in $S$, or strictly straddles this interval,
   impossible since the interval contains an entry of $A$.
   The four-sums are distinct.
7. **h**, $k=2$ only. For each prefix as in row **p** on the target side,
   subtract $2$ at $((V_1,\ldots,V_e),r,j)$ for each $0<j<V_e$ with
   $x_j=0$. On the source side use all $b<e$ with $S_e-S_b<10$
   and all $i$ satisfying
   $\min(U_b,V_i)=0$, $S_b<Q_i<S_e$ and $Q_i\notin S$. Add $1$ at
   $((S_j-S_b)_{j=b+1}^e,2r+S_b,Q_i-S_b)$.
   The target starts at $2n+S_b$, where the indicated pair sums are
   consecutive. The intermediate four-sum is therefore outside $P_2$
   and also outside $A$. For a fixed target and label there is at most
   one preimage. The starting pair sum and the intermediate four-sum
   uniquely determine their source blocks by strict monotonicity, and
   the minimum rule recovers the word origin. Thus this too is an
   injection with multiplier two.

Tests involving a list index require the index to exist.

## Combining the rows

Multiply the indicator $[k=2, x_0=1]$ by $D=10^{10}$ and add each local
row times its integer weight in `certificate.json`, taking absent weights
as zero. Weights on the last three row types are nonpositive. Consequently
the weighted total of this score over both layers is at least
$D\sum_{a\in A\cap[X,N]}1/a-O(1)$. For each layer separately the score
is bounded above by its maximum over all words and residues. The sum
of these two maxima divided by $D$ therefore bounds the coefficient of
$\log(N/X)$, with a uniform additive $O(1)$. The coefficient also bounds
upper logarithmic density and, by partial summation, lower natural density.

Only the finite local inequalities use a computer. The JSON file stores
$[10,6,D,\text{data}]$, where each data entry is a label and its integer
coefficient. The first item of a label is the row name, and the remaining
items are the indices listed above. Run `python3 verify.py` in this
directory. Enumerating exactly the words satisfying the spacing restriction,
including ones that may never occur, gives

| Layer | Word and residue pairs | Maximum score |
|---|---:|---:|
| 2 | 149,760 | 3 |
| 3 | 95,616 | 6,165,015,632 |

The two maxima sum to $6{,}165{,}015{,}635$, as claimed. Explicitly, if the
lower natural density were larger than the claimed coefficient, some
$d$ above it would satisfy $|A\cap [1,t]|\ge dt$ for all large $t$.
Integrating this counting function against $dt/t^2$ would give a harmonic
sum at least $d\log N-O(1)$, contradicting the theorem.

## Prior work

The [public review of Jordi Lores's December 22 submission](https://erdosproblemaday.com/submission/7s27im)
reports coefficient $0.6183978119$ under the same hypotheses, with a sharp
additive term for every interval. Our result only improves the leading
coefficient relative to that statement. The public summary describes
consecutive pair-sum labels, position-dependent scores and the observation
that sums of pair sums two places apart are four-sums. We also use these
ideas. The construction here uses two simultaneous ternary word
distributions, linked through the entire underlying pattern of $A$, and
exact transfer of every visible consecutive-sum prefix. Lores's full
proof is private according to the review. No claim of priority is made
for the method. See also [Yi Yu](https://doi.org/10.5281/zenodo.25100983),
[DotCSV](https://erdosproblemaday.com/submission/u73rwx) and
[Iban Ameztoy](https://erdosproblemaday.com/submission/yf4s68).
