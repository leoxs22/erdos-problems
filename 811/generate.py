from model import *
from fractions import Fraction
from math import lcm
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix, hstack
import json
import sys

A = csc_matrix(([v for row in EQ for a,v in row],
                ([a for row in EQ for a,v in row],
                 [u for u,row in enumerate(EQ) for _ in row])), shape=(153,len(P)))
def search(X):
    global cnt
    cnt += 1
    if cnt%100 == 0:
        print(cnt, X.bit_count(), flush=True)
    if not all(X & g for g in groups):
        return []
    cols = list(bits(X))
    B = np.array([[-int(g >> u & 1) for u in cols] + [-1] for g in groups])
    M = hstack([A[:,cols],csc_matrix((153,1))],format='csc')
    c = np.zeros(len(cols)+1)
    c[-1] = 1
    r = linprog(c, A_eq=M,b_eq=np.zeros(153),A_ub=B,b_ub=[-1]*3,method='highs')
    assert r.success, r.message
    if r.fun > 0.5:
        for cap in (100,10000,1000000):
            q = [Fraction(float(-v)).limit_denominator(cap) for v in r.eqlin.marginals]
            scale = lcm(*(v.denominator for v in q))
            y = [int(v*scale) for v in q]
            if scale < 10**13:
                scores = M.T @ np.array(y,dtype=np.int64)
                if scores.min() >= 0 and any((scores[:-1][row[:-1] == -1] > 0).all() for row in B):
                    return [[i,v] for i,v in enumerate(y) if v]
        raise ValueError(('dual',seed, cnt,r.fun, scale))
    D = sum(1 << cols[j] for j in np.where(r.x[:-1]>1e-6)[0])
    options = [j for j in range(35) if D & required[j] and D & forbidden[j]]
    if not options:
        for u in bits(D):
            print(P[u],r.x[cols.index(u)])
        raise ValueError('local witness')
    j = max(options,key=lambda a: (X & required[a]).bit_count()*(X & forbidden[a]).bit_count())
    return [j,search(X & ~required[j]),search(X & ~forbidden[j])]

for seed in sorted(seeds.values()):
    if len(sys.argv)>1 and int(sys.argv[1])!=seed: continue
    cnt = 0
    X,groups = task(seed)
    print('root',seed,P[seed],flush=True)
    tree = search(X)
    print('done',seed,cnt,flush=True)
    with open(str(seed)+'.json','w') as out: json.dump(tree,out,separators=(',',':'))
