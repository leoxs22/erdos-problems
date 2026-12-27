#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int dist[20000],q[20000];
int diam(int N,int s){ for(int i=0;i<N;i++)dist[i]=-1; int h=0,t=0; dist[0]=0;q[t++]=0;
 while(h<t){int v=q[h++]; int a=(v+1)%N,b=(v+s)%N; if(dist[a]<0){dist[a]=dist[v]+1;q[t++]=a;} if(dist[b]<0){dist[b]=dist[v]+1;q[t++]=b;}}
 return dist[q[t-1]];}
int main(int c,char**v){int D=atoi(v[1]);
 for(int d=2; d<=D; d++){ int best=0,bs=0; int Nhi=(d+2)*(d+2)/3+2;
  for(int N=Nhi;N>=2 && !best;N--) for(int s=2;s<N;s++){ if(gcd(s-1,N)!=1)continue; if(diam(N,s)==d){best=N;bs=s;break;} }
  printf("d=%d Nmax=%d s=%d (d+2)^2/3=%.2f diff=%.2f\n",d,best,bs,(d+2)*(d+2)/3.0,(d+2)*(d+2)/3.0-best);}
}
