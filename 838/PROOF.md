# An upper bound below 1/2 for the Erdős–Hammer convex-subset constant (Erdős Problem 838)

**Author:** Leandro Narosky (services@narosky.com)

**Use of AI.** The construction, the proof, the programs and this text were produced by Claude (Anthropic, model Claude Opus 5.6), working on the author's instructions.
Drafts were refereed by separate Claude instances that were not told the expected verdict. No human expert has refereed the proof yet.

All logarithms are to base 2. For a finite set $S\subset\mathbb R^2$ in general position (no three collinear) let $v(S)$ be the
number of nonempty subsets of $S$ in convex position, and let $f(N)=\min_{|S|=N}v(S)$.
(Counting the empty set, or not counting singletons and pairs, changes nothing below.)

**Theorem.** For every integer $K\ge5$ put $\kappa_n=\log n$, $\omega_{K+1}=0$ and, for $n=K,K-1,\dots,5$, define $\omega_n$ by
$$(n-2)\,\omega_n+\sum_{m=n}^{K}\frac{\omega_m-\omega_{m+1}}{\kappa_m}=1.\tag{0}$$
Then
$$\limsup_{N\to\infty}\frac{\log f(N)}{(\log N)^2}\;\le\;c_K:=\frac12-\sum_{n=5}^{K}(\omega_n^2-\omega_{n+1}^2)\Big(\frac12-\frac1{\kappa_n}\Big).$$
In particular ($K=50$) the limsup is less than $0.4886$.

Already $K=5$, where $\omega_5=1/(3+1/\log5)$, gives $0.49411$; $c_{10}=0.48928\ldots$, $c_{50}=0.48855\ldots$, $c_{5000}=0.48852\ldots$ Subtracting consecutive equations (0) gives
$\omega_n(n-2+1/\kappa_n)=\omega_{n+1}(n-1+1/\kappa_n)$ for $n<K$, so $0<\omega_K<\omega_{K-1}<\dots<\omega_5<1/3$, and every summand in $c_K$ is positive.

**What this does and does not settle.** Problem 838 asks to estimate $f$ and whether $\lim \log f(N)/(\log N)^2$ exists. This is a *partial*
result: it shows that the limsup is strictly below $1/2$, the value proved by Savova. Stronger bounds were already public when this was written (see Prior work). It proves nothing about existence of the limit and does not determine its value.

**Prior work.** *Added 27 December 2026:* two earlier results are stronger than the theorem above: limsup $<0.466$ ([C. Ibáñez Sánchez, 21 December 2026](https://zenodo.org/records/25490913)) and a limit between $3/8$ and $0.45374$ ([wispiANt, lean-proofs, 22 December 2026](https://github.com/wispiANt/lean-proofs/tree/main/erdos-hammer-838)). We found them only after publishing this text.
The bound $\limsup\le 1/2$ is due to N. Savova (September 2026), who also proved that $1/2$ is optimal for mirror-decomposable sets.
C. Davis proved the lower bound $\liminf\ge 1056250/4215849>0.25054$, and that $1/2$ is optimal for a wider class of cluster trees.
W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer (manuscript, December 2026) claim that the limit exists; combined with that claim, the
theorem says that the limit is less than $0.4886$. The proof below uses none of these results. 

*Consistency with the two optimality theorems.* Davis's class consists of sets that can be partitioned recursively down to singletons, with $N^{o(1)}$ parts at each step, so that every point outside a part $Y$
lies above all lines through two points of $Y$ or below all of them (mirror-decomposable sets satisfy this with two parts). In the step of Section 2 with $n\ge2$ the expanded copy of $L$ violates this
condition when $|L|\ge2$ and $R\ne\emptyset$: its internal slopes lie both below and above its slopes to a point of $R$. The partition into single chains does satisfy it, but has $N/n$ parts,
which is not $N^{o(1)}$. By Davis's theorem and (3), once the parameters give a value below $1/2$, the sets constructed for large $N$ admit no recursive partition of that kind.

## 1. Caps and cups

Assume distinct abscissae. A *cap* (*cup*) is a nonempty subset whose consecutive slopes, from left to right, strictly decrease (increase);
singletons and pairs are both. Let $A_S(z)=\sum_{T\text{ cap}}z^{|T|}$, $B_S(z)=\sum_{T\text{ cup}}z^{|T|}$.
A set in convex position is the union of its upper hull (a cap) and its lower hull (a cup), and is determined by them, so
$$v(S)\le A_S(1)B_S(1).\tag{1}$$

## 2. The basic step

Let $L,R$ be finite sets in general position, each with distinct abscissae, not both empty, and $n\ge1$. Put a translate of $R$ to the right of $L$ and so high that every slope between a point of $L$ and
a point of $R$ exceeds every slope inside $L$ and inside $R$; call the union $U$. (High enough, $U$ is in general position; its abscissae are distinct because $R$ lies to the right of $L$.)
Now replace each point of $L$ by a tiny cup of $n$ points and each point of $R$ by a tiny cap of $n$ points, all slopes inside
these *chains* being larger than all slopes of $U$. Such chains exist: apply $(x,y)\mapsto(x,y+Mx)$ with $M$ large to any $n$-point cup or cap. Here "tiny" means: scale a fixed chain by $\varepsilon$ about the point, which keeps its slopes,
and take $\varepsilon$ so small that different chains occupy disjoint $x$-intervals. Call the result $S=L\vee_nR$. For small $\varepsilon$, three points in three different chains are oriented as the corresponding
points of $U$; if exactly two points lie in one chain, the slope between them exceeds the slopes to the third point. So $S$ is in general
position with distinct abscissae, the step can be iterated, and $|S|=n(|L|+|R|)$. For $n=1$, $S=U$.
If $L$ or $R$ is empty, then $U$ is the other set, and we use $A_\emptyset=B_\emptyset=0$.

Put $p(z)=nz+\binom n2z^2$ and $q(z)=(1+z)^n-1$.

**Lemma 1.**
$$A_S(z)=\frac{p(z)}{nz}A_L(nz)+\frac{q(z)}{nz}A_R(nz)+|L|\,p(z)\,A_R(nz),$$
$$B_S(z)=\frac{q(z)}{nz}B_L(nz)+\frac{p(z)}{nz}B_R(nz)+|R|\,p(z)\,B_L(nz).$$

*Proof.* Caps. Slopes inside chains exceed the slopes between chains, and slopes decrease along a cap; hence only the first chain visited can contain
two or more points of a cap $T$. The points of $U$ whose chains are visited form a cap $T'$ of $U$. Conversely, take a cap $T'$ of $U$, a cap of the
chain at its first point, and one point in the chain of every other point of $T'$; the result is a cap. A cup chain contains only caps of size at most 2,
with generating function $p$; every nonempty subset of a cap chain is a cap, with generating function $q$.
Now $T'$ lies in $L$, or in $R$, or meets both. If it meets both, it has exactly one point in $L$ (two points of $L$ followed by a point of $R$ have increasing slopes),
and that point followed by an arbitrary cap of $R$ is a cap. The three cases give the three terms (the absent ones vanish if $L$ or $R$ is empty): in the first two the first point contributes $p$ or $q$
instead of $nz$, and in the third the first point is one of $|L|$ points and contributes $p(z)$.
Cups: slopes increase, so only the *last* chain visited can contain two or more points. A cup of $U$ meeting both parts is a cup of $L$ followed by exactly one point
of $R$, whose chain is a cap chain, containing only cups of size at most 2. $\square$

Write $\alpha_S(w)=\log A_S(2^w)$, $\beta_S(w)=\log B_S(2^w)$, $\kappa=\log n$.

**Lemma 2.** Let $w\ge0$ and let $n=1$ or $n\ge3$. Put $c=0$ if $n=1$ and $c=w+\kappa$ if $n\ge3$.

(i) If $L,R\ne\emptyset$ and, in case $n\ge3$,
$$(n-3)(w+\kappa)\le\min(\log|L|,\log|R|),\tag{H}$$
then
$$\alpha_S(w)\le 2+c+\max\{\alpha_L(w+\kappa),\ \log|L|+w+\kappa+\alpha_R(w+\kappa)\},$$
$$\beta_S(w)\le 2+c+\max\{\beta_R(w+\kappa),\ \log|R|+w+\kappa+\beta_L(w+\kappa)\}.$$
(ii) If $R=\emptyset$ and, in case $n\ge3$, $(n-3)(w+\kappa)\le\log|L|$, then
$$\alpha_S(w)\le c+\alpha_L(w+\kappa),\qquad \beta_S(w)\le c+\log|L|+w+\kappa+\beta_L(w+\kappa).$$
(iii) If $L=\emptyset$ and, in case $n\ge3$, $(n-3)(w+\kappa)\le\log|R|$, then
$$\beta_S(w)\le c+\beta_R(w+\kappa),\qquad \alpha_S(w)\le c+\log|R|+w+\kappa+\alpha_R(w+\kappa).$$

*Proof.* (i) Let $z=2^w\ge1$ and $P=p(z)/(nz)=1+\frac{n-1}2z$. If $n=1$ then $P=1$, $q(z)/z=1\le|L|z$ and Lemma 1 gives $A_S\le A_L+2|L|zA_R$, hence the claim.
Let $n\ge3$. Then $P\le nz$. Also $q(z)\le nz(1+z)^{n-1}$, so $q(z)/(nz)\le(2z)^{n-1}=2^{(n-1)(w+1)}$. Since $\kappa\ge1$,
$$(n-1)(w+1)-2(w+\kappa)=(n-3)w+(n-1)-2\kappa\le(n-3)w+(n-3)\kappa\le\log|L|,$$
so $q(z)/(nz)\le|L|(nz)^2$. The third term of $A_S$ is $|L|\,nz\,P\,A_R(nz)\le|L|(nz)^2A_R(nz)$. Thus
$A_S(z)\le nz\,[A_L(nz)+2|L|\,nz\,A_R(nz)]$. The proof for $\beta$ is the same with $L$ and $R$ exchanged.
(ii) Now $A_S=P\,A_L(nz)$ and $B_S=\frac{q(z)}{nz}B_L(nz)$. For $n=1$ both factors are 1. For $n\ge3$ we have $P\le nz$ and, as before, $q(z)/(nz)\le|L|(nz)^2$. (iii) is symmetric. $\square$

The point of the lemma is that the long cups in the chains of $L$, and the long caps in the chains of $R$, are absorbed by terms that are present anyway.

## 3. Blocks

Fix $s\ge1$ and put $b=\log\binom{2s}{s}$. Let $Q$ be a finite nonempty set in general position with distinct abscissae, and let $n=1$ (*plain block*) or $n\ge3$ (*thick block*).
Put $S_{0,0}=Q$, $S_{i,-1}=S_{-1,j}=\emptyset$, and for $0\le i,j\le s$, $(i,j)\ne(0,0)$,
$$S_{i,j}=S_{i,j-1}\vee_nS_{i-1,j}.$$
The block's output is $S_{s,s}$. So the row $S_{0,j}$ arises by repeatedly replacing points by cup chains, and $S_{i,0}$ by cap chains. By induction $|S_{i,j}|=n^{i+j}\binom{i+j}i|Q|$. With $\kappa=\log n$,
$$\log|S_{s,s}|=\log|Q|+b+2s\kappa .$$

**Lemma 3.** Let $w\ge0$, $V=\log|S_{s,s}|+w$ and $w'=w+2s\kappa$. If $n\ge3$ assume $(n-3)w'\le\log|Q|$. Then
$$\max\{\alpha_{S_{s,s}}(w)-\alpha_Q(w'),\ \beta_{S_{s,s}}(w)-\beta_Q(w')\}\le sV+4s+\begin{cases}2sw'&n\ge3,\\0&n=1.\end{cases}$$

*Proof.* Evaluate cells of level $m=i+j$ at weight $w_m=w+(2s-m)\kappa$; so $w_{2s}=w$, $w_0=w'$ and $w_m+\kappa=w_{m-1}$. Every cell has at least $|Q|$ points and $w_{m-1}\le w'$, so the hypotheses
of Lemma 2 hold at every cell of level $m\ge1$. Unfold Lemma 2 from $(s,s)$, following a term attaining the maximum (at a cell with $i=0$ or $j=0$ there is only one term), until $(0,0)$ is reached. This takes exactly
$2s$ steps, each lowering $i$ or $j$ by one: $s$ steps of each kind. The constants 2 add up to at most $4s$, and the terms $c$ to at most $2sw'$ if $n\ge3$ and to 0 if $n=1$.
For $\alpha$, the remaining summand occurs only in steps that lower $i$: it is $\log|S_{i,j-1}|+w_{m-1}$ if $j\ge1$ and $\log|S_{i-1,0}|+w_{m-1}$ if $j=0$. Hence it occurs at most $s$ times. It is at most $V$, because a cell $(i,j)$ of level $m$ has
$$\log|S_{i,j}|+w_m=\log|Q|+m\kappa+\log\tbinom mi+w+(2s-m)\kappa\le\log|Q|+b+2s\kappa+w=V .$$
For $\beta$ exchange the roles of $i$ and $j$. $\square$

## 4. The construction

Fix $K\ge5$ and $s$. Start with a single point and apply $g$ plain blocks; then $h_5$ thick blocks with $n=5$, then $h_6$ with $n=6$, and so on up to $h_K$ thick blocks with $n=K$. Let $H=\sum h_n$, $G=g+H$, let $S$ be the final set, $N=|S|$, $\Lambda=\log N$.

Number the blocks from the outside by $t=0,1,\dots,G-1$, let $n(t)$ be the value of $n$ in block $t$ (so $n(t)$ is nonincreasing, from $K$ down to 5, then 1) and evaluate $S$ at weight 0. Block $t$ is evaluated at weight $W_t$, where
$W_0=0$, $W_{t+1}=W_t+2s\log n(t)$. Its output has log-size $\Lambda-tb-W_t$, so in Lemma 3 $V=\Lambda-tb$; its input has log-size $\Lambda-(t+1)b-W_{t+1}$. For $t<H$ the hypothesis of Lemma 3 is therefore
$$(n(t)-2)\,W_{t+1}+(t+1)b\le\Lambda .\tag{2}$$
For $5\le n\le K$ put $T_n=\sum_{m\ge n}h_m$ and $y_n=\sum_{m\ge n}2s\kappa_mh_m$, $y_{K+1}=0$; these are the number of blocks and the weight after all blocks with value at least $n$. For fixed $n(t)=n$ the left side of (2) increases with $t$, so (2) for all $t<H$ follows from
$$(n-2)\,y_n+b\,T_n\le\Lambda\qquad(5\le n\le K).\tag{2'}$$
Put $y=y_5=W_H=W_G$. The single point has $\alpha(w)=\beta(w)=w$, and $\Lambda=Gb+y$. Hence, assuming (2'), both $\alpha_S(0)$ and $\beta_S(0)$ are at most
$$s\sum_{t<G}(\Lambda-tb)+2s\sum_{t<H}W_{t+1}+4sG+y .$$
For fixed $s,K$, uniformly in the $h_n$ and $g$, as $\Lambda\to\infty$,
$$\sum_{t<G}(\Lambda-tb)=G\Lambda-\tfrac b2G^2+O(\Lambda)=\frac{\Lambda^2-y^2}{2b}+O(\Lambda),$$
and, since $W$ grows by $2s\kappa_n$ per block while $n(t)=n$, comparison of the sum with an integral gives
$$2s\sum_{t<H}W_{t+1}=\sum_{n=5}^K\frac{y_n^2-y_{n+1}^2}{2\kappa_n}+O(\Lambda).$$
By (1),
$$\log f(N)\le\log v(S)\le\frac sb(\Lambda^2-y_5^2)+\sum_{n=5}^K\frac{y_n^2-y_{n+1}^2}{\kappa_n}+O_{s,K}(\Lambda).\tag{3}$$

**Choice of parameters.** Given a large $M$, put
$$h_n=\Big\lfloor\frac{(\omega_n-\omega_{n+1})\log M}{2s\kappa_n}\Big\rfloor\qquad(5\le n\le K).$$
Then $y_n\le\omega_n\log M$, $y_n=\omega_n\log M+O_{s,K}(1)$, and $b\,T_n\le\frac b{2s}\log M\sum_{m\ge n}(\omega_m-\omega_{m+1})/\kappa_m$. Since $\binom{2s}s<4^s$, $b<2s$, and (0) gives
$$(n-2)y_n+b\,T_n\le\log M .\tag{4}$$
In particular $y_5+bT_5<\log M$, so the least $g\ge0$ with $(g+H)b+y_5\ge\log M$ satisfies $g\ge1$, and by minimality $\log M\le\Lambda<\log M+b$. So (2') follows from (4), and $N\ge M$. A subset of a set has no
more convex subsets, so $f(M)\le f(N)$, and by (3), for every $s$,
$$\limsup_{M\to\infty}\frac{\log f(M)}{(\log M)^2}\le\frac sb(1-\omega_5^2)+\sum_{n=5}^K\frac{\omega_n^2-\omega_{n+1}^2}{\kappa_n}.$$
The left side does not depend on $s$. Since $4^s/(2s+1)\le\binom{2s}s<4^s$, $s/b\to\frac12$ as $s\to\infty$, and $\omega_5^2=\sum_{n=5}^K(\omega_n^2-\omega_{n+1}^2)$, so the right side tends to $c_K$. $\blacksquare$

**Remark.** In this estimate, thickening with $n$-chains saves only if $\kappa_n>2$, i.e. $n\ge5$. No attempt is made to optimise the method, and $0.4886$ is not claimed to be its limit.

## 5. Checks (evidence only; the proof does not use them)

* `experiments/constants.py` evaluates $c_K$ (floating point; the margin in $c_{50}<0.4886$ is about $5\cdot10^{-5}$).
* `experiments/check_recursion_points.py` builds explicit rational point sets with up to 144 points, including complete blocks and nested thick blocks, checks general position, and compares the coefficients of $A_S,B_S$ found by direct counting with Lemma 1.
* `experiments/evaluate_construction.py` evaluates the recursions of Lemma 1 in floating-point logarithms, compares every block with Lemma 3 and the total with the bound assembled from Lemma 3.
  For $s=1000$, $K=10$, 147 blocks (19 of them thick; $\log N\approx401951.4$) the recursion gives $\log(A_S(1)B_S(1))/(\log N)^2\approx0.49286$ and the bound assembled from Lemma 3 gives $0.49553$,
  both below $1/2$. With plain blocks only and about the same size the recursion gives $0.50215$
  (`python3 evaluate_construction.py 1000,400000,0`).
