import sys
def mdd(N,s):
    # BFS distances with tie-break min j: compute minimal (i+j, j) rep for each residue
    best={}
    D=0
    for t in range(0,3*int((3*N)**.5)+10):
        for j in range(0,t+1):
            i=t-j; r=(i+j*s)%N
            if r not in best: best[r]=(i,j)
        if len(best)==N: return best,t
def params(N,s):
    best,D=mdd(N,s)
    S=set(best.values())
    l=1+max(i for i,j in S if j==0); h=1+max(j for i,j in S if i==0)
    # missing corner
    w=l-(1+max([i for i,j in S if j==h-1]+[-1])); y=h-(1+max([j for i,j in S if i==l-1]+[-1]))
    return l,h,w,y,D,len(S)==l*h-w*y
for u in range(1,7):
    for (d,N,s) in [(3*u,(u+1)*(3*u+1),3*u+3),(3*u+1,3*u*u+6*u+2,3*u+2),(3*u+2,(u+1)*(3*u+5),(u+1)*(3*u+5)-3*(u+1))]:
        print(u,d,N,s,params(N,s))
