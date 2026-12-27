"""Evaluate log2 A_S(1), log2 B_S(1), log2|S| for the construction of Section 4 with the exact recursions of Lemma 1
(floating-point logs), and compare every block with Lemma 3 and the total with the bound assembled from it."""
import math, sys
import numpy as np
from constants import omegas
lae=np.logaddexp2
def lg_P(n,w): return 0.0 if n==1 else float(lae(0,math.log2((n-1)/2)+w))      # log2 p(z)/(nz)
def lg_q(n,w):                                                                   # log2 q(z)/(nz)
    if n==1: return 0.0
    t=n*float(lae(0,w)); v=t if t>60 else math.log2(math.expm1(t*math.log(2)))
    return v-math.log2(n)-w
def block(al,be,l,s,n,w):
    """al, be: log A_Q, log B_Q at weight w+2s log n; l = log|Q|. Returns the values of the output at weight w."""
    k=math.log2(n); no=-np.inf
    A=np.full(s+3,no); B=A.copy(); N=A.copy()      # index i+1; entries outside the table are the empty set
    A[1],B[1],N[1]=al,be,l
    for m in range(1,2*s+1):
        wm=w+k*(2*s-m); P,q=lg_P(n,wm),lg_q(n,wm)
        i=np.arange(max(0,m-s),min(s,m)+1)+1
        AL,BL,NL=A[i].copy(),B[i].copy(),N[i].copy(); AR,BR,NR=A[i-1].copy(),B[i-1].copy(),N[i-1].copy()
        lo,hi=max(0,m-1-s)+1,min(s,m-1)+1          # valid cells of the previous level
        bad=(i<lo)|(i>hi); AL[bad]=BL[bad]=NL[bad]=no
        bad=(i-1<lo)|(i-1>hi); AR[bad]=BR[bad]=NR[bad]=no
        nA=lae(lae(AL+P,AR+q),NL+wm+k+P+AR); nB=lae(lae(BR+P,BL+q),NR+wm+k+P+BL); nN=lae(NL,NR)+k
        A[i],B[i],N[i]=nA,nB,nN
    return float(A[s+1]),float(B[s+1]),float(N[s+1])
def run(s,lam,K):
    """The choice of parameters of Section 4 for log2 M = lam (K=0: plain blocks only)."""
    b=math.log2(math.comb(2*s,s)); outer=[]
    if K:
        om=omegas(K)
        for n in range(K,4,-1): outer+=[n]*int((om[n]-om[n+1])*lam/(2*s*math.log2(n)))
    y=sum(2*s*math.log2(n) for n in outer); G=math.ceil((lam-y)/b)     # least G with G b + y >= lam
    ns=outer+[1]*(G-len(outer)); W=[0.0]
    for n in ns: W.append(W[-1]+2*s*math.log2(n))
    L=G*b+W[-1]; al=be=W[-1]; l=0.0; bnd=W[-1]
    for t in range(G-1,-1,-1):
        n=ns[t]; a0,b0,l0=al,be,l; al,be,l=block(al,be,l,s,n,W[t])
        assert abs(l-(L-t*b-W[t]))<1e-6*L
        if n>1: assert (n-3)*W[t+1]<=l0*(1+1e-9), "hypothesis of Lemma 3"
        inc=s*(L-t*b)+4*s+(2*s*W[t+1] if n>1 else 0); bnd+=inc
        assert max(al-a0,be-b0)<=inc*(1+1e-9), "Lemma 3"
    print(f"s={s} K={K} blocks={G} thick={len(outer)} log2N={L:.1f}: log2(A(1)B(1))/log2(N)^2={(al+be)/L**2:.5f}, bound from Lemma 3: {2*bnd/L**2:.5f}",flush=True)
if __name__=="__main__":
    cases=[(20,2000,0),(20,2000,8),(100,15000,0),(100,15000,8),(300,100000,0),(300,100000,10),(1000,400000,10)]
    # further cases: python3 evaluate_construction.py s,log2M,K ...   (e.g. 1000,400000,0)
    if len(sys.argv)>1: cases=[tuple(map(int,a.split(","))) for a in sys.argv[1:]]
    for c in cases: run(*c)
