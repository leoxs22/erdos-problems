"""Constants c_K of the Theorem."""
from math import log2
def omegas(K):
    """omega_n for n=K..5 from omega_n (n-2+1/kappa_n) = 1 - sum_{m>n}(omega_m-omega_{m+1})/kappa_m + omega_{n+1}/kappa_n"""
    om={K+1:0.0}; acc=0.0
    for n in range(K,4,-1):
        k=log2(n); om[n]=(1-acc+om[n+1]/k)/(n-2+1/k); acc+=(om[n]-om[n+1])/k
    return om
def c(K):
    om=omegas(K); return .5-sum((om[n]**2-om[n+1]**2)*(.5-1/log2(n)) for n in range(5,K+1))
if __name__=="__main__":
    for K in (5,6,7,8,10,20,50,200,5000): print(f"K={K}: c_K={c(K):.6f}")
