// Independent audit of the 3,4,6 sliding-window bound.
// C++17. Read an int32 little-endian table, check it, then use its slacks.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using Word=std::uint64_t;
using Key=std::uint32_t;
constexpr int slots=1<<21, cap=18, inf=10000;
constexpr int initial[3]={-9,-9,-11}, memory[3]={9,6,6}, step[3]={3,4,6};
constexpr Key pack(int a,int b,int c){return a*4096+b*64+c;}
constexpr int bitcount(Word m){return __builtin_popcountll(m);}
void insist(bool ok, const char* what){if(!ok) throw std::runtime_error(what);}

// The signatures are formed independently, by taking all differences
// of prefix sums. Low bits mean early positions throughout this file.
using Pattern=std::vector<int>;
Pattern signature(int k, int mask){
    int prefix[14]={}, count=0;
    for (int v=initial[k]; mask; ++v, mask/=2){
        if(mask%2){prefix[count+1]=prefix[count]+v; ++count;}
    }
    // All one-arc coordinate sums lie between -66 and 3.
    Pattern out;
    for(int i=0;i<count;++i)for(int j=i+1;j<=count;++j)
        out.push_back(256*(j-i)*step[k]+prefix[j]-prefix[i]);
    return out;
}
using Cset=std::array<Word,64>;
Cset ac[4096],bc[1024];
bool ab[4096][1024];
int phi[slots], input[slots], output[slots], in2[slots], out2[slots];
struct Edge{Key from,to; int loss;};
std::vector<Edge> candidates;
std::vector<Key> reverse_tight[slots];
void build_relations(){
    std::vector<Pattern> p[3];
    for(int k=0;k<3;++k)
        for(int mask=0; mask<(1<<(memory[k]+step[k])); ++mask)
            p[k].push_back(signature(k,mask));
    // For each forbidden signature, index every C window containing it.
    std::vector<Cset> hit(20000);
    for(int c=0;c<4096;++c)
        for(int z:p[2][c])hit.at(z)[c%64]|=Word(1)<<(c/64);
    std::vector<int> marker(20000,-1);
    for(int k=0;k<2;++k){
        for(int u=0;u<int(p[k].size());++u){
            auto &w=(k==0?ac[u]:bc[u]);
            w.fill(~Word(0));
            for(int z:p[k][u]){
                marker.at(z)=u;
                for(int j=0;j<64;++j)w[j]&=~hit[z][j];
            }
            if(k==0)
                for(int b=0;b<1024;++b)
                    ab[u][b]=std::none_of(p[1][b].begin(),p[1][b].end(),
                        [&](int z){return marker[z]==u;});
        }
    }
}
void load_table(const char* name){
    std::ifstream f(name,std::ios::binary);
    insist(bool(f),"missing potential table");
    int good=0,height=0;
    for(int a=0;a<512;++a) for(int b=0;b<64;++b)for(int c=0;c<64;++c){
        unsigned char p[4]; f.read(reinterpret_cast<char*>(p),4);
        insist(bool(f),"potential table truncated");
        Word x=0;
        for(int t=3;t>=0;--t)x=256*x+p[t];
        bool valid=ab[a][b] && (ac[a][c]&bc[b][c]&1);
        insist(valid ? x<=17 : x==4294967295ULL,"validity or potential range");
        int val=valid?int(x):-1;
        phi[pack(a,b,c)]=val;
        height=std::max(height,val);
        good+=valid;
    }
    insist(f.peek()==std::char_traits<char>::eof(),"trailing bytes");
    std::cout<<"valid states "<<good<<" maximum potential "<<height<<std::endl;
}
// Scan twice so only the roughly twelve million primary arcs need storage.
template<bool collect> void enumerate(){
    if(!collect){
        std::fill_n(input,slots,inf);
        std::fill_n(output,slots,inf);
    }else candidates.reserve(13000000);
    std::uint64_t count=0,tight=0,cheap=0;
    int charge[64]={};
    for(int c=0;c<64;++c)charge[c]=4*bitcount(c);
    for(int a=0;a<4096;++a)for(int b=0;b<1024;++b)if(ab[a][b]){
        Key oldbase=pack(a%512,b%64,0),newbase=pack(a/8,b/16,0);
        int shift=51-charge[a/512]-2*charge[b/64];
        for(int c=0;c<64;++c){
            Word valid=ac[a][c]&bc[b][c];
            if(!valid)continue;
            Key u=oldbase+c;
            insist(phi[u]>=0,"arc from invalid state");
            int rem=phi[u]+shift;
            while(valid){
                int last=__builtin_ctzll(valid); valid&=valid-1;
                Key v=newbase+last;
                int d=rem-phi[v]-charge[last];
                insist(phi[v]>=0 && d>=0,"invalid endpoint or negative slack");
                if constexpr(collect){
                    if(input[u]+d+output[v]<=cap)candidates.push_back({u,v,d});
                    continue;
                }
                input[v]=std::min(input[v],d);output[u]=std::min(output[u],d);
                if(d<=cap)++cheap;
                if(!d){++tight;reverse_tight[v].push_back(u);}
                ++count;
            }
        }
    }
    if constexpr(collect)return;
    std::cout<<"arcs "<<count<<" tight "<<tight<<" slack <= "<<cap<<" "<<cheap<<std::endl;
    // Telescoping any tight path to a zero state proves that every
    // feasible nonnegative potential is at least phi at its source.
    std::vector<unsigned char> marked(slots,0);
    std::vector<Key> queue;
    for(Key z=0;z<slots;++z)if(phi[z]==0){marked[z]=1;queue.push_back(z);}
    for(std::size_t front=0;front<queue.size();++front){
        for(Key u:reverse_tight[queue[front]])
            if(!marked[u]){marked[u]=1;queue.push_back(u);}
    }
    for(Key z=0;z<slots;++z)
        insist((phi[z]>=0)==bool(marked[z]),"not the least potential");
    std::cout<<"states reaching zero along tight arcs "<<queue.size()<<std::endl;
}

void statistics(int S){
    std::fill_n(in2,slots,inf);std::fill_n(out2,slots,inf);
    std::uint64_t primary=0,secondary=0;
    for(auto a:candidates)if(input[a.from]+a.loss+output[a.to]<=S){
        ++primary;
        in2[a.to]=std::min(in2[a.to],input[a.from]+a.loss);
        out2[a.from]=std::min(out2[a.from],a.loss+output[a.to]);
    }
    for(auto a:candidates)if(in2[a.from]+a.loss+out2[a.to]<=S)++secondary;
    std::cout<<"S "<<S<<" primary "<<primary<<" central "<<secondary<<std::endl;
}

struct Next{Key z; int d;};
std::vector<Next> middle[slots], toward[slots], away[slots];
int chunk(Key z,int k){return k==0 ? z/4096 : k==1 ? z/64%64 : z%64;}
struct Record{
    // A common normalized length can only be a multiple of six.
    // No signature repeats within one track, since the block sum
    // increases strictly with the starting position at fixed length.
    // At depth 12 there are at most 78 terms on a track. Their sums
    // lie in [-66,2211]. Even all three triangular counts total <15000.
    bool present[100][5000]{};
    int pref[3][100]{},n[3]{};
    struct Item{int x,y;};
    Item trail[15000]{};
    int size=0;
    void undo(int m){
        while(size>m){auto x=trail[--size];present[x.x][x.y]=false;}
    }
    bool enter(Key z,int k,int q,int take){
        int w=chunk(z,k)>>(memory[k]-take);
        for(int pos=initial[k]+step[k]*q+memory[k]-take; w; w>>=1,++pos){
            if(!(w&1))continue;
            int count=++n[k];
            pref[k][count]=pref[k][count-1]+pos;
            int skip=k==0?2:k==1?3:1;
            for(int len=skip;len<=count;len+=skip){
                int x=len*step[k]/6,y=pref[k][count]-pref[k][count-len]+128;
                if(present[x][y])return false;
                present[x][y]=true;
                trail[size++]={x,y};
            }
        }
        return true;
    }
    bool append(Key z,int q){
        for(int k=0;k<3;++k)if(!enter(z,k,q,q==0?memory[k]:step[k]))return false;
        return true;
    }
    void reset(){
        undo(0);
        for(auto &t:n)t=0;
    }
};
Record live, independent;
Key path[14]; // path[2]..path[11] central
bool valid(int a,int b){
    independent.reset();
    for(int q=a;q<=b;++q)if(!independent.append(path[q],q-a))return false;
    return true;
}
std::uint64_t visits[12],passed[12],bounds[4][cap+1];
// Try the thirteenth edge directly. Its only remaining boundary
// estimate is the minimum cost of the first edge entering path[1].
void final_extension(int loss){
    const int prefix=loss+input[path[1]]+51+phi[path[12]];
    for(int a=0;a<8;++a)for(int b=0;b<16;++b)for(int c=0;c<64;++c){
        int newA=chunk(path[12],0)/8 + 64*a;
        int newB=chunk(path[12],1)/16 + 4*b;
        Key v=pack(newA,newB,c);
        if(phi[v]<0)continue;
        int budget=prefix-phi[v]-4*(bitcount(a)+2*bitcount(b)+bitcount(c));
        if(budget>cap)continue;
        path[13]=v;
        // The state check alone need not imply an allowed edge.
        // Full rechecking includes the single-step comparison.
        if(valid(1,13)){
            insist(budget>=0,"negative total slack");
            ++bounds[3][budget];
        }
    }
}
void left_extension(int loss){
    for(auto x:toward[path[2]]){
        int budget=input[x.z]+x.d+loss+output[path[12]];
        if(budget>cap)continue;
        path[1]=x.z;
        if(valid(1,12)){
            ++bounds[2][budget];
            final_extension(loss+x.d);
        }
    }
}
void right_extension(int loss){
    for(auto x:away[path[11]]){
        int budget=in2[path[2]]+loss+x.d+output[x.z];
        if(budget>cap)continue;
        path[12]=x.z;
        if(!valid(2,12))continue;
        ++bounds[1][budget];
        left_extension(loss+x.d);
    }
}
void scan(int depth,int loss){
    int budget=in2[path[2]]+loss;
    if(depth==9){
        ++bounds[0][budget+out2[path[11]]];
        right_extension(loss);
        return;
    }
    int saved=live.size;
    int earlier[]={live.n[0],live.n[1],live.n[2]};
    for(auto x:middle[path[depth+2]]){
        if(budget+x.d+out2[x.z]>cap)continue;
        ++visits[depth+1];
        path[depth+3]=x.z;
        if(live.append(x.z,depth+1)){
            ++passed[depth+1];scan(depth+1,loss+x.d);
        }
        live.undo(saved);
        std::copy_n(earlier,3,live.n);
    }
}
void solve(){
    for(auto e:candidates){
        if(input[e.from]+e.loss+output[e.to]>cap)continue;
        toward[e.to].push_back({e.from,e.loss});
        away[e.from].push_back({e.to,e.loss});
        if(in2[e.from]+e.loss+out2[e.to]<=cap)
            middle[e.from].push_back({e.to,e.loss});
    }
    std::vector<Edge>().swap(candidates);
    for(Key u=0;u<slots;++u)if(!middle[u].empty()){
        live.reset();path[2]=u;
        insist(live.append(u,0),"bad initial window");
        scan(0,0);
    }
    for(int t=1;t<=9;++t)std::cout<<"length "<<t<<" tested "<<visits[t]<<" compatible "<<passed[t]<<"\n";
    for(int S=11;S<=cap;++S){
        std::cout<<"budget "<<S;
        for(int i=0;i<4;++i){
            std::uint64_t sum=0;
            for(int j=0;j<=S;++j)sum+=bounds[i][j];
            std::cout<<" length "<<9+i<<" "<<sum;
        }
        std::cout<<std::endl;
    }
}
}
int main(int argc,char**argv){
    build_relations();
    load_table(argc>1?argv[1]:"pot.bin");
    enumerate<false>();
    enumerate<true>();
    // The final iteration sets in2/out2 for the common search cap.
    // A path feasible at a smaller budget is always retained here.
    for(int S=11;S<=cap;++S)statistics(S);
    solve();
    for(auto n:bounds[3])insist(n==0,"surviving twelve-arc path");
}
