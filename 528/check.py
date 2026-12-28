"""Exact postprocessing of memory-14 bounds. Requires Python >= 3.8."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial, prod
from pathlib import Path

# d: (published upper bound for memory 14, proposed upper bound for SAWs)
BOUNDS = {
    6: ("10.883942380", "10.883420"),
    7: ("12.905418117", "12.904562"),
    8: ("14.920468772", "14.919820"),
    9: ("16.931474000", "16.931100"),
    10: ("18.939827220", "18.939610"),
    11: ("20.946368343", "20.946242"),
    12: ("22.951623933", "22.951549"),
}

def endpoint_counts(d, nmax):
    zero = (0,) * d
    N = [{zero: 1}]
    orbit = {zero: 1}
    for n in range(1, nmax + 1):
        total = defaultdict(int)
        for x, v in N[-1].items():
            for i in range(d):
                for e in (-1, 1):
                    y = list(x)
                    y[i] = abs(y[i] + e)
                    y = tuple(sorted(y, reverse=True))
                    total[y] += v * orbit[x]
                    if y not in orbit:
                        orbit[y] = (factorial(d) * 2 ** (d - y.count(0))
                                    // prod(factorial(y.count(a)) for a in set(y)))
        cur = {}
        for y, count in total.items():
            assert count % orbit[y] == 0
            cur[y] = count // orbit[y]
            if n >= 2:
                cur[y] -= (2*d - int(n > 2)) * N[n-2].get(y, 0)
            assert cur[y] >= 0
        N.append(cur)
        assert sum(v * orbit[x] for x, v in cur.items()) == 2*d*(2*d-1)**(n-1)
    return N, orbit

def certify(d, polygons):
    upper, target = map(F, BOUNDS[d])
    H = 22 if d <= 7 else 24
    B = 14 if d == 6 else H
    N, orbit = endpoint_counts(d, H)
    M = [max((v for x, v in row.items() if x[0]), default=0) for row in N]
    b = 1 / target
    c = 1 - 7*b - sum(((15-t)//2)*M[t]*b**t for t in range(3,14))
    assert c > 0 and upper > target > 2
    gain = 0
    overlap = 0
    for L in range(16, H+1, 2):
        X = 2 * L * polygons[L]
        # A_r = sum_{1<=t<L, 1<=j<=r-t} b^j sum_x E_t(x) N_j(x).
        loss = F(0)
        for t in range(1, L):
            for j in range(1, B-t+1):
                if (j+t) % 2:
                    continue
                amount = sum(min(X, orbit[x]*v*N[L-t].get(x, 0))*N[j].get(x, 0)
                             for x, v in N[t].items() if x[0])
                loss += (1 + int(t+j <= 14))*b**j * amount
        assert X > loss
        gain += (X-loss) / upper**(L-1)
        overlap += sum(M[k]*b**k for k in range(1, L))
    cost = 1 + overlap/c if B == 14 else max(1, overlap/c)
    margin = gain/cost - (upper-target)
    # Printing only. All checks use Fraction.
    print(f"d={d:2}  c={float(c):.6f}  cost={float(cost):.6f}  "
          f"margin={float(margin):+.9f}  target={BOUNDS[d][1]}")
    assert margin > 0

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions")
    tested = set()
    for line in Path(__file__).with_name("polygons.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            d, *p = map(int, line.split())
            assert len(p) == 5
            certify(d, dict(zip(range(16, 25, 2), p)))
            tested.add(d)
    assert tested == set(BOUNDS)
