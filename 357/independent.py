"""Independent 357 audit. Consecutive blocks as (length, sum) tuples."""
import numpy as np
from math import ceil,floor
width={2:5,3:6,4:7}
shift={2:0,3:5,4:9}
cost={2:5,3:9,4:5}
events=sorted((k*x-shift[k], k,x) for k in width for x in range(-10,20) if 1<=k*x-shift[k]<=12)
dims=tuple(2**width[k] for k in width)
states=np.arange(2**18)
slices=np.unravel_index(states,dims)
def records(k,last,b):
 return [last-width[k]+1+j for j in range(width[k]) if b>>j&1]
def blocks(a,k,start=False):
 return {(12*(j-i)//k,sum(a[i:j])) for i in range(len(a)) for j in range(i+1,len(a)+1) if not start or j==len(a)}
data=[]; nedge=0
for t,k,pos in events:
 flags=np.ones(len(states),dtype=bool)
 for j in width:
  if j==k:continue
  last=(t+shift[j]-int(j>k))//j
  old=[blocks(records(j,last,b),j) for b in range(1<<width[j])]
  new=[blocks(records(k,pos-1,b)+[pos],k,True) for b in range(1<<width[k])]
  compat=np.array([[a.isdisjoint(b) for b in old] for a in new])
  flags&=compat[slices[k-2],slices[j-2]]
 nedge+=flags.sum()+len(states)
 target=list(slices)
 target[k-2]=target[k-2]//2
 zero=np.ravel_multi_index(tuple(target),dims)
 target[k-2]=target[k-2]+2**(width[k]-1)
 one=np.ravel_multi_index(tuple(target),dims)
 data.append((cost[k],zero,one[flags],flags))
print(len(events),nedge)
p=np.zeros(len(states),dtype=np.int32)
for iteration in range(100):
 q=p.copy()
 for c,z,o,f in data:
  r=np.full_like(q,10**7)
  np.minimum.at(r,z,q+c)
  np.minimum.at(r,o,q[f])
  q=r
 slack=np.min(q-p)-20
 if slack>=0:break
 p=np.minimum(p,q-20)
print(iteration,slack,p.min(),p.max())
assert (iteration,slack,p.min(),p.max())==(14,0,-17,0)
for n in range(72,72+24):
 a=(n+7)//8;b=(2*n-9)//12
 assert (b-a)*24>=n-66 and 4*a+1>=n/2 and (4*b+1)*3<=2*n and 6*a>=3*n/4 and 6*b<=n
 assert 336*14*((n+1)//2+1)-336*(5*(b-a)-32)<=14*(163*n+6*336)
