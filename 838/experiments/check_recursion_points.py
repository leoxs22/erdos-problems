"""Compare Lemma 1 (coefficients of A_S, B_S) with direct counting on explicit rational point sets."""
from fractions import Fraction as F
import itertools
def polys(P):
    P=sorted(P); n=len(P); sl={}
    for i in range(n):
        for j in range(i+1,n): sl[i,j]=(P[j][1]-P[i][1])/(P[j][0]-P[i][0])
    for i in range(n): # general position: slopes at each point are distinct
        assert len({sl[min(i,j),max(i,j)] for j in range(n) if j!=i})==n-1
    def cnt(sg):
        # E[i,j][k] number of chains with k points ending in edge ij
        E={}; tot=[0,n]+[0]*n
        for j in range(n):
            for i in range(j):
                v=[0]*(n+2); v[2]=1
                for h in range(i):
                    if sg*(sl[h,i]-sl[i,j])>0:
                        for k in range(2,n+1): v[k+1]+=E[h,i][k]
                E[i,j]=v
                for k in range(2,n+1): tot[k]+=v[k]
        while tot and tot[-1]==0: tot.pop()
        return tot
    return cnt(1),cnt(-1)
def maxslope(P):
    return max(abs((q[1]-p[1])/(q[0]-p[0])) for p,q in itertools.combinations(P,2)) if len(P)>1 else F(1)
def union(L,R): # R high to the right
    if not L or not R: return L+R
    s=max(maxslope(L),maxslope(R))
    x0=max(p[0] for p in L)-min(p[0] for p in R)+1
    w=x0+max(p[0] for p in R)-min(p[0] for p in L)
    span=max(abs(p[1]) for p in L+R)
    H=4*s*w+4*span+1
    return L+[(p[0]+x0,p[1]+H) for p in R]
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def add(a,b):
    m=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(m)]
def sub(A,n,C):  # A_S(|C|z) A_C(z)/(|C|z)
    q=[A[i]*n**(i-1) if i else 0 for i in range(len(A))]; r=mul(q,C)
    assert r[0]==0; return r[1:]
from math import comb
pair=lambda k:[0,k,comb(k,2)] if k>1 else [0,1]
full=lambda k:[0]+[comb(k,i) for i in range(1,k+1)]
def build(tree):
    """tree is '.' (one point), None (empty set) or (L, R, n); returns the points of L v_n R and the coefficients given by Lemma 1."""
    if tree is None: return [],[0],[0]
    if tree=='.': return [(F(0),F(0))],[0,1],[0,1]
    l,r,n=tree
    PL,AL,BL=build(l); PR,AR,BR=build(r)
    U=union(PL,PR); nl=len(PL)
    dx=min([abs(p[0]-q[0]) for p,q in itertools.combinations(U,2)] or [F(1)]); base=4*maxslope(U)+4; e=dx/10**12
    out=[]
    for t,p in enumerate(U):
        kind=1 if t<nl else -1   # cup chains on L, cap chains on R
        for i in range(n): out.append((p[0]+e*i,p[1]+e*(base*i+kind*F(i*i,n*n))))
    sc=lambda A:[A[i]*n**i for i in range(len(A))]
    A=add(add(sub(AL,n,pair(n)),sub(AR,n,full(n))),mul([nl*x for x in pair(n)],sc(AR)))
    B=add(add(sub(BL,n,full(n)),sub(BR,n,pair(n))),mul(sc(BL),[len(PR)*x for x in pair(n)]))
    return out,A,B
def block(Q,s,n):
    """the block of Section 3 with input tree Q"""
    S={(0,0):Q}
    for m in range(1,2*s+1):
        for i in range(max(0,m-s),min(s,m)+1):
            j=m-i; S[i,j]=(S.get((i,j-1)),S.get((i-1,j)),n)
    return S[s,s]
if __name__=="__main__":
    t1=('.','.',1); t2=('.','.',3); t3=(t1,'.',6); t4=('.',t1,6); t5=(t1,t1,3); t6=(t1,(t1,'.',2),2); t7=((t1,'.',1),('.',t1,1),6); t8=((t1,'.',3),t2,2)
    blocks=[block('.',1,3),block('.',1,4),block('.',1,5),block('.',2,1),block(block('.',1,1),1,3),block(('.',None,4),1,3),block('.',2,2),block(block('.',1,3),1,2)]
    for t in [t1,t2,t3,t4,t5,t6,t7,t8]+blocks:
        P,A,B=build(t); a,b=polys(P)
        while A[-1]==0: A.pop()
        while B[-1]==0: B.pop()
        assert A==a and B==b, t
        print(f"|S|={len(P)} n={t[2]}: all coefficients agree; caps={sum(a)} cups={sum(b)}")
