"""Optional LP search with HiGHS. The verifier is independent of this code."""
import highspy as h
import json
import sys
from collections import Counter
import itertools as it




def words(w,k=2):
    for x in it.product(range(3),repeat=w):
        p=[i for i,z in enumerate(x) if z==2]
        if all(t-s>=k for s,t in zip(p,p[1:])):
            yield x



def cols(w,m,L):
    for k in range(2,L+1):
        for x in words(w,k):
            for r in range(m):
                yield x,r,k

def column(x,r,k,m,L):
    a=[i for i,z in enumerate(x) if z==1]
    p=[i for i,z in enumerate(x) if z==2]
    w=len(x)
    E=Counter()
    I=Counter()
    E['unity',k]=1
    E['shift',k,x[:-1],r]+=1
    E['shift',k,x[1:],(r+1)%m]-=1
    E['count',k]=k*int(x[0]==2)-int(x[0]==1)
    u=tuple(a)
    if k==2:
        for l in range(3,L+1): E['a',l,u,r]=1
    else: E['a',k,u,r]=-1
    t=[sum(a[i:i+k]) for i in range(len(a)-k+1)]
    if x[0]==1:
        for i in range(1,len(t)):
            d=t[i]-t[0]
            if d>=w: break
            v=tuple(s-t[0] for s in t[1:i+1])
            s=(k*r+t[0])%m
            E['p',k,v,s]-=1
        if t:
            I['class',k,(k*r+t[0])%m]+=1
    if x[0]==2:
        I['class',k,r]-=k
        for i in range(1,len(p)):
            v=tuple(p[1:i+1])
            E['p',k,v,r]+=k
    if k==2:
        q=[p[i]+p[i+2] for i in range(len(p)-2)]
        if x[0]==2 and len(q) and a and a[0]<q[0] and q[0] not in t:
            I['extra',(2*r+q[0])%m]+=1
        if x[0]==0: I['extra',r]-=2
        for b in range(len(t)):
            for i in range(b+1,len(t)):
                d=t[i]-t[b]
                if d>=w: break
                v=tuple(y-t[b] for y in t[b+1:i+1])
                s=(2*r+t[b])%m
                for j,g in enumerate(q):
                    if min(a[b],p[j])==0 and t[b]<g<t[i] and g not in t:
                        I['h',v,s,g-t[b]]+=1
        if x[0]==2:
            for i in range(1,len(p)):
                v=tuple(p[1:i+1])
                for j in range(1,p[i]):
                    if x[j]==0:
                        I['h',v,r,j]-=2
    return E,I


def search(w=10,m=6,L=3):
    C=list(cols(w,m,L))
    names={}
    start=[0];ind=[];val=[]
    for x,r,k in C:
        E,I=column(x,r,k,m,L)
        for b,row in enumerate((E,I)):
            for s,v in row.items():
                if v:
                    ind.append(names.setdefault((b,s),len(names)))
                    val.append(v)
        start.append(len(ind))
    lp=h.HighsLp()
    lp.num_col_=lp.a_matrix_.num_col_=len(C)
    lp.num_row_=lp.a_matrix_.num_row_=len(names)
    lp.a_matrix_.format_=h.MatrixFormat.kColwise
    lp.a_matrix_.start_=start
    lp.a_matrix_.index_=ind
    lp.a_matrix_.value_=val
    lp.col_cost_=[-int(x[0]==1 and k==2) for x,r,k in C]
    lp.col_lower_=[0.]*len(C)
    lp.col_upper_=[h.kHighsInf]*len(C)
    lp.row_lower_=[-h.kHighsInf if b else float(s[0]=='unity') for b,s in names]
    lp.row_upper_=[float(s[0]=='unity') for b,s in names]
    hh=h.Highs()
    hh.setOptionValue('solver','ipm')
    hh.setOptionValue("run_crossover","off")
    hh.setOptionValue("ipm_optimality_tolerance",1e-10)
    hh.setOptionValue('threads',1)
    hh.setOptionValue('output_flag',False)
    hh.passModel(lp)
    print(w,m,len(C),len(names),flush=True)
    hh.run()
    print(hh.getModelStatus(),hh.getObjectiveValue(),flush=True)
    R=hh.getSolution()
    keys=[s for b,s in names if not b]
    k2=[s for b,s in names if b]
    l=list(R.row_dual)
    y=[l[names[0,s]] for s in keys]
    z=[l[names[1,s]] for s in k2]
    if hh.getModelStatus()!=h.HighsModelStatus.kOptimal:
        raise RuntimeError("No candidate found")
    D=10**10
    data=[(name,v) for name,a in zip(keys+k2,y+z)
          if name[0]!='unity' and (v:=round(D*a))]
    with open('candidate.json','w') as f:
        f.write(json.dumps([w,m,D,data],separators=(',',':'))+'\n')


if __name__=='__main__':
    search(*map(int,sys.argv[1:]))
