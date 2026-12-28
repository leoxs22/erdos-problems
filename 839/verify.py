"""Verify a fixed weighted inequality. Uses only the Python standard library."""
from itertools import product
from pathlib import Path
import json
import sys

def freeze(t):
    return tuple(map(freeze, t)) if type(t) is list else t

def verify(path):
    w, m, scale, data = json.loads(Path(path).read_text())
    if not all(type(z) is int for z in (w,m,scale)) or (w,m,scale)!=(10,6,10**10):
        raise ValueError("Wrong word, phase or scale parameters")
    weights = {freeze(s):v for s,v in data}
    if len(weights)!=len(data):
        raise ValueError("Duplicate coefficient")
    for s,v in weights.items():
        if type(v) is not int:
            raise ValueError("Coefficient must be integer")
        if s[0] in ('class','extra','h'):
            if v>0:
                raise ValueError("Inequality has the wrong sign")
    def weight(*s):
        return weights.get(s,0)
    result=0
    for k in (2,3):
        best=None
        cases=0
        for x in product(range(3),repeat=w):
            P=[j for j,z in enumerate(x) if z==2]
            if any(j-i<k for i,j in zip(P,P[1:])):
                continue
            A=tuple(j for j,z in enumerate(x) if z==1)
            S=[sum(A[i:i+k]) for i in range(len(A)-k+1)]
            Q=[P[i]+P[i+2] for i in range(len(P)-2)] if k==2 else []
            for r in range(m):
                cases+=1
                c=scale*int(k==2 and x[0]==1)
                c+=weight('shift',k,x[:-1],r)-weight('shift',k,x[1:],(r+1)%m)
                c+=weight('count',k)*(k*(x[0]==2)-(x[0]==1))
                c+=(1 if k==2 else -1)*weight('a',3,A,r)
                if x[0]==2:
                    c-=k*weight('class',k,r)
                    for e in range(1,len(P)):
                        v=tuple(P[1:e+1])
                        c+=k*weight('p',k,v,r)
                        if k==2:
                            for j in range(P[e]):
                                if x[j]==0:
                                    c-=2*weight('h',v,r,j)
                    if Q and any(i<Q[0] for i in A) and Q[0] not in S:
                        c+=weight('extra',(2*r+Q[0])%m)
                if k==2 and x[0]==0:
                    c-=2*weight('extra',r)
                for b,y in enumerate(S):
                    s=(k*r+y)%m
                    if A[b]==0:
                        c+=weight('class',k,s)
                    for e in range(b+1,len(S)):
                        if S[e]-y>=w:
                            break
                        v=tuple(t-y for t in S[b+1:e+1])
                        if A[b]==0:
                            c-=weight('p',k,v,s)
                        for i,q in enumerate(Q):
                            if (A[b]==0 or P[i]==0) and y<q<S[e] and q not in S:
                                c+=weight('h',v,s,q-y)
                best=c if best is None else max(best,c)
        print(k,cases,best)
        result+=best
    print(result,'/',scale)
    return result

if __name__=='__main__':
    result=verify(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('certificate.json'))
    if result>6165015635:
        raise SystemExit("Not sufficient for the claimed bound")
