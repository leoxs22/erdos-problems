"""Integer-only verifier. Run python3 verify.py [n ...]. No third-party modules."""
from fractions import Fraction as Q
from math import comb, factorial, lcm
from pathlib import Path
from itertools import accumulate
import sys

F = 10**44
SCALE = 10**21
N = 40
BUDGETS = {7:145, 8:301, 9:623, 10:1282, 11:2633, 12:5390}

def require(ok):
    if not ok:
        raise ArithmeticError("certificate failure")

def weights():
    # Integrate each cardinal polynomial on 0..N-1, divide by N-1.
    s = N-1
    w = []
    for a in range(N):
        coeff = [1]
        for b in range(N):
            if b != a:
                coeff = [u-b*v for u,v in zip([0]+coeff,coeff+[0])]
        w.append(sum(Q(c*s**i,i+1) for i,c in enumerate(coeff)) /
                 ((-1)**(s-a)*factorial(a)*factorial(s-a)))
    den = lcm(*(q.denominator for q in w))
    require(w==w[::-1] and sum(w)==1 and sum(map(abs,w)) < 10**12)
    require(10**24*factorial(s)*10**16 < (4*s)**N)
    return den, [int(q*den) for q in w]

DEN, WT = weights()

def layers(k):
    return range(min(k-2,5))

def slopes(k):
    # Verify sum of attenuation weights <= (1+x^-1+...+x^(1-k))/k.
    for i in range(1,100):
        x,y = Q(i,100),Q(i-1,100)
        require(k*sum((1-y**(k-l))**(2*(k+1)*l) for l in layers(k))
                <= sum(x**(-a) for a in range(k)))
    # On [.99,1], sum of nonconstant weights <= 4*(10*(1-x))^14.
    require(4*10**14*Q(1,100)**13 <= Q(k-1,2))

def groups(k,r,J):
    out=[]
    for i in range(1,J+1):
        nums=[]
        for l in layers(k):
            b=k-l
            a=min(k,2**(b-2),(b*i-1)//r)
            nums.append(a*(2**(b-1)-max(0,a-1))*2**l)
        out.append(tuple(nums+[0]*(5-len(nums))))
    return out

def coeffs(k,a,b):
    # Each is a floor at precision 1/F.
    def power(t):
        return a**t*F//b**t
    p=power(k)
    e=a**(2*k-1)*(b-a)*F//b**(2*k)
    w=[]
    for l in layers(k):
        h=2*(k+1)*l
        u=b**(k-l)
        w.append((u-a**(k-l))**h*F//u**h)
    return (p,e,*(w+[0]*(5-len(w))))

def increments(k,groups,co):
    p,e,w0,w1,w2,w3,w4=co
    c=F-p
    D=0
    power=F
    for j,(a,b,u,v,z) in enumerate(groups):
        delta=(a*w0+b*w1+u*w2+v*w3+z*w4)>>k
        D+=delta
        if not j:
            yield p
        else:
            yield (power*((p*c+e*(p*D//F-delta))//F))//F
            power=power*c//F

def nodes(k):
    panels=16*k
    grid=panels*(N-1)
    for j in range(panels//2):
        for t,w in enumerate(WT):
            a=j*(N-1)+t
            yield w,coeffs(k,a,grid),coeffs(k,grid-a,grid)

def prices(k,r,J,grid):
    gs=groups(k,r,J)
    sums=[0]*J
    for wt,x,y in grid:
        for j,(a,b) in enumerate(zip(increments(k,gs,x),increments(k,gs,y))):
            sums[j]+=wt*a*b
    den=F*F*DEN*8*k
    upper=[-((-q*SCALE)//den)+10**6 for q in sums]  # allowance 10^-15
    for j in range(J-2,-1,-1):
        upper[j]=max(upper[j],upper[j+1])
    require(upper[-1]>0)
    return upper

def check(n):
    k=n-1
    m=BUDGETS[n]
    J=3*m//(2*n)
    require(J<=700 and m<=comb(2*n-1,n))
    slopes(k)
    grid=list(nodes(k))
    L=2*n-1
    worst=0
    for line in Path(__file__).with_name('planes.txt').read_text().splitlines():
        if line.startswith('#'): continue
        nn,mm,lo,V,A,B,C=map(int,line.split())
        if n!=nn: continue
        require(mm==m and lo==L and V>=L and A>=0)
        g=prices(k,V-n,J,grid)
        G=[0]+list(accumulate(g))
        j=sum(u>(k-1)*A for u in g)
        # Raise the constant if needed, using the exact worst residual.
        for d in range((L-2)//k+1,m+1):
            a=k*d//(V-1)
            T=d*(d-1)-(2*a*k*d-(V-1)*a*(a+1)+k-2)//(k-1)
            if T<0: continue
            t=min(T,d*j) if j<J else T
            i=min(J-1,t//d)
            C=max(C,d*G[i]+(t-i*d)*g[i]-A*(d*(d-1)+(k-1)*t)-B*d)
        total=A*k*m*(m-1)+B*n*m+max(C*L,C*V)
        print(n,L,V,total,flush=True)
        require(total<SCALE)
        worst=max(worst,total)
        L=V+1
    require(L*(L-1)>n*k*m)
    print('PASS',n,m+1,worst,flush=True)

if __name__=='__main__':
    for n in (list(map(int,sys.argv[1:])) or BUDGETS):
        check(n)
