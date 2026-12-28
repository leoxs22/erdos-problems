# Arithmetic for the prefix bounds

Run **python3 verify.py** from this directory (Python 3.9+, standard
library). A single case can be selected with **python3 verify.py 9**.
The integer output for a band is $n,L,V$ and the upper bound for the
expected critical count multiplied by $10^{21}$. The final PASS line
reports $n$, the lower bound on $m(n)$, and the largest such integer.
The file planes.txt supplies proposed multipliers, which the verifier
checks, including order coverage. No floating point computations or
optimizer assumptions enter the certificate.

## Integral enclosure

For each $j\le J\le700$ put $f(x)=h_j(x)h_j(1-x)$. This is a
polynomial. We give details of the conservative error allowance of
$10^{-15}$ added to every numerical integral.

On the complex disk $|z-x|\le1/(4k)$ about any $x\in[0,1]$,
$|z|^a\le e^{1/4}<1.3$ for $0\le a\le k$.
For $x\ge0.35$ and $1\le a\le k$ we have
$|a\arg z|\le k\arcsin(1/(1.4k))<0.73$
(using $\arcsin u\le u/\sqrt{1-u^2}$).
Thus $|1-z^a|\le1$ by expanding the squared modulus and using
$2\cos(0.73)>1.3$. Otherwise $|z|<0.4$. Consequently for any
of our parameters, $|(1-z^k)^q|\le(1+0.4^6)^{700}<18$ for
$0\le q\le700$ and $|W_l(z)|\le(1+0.4^3)^{96}<400$.
Also $|E(z)|<2$, $|\delta_i(z)|\le5\cdot6\cdot400$ and
$|D_j(z)|\le700\cdot5\cdot6\cdot400$. The formula for $h_j$
now gives $|h_j(z)|<10^{12}$. The reflected disk gives the same
estimate at $1-z$. Cauchy's derivative estimate yields

$$\max_{[0,1]}|f^{(40)}|/40!\le10^{24}(4k)^{40}.$$

Use $16k$ equal panels and interpolate at 40 equally spaced nodes
including the endpoints on each. In units of one node spacing, for
$u\in[i,i+1]$ the product of the 40 absolute node distances is
at most $(i+1)!(39-i)!\le39!$. The interpolation remainder is
therefore bounded in absolute value by

$$10^{24}39!/(4\cdot39)^{40}<10^{-16}.$$

The same bound holds for the integral since the total length is one.
The verifier constructs the average weights by exact integration of
the cardinal polynomials over $[0,39]$, checks symmetry and a sum
of absolute weights below $10^{12}$, and evaluates only the first
half of the panels using reflection.

## Rounding at the nodes

Let $F=10^{44}$. All errors in this paragraph are in units of $1/F$.
At a rational node the code floors $Fp,FE,FW_l$ exactly. Each
normalized quantity remains between zero and one with error at most
one. For $\delta_i$ the coefficients have common denominator $2^k$
and sum to at most 30. A single floor of the weighted sum gives error
at most 31. The running $D_j$ has error at most 21700 and value at
most 21000. The power $c^{j-2}$ for $j\ge2$ has error at most 1400
by induction, adding at most two per multiplication. All these
bounds on magnitudes apply also to the approximations.

The floored product $pD_j$ has error at most $21700+21000+1$.
Thus $pc+E(pD_j-\delta_j)$ with its final floor has error below
70000 and magnitude below 22000. Multiplying by the power and
flooring again gives error below $10^8$ for $h_j$ including the
separate case $j=1$. Since $0\le h_j\le1$, each product used for
$f$ has error below $10^9$. Hence the total rounding contribution
is at most $10^{12}10^9/F=10^{-23}$ in absolute value.
The code rounds up the scaled quadrature sum, adds $10^6$ units of
$10^{-21}$ and takes suffix maxima to preserve decreasing slopes.

## Search only

The optional script explore.py suggests planes by floating point
midpoint sums and a convex hull search. For example run
**python3 explore.py 9 623 4**. The three arguments are uniformity,
edge budget and spacing in percentage points near $n(n-1)$.
The searches used spacing 3 for 7, 4 for 8 through 10 and 5 for
11 and 12. The last three columns of the search output are multiplied
by $10^{21}$ and rounded to form the suggested multipliers.
The search and its precision are irrelevant to verification.
