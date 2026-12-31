# Seven-cycle cores with arbitrary extra colours

For every fixed number of colours $m\ge7$, every sufficiently large
balanced $m$-colouring has positive density, bounded below in terms of
$m$, of rainbow copies of each of the following graphs.

* A seven-cycle.
* A triangle and a four-cycle with one shared vertex.
* The disjoint union $C_3 \sqcup C_4$ of a triangle and a four-cycle.

In particular all graphs whose 2-core is on this list have the rainbow
property in [Erdős 811](https://erdosproblemaday.com/problem/811).
The [6l5uar census](https://github.com/6l5uar/erdos-811/blob/main/README.md)
reports the seven-cycle with at least eight colours and the disjoint
triangle and square with seven colours.
We include the extra-colour argument to give a common density statement.

Use the limit and permutation law of [Sections 1 and 2](PROOF.md),
replacing the seven colours by $m$, their factorial by $m!$, the
normalizing 49 by $m^2$ and each degree by $1/m$. We claim there is a
positive-measure set of roots supporting a triangle and a square with
seven distinct colours between them. This suffices for all three
conclusions. Indeed one can fix the two ordered colour patterns on a
positive-measure subset by finiteness. For a shared root integrate the
product of the two positive rooted densities. For disjoint copies take
the product of the integrals. For the seven-cycle use the row-distance
argument of Section 1. The same compactness contradiction as there
gives the uniform positive lower bounds.

Suppose the claim fails. Work at a typical root $x$. No triple in
$\mathcal T_x$ can be disjoint from two disjoint edges of $E(p)$ for any
active $(p,i)$, since the latter two edges give a rooted rainbow square.
For $m=7$ this is precisely the hypothesis contradicted by Sections 3–5
of the main proof. Here is a direct argument for $m\ge8$.

As before a derangement $p$ occurs with positive mass at some colour
$i$. The graph $E(p)$ after deleting $i$ cannot have three disjoint
edges. Otherwise one of them together with $i$ gives an active triangle
and the other two give a disjoint square in the sense of colour sets.

If the cycle containing $i$ has length $r$, its remaining path has a
matching of size $\lfloor(r-1)/2\rfloor$. Every other cycle of length
$s$ gives $\lfloor s/2\rfloor\ge s/3$ disjoint edges, including for a
transposition. For $r\ge3$ this gives at least $(m-1)/3>2$ in total.
For $r=2$ it gives at least $(m-2)/3$, so the only remaining case has
$m=8$ and two other cycles of length three, since equality requires
$s=3$ on every other cycle.

Write the transposition as $(i,e)$ and the two triples of symbols as
$U,V$. Every allowed triangle of colours must use one of $i,e$ and two
symbols from the same triple. Indeed, if it uses neither, the remaining
symbols contain the transposition and an edge of one triple. If it uses
both, an edge remains in each triple. The latter also holds if it uses
one and meets each triple. All three alternatives are forbidden.

Now for any colour $j\in U$, every permutation active at $j$ must fix
at least two symbols of $V$. Any moved symbol of $V$ can be incident
only to $j$ in its permutation graph, since any other incident edge
would form a prohibited triangle with $j$. Such a symbol must be
transposed with $j$. The symmetric argument applies at colours in $V$.
These six colours, each of unit mass, contribute at least twelve to
the total fixed-point mass, whereas the exchange identity gives eight.
This contradiction proves the claim.

Finally, to add trees to a fixed core, reverse the deletion order of
vertices of degree at most one. Choose a fresh colour for each new edge
and any unused neighbour in that colour. Each such step has at least
$(n-1)/m-O(1)$ choices and each isolated insertion has $n-O(1)$.
This preserves positive density of ordered copies for each fixed graph.
