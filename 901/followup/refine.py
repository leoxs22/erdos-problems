"""Propose narrower bands. Only verify.py certifies the output."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from explore import prices, best
from math import isqrt

def band(n, m, lo, hi):
    score, a, b, c = best(n, m, lo, hi, prices(n, m, hi))
    if score > 0.999999 and lo < hi:
        mid = (lo + hi)//2
        yield from band(n, m, lo, mid)
        yield from band(n, m, mid+1, hi)
    else:
        print(n,m,lo,hi,score,file=sys.stderr,flush=True)
        yield (n, m, lo, hi, *(round(x*10**21) for x in [a,b,c]))

def generate(n,m):
    here=Path(__file__).resolve().parents[1]
    orig=[list(map(int,line.split())) for line in (here/'planes.txt').read_text().splitlines() if line.startswith(str(n)+' ')]
    totals=[int(s.split()[-1]) for s in (here/'results.txt').read_text().splitlines() if s.startswith(str(n)+' ')]
    for (nn,base,lo,hi,a,b,c),total in zip(orig,totals):
        if hi==orig[-1][3]:
            hi=max(hi,(1+isqrt(1+4*n*(n-1)*m))//2)
        estimate=total+(m-base)*((m+base-1)*a*(n-1)+b*n)
        if estimate>10**21-10**15:
            yield from band(n,m,lo,hi)
        else:
            yield (n,m,lo,hi,a,b,c)

if __name__=='__main__':
    for row in generate(*map(int,sys.argv[1:])):
        print(*row,flush=True)
