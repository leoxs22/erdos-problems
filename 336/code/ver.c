#include <stdio.h>
int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int dist[400000],q[400000];
int diam(int N,int s){ for(int i=0;i<N;i++)dist[i]=-1; int h=0,t=0; dist[0]=0;q[t++]=0;
 while(h<t){int v=q[h++]; int a=(v+1)%N,b=(v+s)%N; if(dist[a]<0){dist[a]=dist[v]+1;q[t++]=a;} if(dist[b]<0){dist[b]=dist[v]+1;q[t++]=b;}}
 return t==N? dist[q[t-1]] : -1;}
int main(){int bad=0; for(int u=1;u<=300;u++){
 long N0=(u+1)*(3L*u+1), N1=3L*u*u+6*u+2, N2=(u+1)*(3L*u+5);
 int s0=3*u+3, s1=3*u+2, s2=N2-3*(u+1);
 int d0=diam(N0,s0), d1=diam(N1,s1), d2=diam(N2,s2);
 if(d0!=3*u||d1!=3*u+1||d2!=3*u+2||gcd(s0-1,N0)!=1||gcd(s1-1,N1)!=1||gcd(s2-1,N2)!=1){bad++;printf("bad u=%d %d %d %d\n",u,d0,d1,d2);} }
 printf("bad=%d\n",bad);}
