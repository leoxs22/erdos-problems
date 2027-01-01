// Standalone C++17 verification of the thirteen-step slack inequality.
// Oldest positions occupy low bits. No input data are required.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;

namespace {
constexpr int N = 1 << 21, cap = 18, inf = 1000;
constexpr int step[3] = {3,4,6}, width[3] = {9,6,6}, start[3] = {-9,-9,-11};
using U = uint64_t;
using Row = array<U,64>;
Row ac[4096], bc[1024];
bool ab[4096][1024];
int P[N];

void check(bool ok) {
    if (!ok) throw logic_error("certificate failed");
}

// For each multiple of len, store the sums of sublists of that length.
// A one-step window has coordinate sums in [-66,3]. At most six
// multiples can occur on both sides of any pair of tracks.
using Runs = array<array<U,2>,7>;
Runs sums(int mask, int first, int len) {
    Runs bits{};
    vector<int> x;
    for (int t=0; mask; ++t, mask>>=1) if (mask&1) {
        x.push_back(first+t);
        int sum=0, h=0;
        for (auto it=x.rbegin(); it!=x.rend(); ++it) {
            sum+=*it;
            ++h;
            if (h%len==0 && h/len<=6) {
                int w=sum+80;
                check(0<=w && w<128);
                bits[h/len][w/64] |= U(1)<<(w%64);
            }
        }
    }
    return bits;
}

// For tracks i,j compare lengths r*k and s*k.
// For j=c, bit z of entry [a][b] permits full c mask b+64*z.
void table(int i, int j, int r, int s, Row *out) {
    int n=1<<(width[i]+step[i]), m=1<<(width[j]+step[j]);
    vector<Runs> left, right;
    for (int a=0; a<n; ++a) left.push_back(sums(a,start[i],r));
    for (int b=0; b<m; ++b) right.push_back(sums(b,start[j],s));
    for (int a=0; a<n; ++a) for (int b=0; b<m; ++b) {
        U hit=0;
        for (int k=1; k<=6; ++k) for (int l=0; l<2; ++l)
            hit |= left[a][k][l] & right[b][k][l];
        if (!hit) {
            if (out) out[a][b%64] |= U(1)<<(b/64);
            else ab[a][b]=true;
        }
    }
}

template<class Callback>
void outgoing(int u, Callback visit) {
    if (P[u]<0) return;
    int a=u>>12, b=(u>>6)&63, c=u&63;
    for (int i=a; i<4096; i+=512) for (int j=b; j<1024; j+=64) {
        if (!ab[i][j]) continue;
        int base=(i>>3)*4096+(j>>4)*64;
        int gain=4*__builtin_popcount(i>>9)+8*__builtin_popcount(j>>6)-51;
        for (U bits=ac[i][c]&bc[j][c]; bits; bits&=bits-1) {
            int k=__builtin_ctzll(bits);
            int v=base+k;
            check(P[v]>=0);
            visit(v,gain+4*__builtin_popcount(k));
        }
    }
}

void potential() {
    table(0,1,4,3,nullptr);
    table(0,2,2,1,ac);
    table(1,2,3,2,bc);
    int valid=0;
    for (int u=0; u<N; ++u) {
        int a=u>>12, b=(u>>6)&63, c=u&63;
        if (ab[a][b] && (ac[a][c]&bc[b][c]&1)) ++valid;
        else P[u]=-1;
    }
    cout << "valid states " << valid << endl;
    check(valid==635697);
    // Cache (target, 4*T-51) in a single word for the construction.
    vector<int> off(N+1), arcs;
    arcs.reserve(255000000);
    for (int u=0; u<N; ++u) {
        off[u]=int(arcs.size());
        outgoing(u,[&](int v,int g) {
            if (g>=-17) arcs.push_back(64*v+g+17);
        });
    }
    off[N]=int(arcs.size());
    for (int t=1; ; ++t) {
        check(t<=80);
        bool changed=false;
        for (int u=N-1; u>=0; --u) {
            int z=P[u];
            for (int k=off[u]; k<off[u+1]; ++k)
                z=max(z,arcs[k]%64-17+P[arcs[k]/64]);
            check(z<=17);
            if (P[u]!=z) changed=true;
            P[u]=z;
        }
        if (!changed) {
            cout << "potential sweeps " << t << ", maximum "
                 << *max_element(P,P+N) << endl;
            break;
        }
    }
}

// Each word stores all present positions in one track for up to twelve
// steps, starting at the initial state's left endpoint.
using Wide = __uint128_t;
struct Window {
    Wide x[3];
    explicit Window(int u) : x{Wide(u>>12),Wide(u>>6&63),Wide(u&63)} {}
    void append(int v, int t) {
        x[0] |= Wide(v>>18)<<(9+3*t);
        x[1] |= Wide(v>>8&15)<<(6+4*t);
        x[2] |= Wide(v&63)<<(6+6*t);
    }
    void prepend(int u) {
        Window first(u);
        for (int i=0; i<3; ++i) x[i]=(x[i]<<step[i])|first.x[i];
    }
    // Test sublists ending at positions added after t steps.
    // For a prepended step use t=0, checking the combined window again.
    bool compatible(int t) const {
        int prefix[3][85]{}, count[3]{};
        for (int i=0; i<3; ++i) for (Wide z=x[i]; z; z&=z-1) {
            int bit=U(z) ? __builtin_ctzll(U(z)) : 64+__builtin_ctzll(U(z>>64));
            int l=++count[i];
            prefix[i][l]=prefix[i][l-1]+start[i]+bit;
        }
        for (int i=0; i<3; ++i) for (int l=count[i]; l>0; --l) {
            if (prefix[i][l]-prefix[i][l-1]<start[i]+width[i]+step[i]*t) break;
            for (int j=0; j<3; ++j) if (i!=j) for (int k=1; k<=l; ++k) {
                if (k*step[i]%step[j]) continue;
                int h=k*step[i]/step[j], sum=prefix[i][l]-prefix[i][l-k];
                for (int a=count[j]; a>=h; --a) {
                    int diff=prefix[j][a]-prefix[j][a-h]-sum;
                    if (!diff) return false;
                    if (diff<0) break; // sums decrease as a decreases
                }
            }
        }
        return true;
    }
};

struct Arc { int v,d; };
vector<int> in1(N,inf), out1(N,inf), in2(N,inf), out2(N,inf);
vector<vector<Arc>> retained(N), central(N), incoming(N);
long long paths[13]{};

void filter() {
    long long edges=0, tight=0, first=0, second=0;
    for (int u=0; u<N; ++u) outgoing(u,[&](int v,int g) {
        int d=P[u]-P[v]-g;
        check(d>=0);
        ++edges;
        if (!d) ++tight;
        in1[v]=min(in1[v],d);
        out1[u]=min(out1[u],d);
    });
    cout << "edges " << edges << ", tight " << tight << endl;
    check(edges==1050839511 && tight==988116);
    for (int u=0; u<N; ++u) outgoing(u,[&](int v,int g) {
        int d=P[u]-P[v]-g;
        if (in1[u]+d+out1[v]>cap) return;
        ++first;
        retained[u].push_back({v,d});
        incoming[v].push_back({u,d});
        in2[v]=min(in2[v],in1[u]+d);
        out2[u]=min(out2[u],d+out1[v]);
    });
    for (int u=0; u<N; ++u) for (auto [v,d]:retained[u])
        if (in2[u]+d+out2[v]<=cap) {
            central[u].push_back({v,d});
            ++second;
        }
    cout << "retained " << first << ", central " << second << endl;
}

// Positions 3..11 are known. Add positions 12, 2, 13 in that order.
// The argument cost is the sum on the known edges only.
void extend(Window w,int root,int last,int cost) {
    for (auto [v,d]:retained[last]) {
        if (in2[root]+cost+d+out1[v]>cap) continue;
        Window right=w;
        right.append(v,9);
        if (!right.compatible(9)) continue;
        ++paths[10];
        for (auto [u,e]:incoming[root]) {
            int spent=in1[u]+e+cost+d;
            if (spent+out1[v]>cap) continue;
            Window both=right;
            both.prepend(u);
            if (!both.compatible(0)) continue;
            ++paths[11];
            int subtotal=spent+P[v];
            outgoing(v,[&](int z,int g) {
                if (subtotal-P[z]-g>cap) return;
                Window lastStep=both;
                lastStep.append(z,11);
                if (lastStep.compatible(11)) ++paths[12];
            });
        }
    }
}

void search(Window w,int root,int u,int t,int cost) {
    if (t==9) {
        extend(w,root,u,cost);
        return;
    }
    for (auto [v,d]:central[u]) {
        if (in2[root]+cost+d+out2[v]>cap) continue;
        Window next=w;
        next.append(v,t);
        if (next.compatible(t)) {
            ++paths[t+1];
            search(next,root,v,t+1,cost+d);
        }
    }
}
} // namespace

int main(int argc,char **argv) {
    potential();
    filter();
    for (int u=0; u<N; ++u) if (!central[u].empty())
        search(Window(u),u,u,0,0);
    for (int t=1; t<=12; ++t)
        cout << "length " << t << " compatible " << paths[t] << '\n';
    check(paths[9]==54249 && paths[10]==11615 && paths[11]==965 && paths[12]==0);
    if (argc==2) {
        // Optional export for the independent auditor.
        ofstream file(argv[1],ios::binary);
        for (int p:P) for (int j=0; j<4; ++j)
            file.put(char((uint32_t(p)>>(8*j))&255));
        file.close();
        check(bool(file));
    }
    cout << "PASS\n";
}
