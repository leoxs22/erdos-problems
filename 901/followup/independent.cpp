#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
#include <string>
#include <sstream>
#include <cassert>
#include <algorithm>
using namespace std;
using R=long double;
using V=vector<R>;
int main(){
string row;
int ends[]={19,21,23},nb[]={0,0,0},bud[]={1284,2635,5394};
R worst[]={0,0,0},err=0;
while(getline(cin,row)){
istringstream in(row);
int n,m,L,U;
R A,B,C;
if(!(in>>n>>m>>L>>U>>A>>B>>C)||n<10)continue;
int k=n-1,J=3*m/(2*n),r=U-n;
int ix=n-10;
assert(L==ends[ix]&&U>=L&&m==bud[ix]&&A>=0&&J<=700);
ends[ix]=U+1;nb[ix]++;
A/=1e21L;B/=1e21L;C/=1e21L;
auto h=[&](R x){
V ans(J+1),w(5);
for(int l=0;l<5;l++)w[l]=pow(1-pow(x,k-l),2*n*l);
R p=pow(x,k),c=1-p,E=p*p*(1-x)/x,D=0,pr=1,avoid=1;
for(int j=1;j<=J;j++){
for(int l=0;l<5;l++){
int b=k-l;
int a=min({k,1<<(b-2),(b*j+r-1)/r-1});
D+=.5L*a*(1-(a-1)*ldexp(1.L,1-b))*w[l];
}
R cur=pr*(c+D*E);
ans[j]=avoid-cur;avoid=cur;pr*=c;
}return ans;};
auto integrate=[&](int N){
V g(J+1);
for(int i=1;i<=N/2;i++){
R t=cos(acos(-1.L)*(i-.25L)/(N+.5L)),dp=0;
for(int it=0;it<10;it++){
R u=1,v=t;
for(int l=2;l<=N;l++){
R z=((2*l-1)*t*v-(l-1)*u)/l;u=v;v=z;}
dp=N*(u-t*v)/(1-t*t);
t-=v/dp;}
V x=h((1-t)/2),y=h((1+t)/2);
for(int j=1;j<=J;j++)g[j]+=2*x[j]*y[j]/((1-t*t)*dp*dp);
}
return g;
};
V g=integrate(160),g2=integrate(96);
for(int j=1;j<=J;j++){err=max(err,abs(g[j]-g2[j]));g[j]+=1e-15L;if(j>=2)assert(g[j]<g[j-1]);}
V G(J+1);for(int j=1;j<=J;j++)G[j]=G[j-1]+g[j];
for(int d=(L+k-2)/k;d<=m;d++){
int a=k*d/(U-1),s=k*d%(U-1);
int loss=(U-1-s)*a*(a-1)+s*a*(a+1);
int T=d*(d-1)-(int)ceil((R)loss/(k-1));
if(T<0)continue;
for(int j=0;j<=min(J,T/d)+1;j++){
int t=j<=min(J,T/d)?d*j:T;
int q=min(t/d,J);
R target=d*G[q]+(t-d*q)*g[min(q+1,J)];
C=max(C,target-A*(d*(d-1)+(k-1)*t)-B*d);
}}
R total=A*k*m*(m-1)+B*n*m+max(C*L,C*U);
cout<<n<<" "<<L<<" "<<U<<" "<<setprecision(16)<<total<<endl; 
worst[ix]=max(worst[ix],total);
}
for(int i=0;i<3;i++){
int cap=(10+i)*(9+i)*bud[i];
assert(ends[i]*(ends[i]-1)>cap&&(ends[i]-1)*(ends[i]-2)<=cap);
cout<<10+i<<" bands "<<nb[i]<<" last "<<ends[i]-1<<" worst "<<worst[i]<<endl;}
cout<<"max discrepancy "<<err<<endl;
}
