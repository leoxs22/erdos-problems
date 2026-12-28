"""Floating point heuristic only. Find planes for verification."""
from math import sqrt

def prices(n,m,V,layers=5):
    k=n-1
    J=3*m//(2*n)
    def row(x):
        c=1-x**k
        E=x**(2*k-1)*(1-x)
        D=0
        f=1
        ws=[(1-x**(k-l))**(2*(k+1)*l) for l in range(min(k-2,layers))]
        for i in range(1,J+1):
            delta=0
            for layer in range(min(k-2,layers)):
                l=min(k,2**(k-layer-2),((k-layer)*i-1)//(V-n))
                delta+=l/2*(1-max(0,l-1)*2**(1-k+layer))*ws[layer]
            D+=delta
            yield (x**k+E/c*(x**k*D-delta))*f
            f*=c
    g=[0.0]*(J+1)
    for j in range(100):
        x=(j+.5)/200
        for i,(a,b) in enumerate(zip(row(x),row(1-x)),1):
            g[i]+=a*b/100
    return g

def best(n,m,L,V,g):
    k=n-1
    ds=[]
    for d in range((L-2)//k+1,m+1):
        a=k*d//(V-1)
        T=d*(d-1)-(2*a*k*d-(V-1)*a*(a+1)+k-2)//(k-1)
        if T>=0:ds.append((d,T))
    G=[0]
    for z in g[1:]:G.append(G[-1]+z)
    def evaluate(alpha):
        j=0
        while j+1<len(g) and g[j+1]>(k-1)*alpha:j+=1
        hull=[]
        for d,T in ds:
            s=min(T,d*j) if j<len(g)-1 else T
            l=min(len(g)-2,s//d)
            y=d*G[l]+(s-d*l)*g[l+1]-alpha*(d*(d-1)+(k-1)*s)
            while len(hull)>1:
                a,b=hull[-2];u,w=hull[-1]
                if (w-b)*(d-u)>(y-w)*(u-a):break
                hull.pop()
            hull.append((d,y))
        def score(i):
            a,b=hull[i];u,w=hull[i+1]
            beta=(w-b)/(u-a)
            gamma=b-beta*a
            return (beta*n*m+max(gamma*V,gamma*L)+alpha*k*m*(m-1),alpha,beta,gamma)
        return min(map(score,range(len(hull)-1)))
    lo=0;hi=g[1]/(k-1)
    for _ in range(30):
        u=(2*lo+hi)/3;w=(lo+2*hi)/3
        if evaluate(u)[0]<evaluate(w)[0]:hi=w
        else:lo=u
    return evaluate((lo+hi)/2)
def scan(n,m,step):
    k=n-1
    vMax=int((1+sqrt(1+4*n*m*k))/2)
    ends=[int(n*k*z/100) for z in range(90,120,step)]+[int(n*k*1.3),int(n*k*1.6),int(n*k*2),vMax]
    L=2*n-1
    for V in sorted(set(ends)):
        if L>vMax:break
        print(n,m,L,V,*best(n,m,L,V,prices(n,m,V)),flush=True)
        L=V+1
if __name__=='__main__':
    import sys
    scan(*map(int,sys.argv[1:]))
