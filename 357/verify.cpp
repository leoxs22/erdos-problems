// Integer certificate for the three-scale inequality. C++17.
#include <algorithm>
#include <array>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;

constexpr int K[] = {2,3,4}, shiftBy[] = {0,5,9}, width[] = {5,6,7};
constexpr int weight[] = {5,9,5}, offset[] = {0,5,11};
constexpr int states = 1 << 18, infinity = 1000000;
int field(int z, int i) {
    return (z >> offset[i]) & ((1 << width[i])-1);
}
// From most recent to oldest.
vector<int> terms(int pos, int mask) {
    vector<int> v;
    while (mask) {
        if (mask&1) v.push_back(pos);
        --pos;
        mask >>= 1;
    }
    return v;
}
bool conflict(int i, int j, const vector<int>& a, const vector<int>& b) {
    int sum = 0;
    for (int len=1; len<=int(a.size()); ++len) {
        sum += a[len-1];
        if (len*K[j] % K[i]) continue;
        int h = len*K[j]/K[i];
        for (int t=0; t+h<=int(b.size()); ++t)
            if (sum == accumulate(b.begin()+t,b.begin()+t+h,0)) return true;
    }
    return false;
}
struct Event {
    int i;
    vector<int> ones;
    Event(int i, const array<int,3>& last): i(i) {
        // Tabulate the comparisons by pairs of bit fields.
        vector<vector<char>> bad[3];
        for (int j=0;j<3;++j) if (j!=i) {
            bad[j].resize(1<<width[i]);
            for (int u=0;u<(1<<width[i]);++u) {
                auto a = terms(last[i],2*u+1);
                for (int v=0;v<(1<<width[j]);++v)
                    bad[j][u].push_back(conflict(i,j,a,terms(last[j],v)));
            }
        }
        for (int z=0;z<states;++z) {
            bool ok=true;
            for (int j=0;j<3;++j) if (j!=i && bad[j][field(z,i)][field(z,j)]) ok=false;
            if (ok) ones.push_back(z);
        }
    }
    int next(int z,int bit) const {
        int u=field(z,i);
        int v=(2*u+bit) % (1<<width[i]);
        return z+(v-u)*(1<<offset[i]);
    }
    void advance(vector<int>& d,vector<int>& tmp) const {
        fill(tmp.begin(),tmp.end(),infinity);
        for (int z=0;z<states;++z) {
            int y=next(z,0);
            tmp[y]=min(tmp[y],d[z]+weight[i]);
        }
        for (int z:ones) {
            int y=next(z,1);
            tmp[y]=min(tmp[y],d[z]);
        }
        d.swap(tmp);
    }
};
int main(){
    array<int,3> last{};
    for (int i=0;i<3;++i) last[i]=shiftBy[i]/K[i];
    vector<Event> events;
    for (int t=1;t<=12;++t) for (int i=0;i<3;++i)
        if ((t+shiftBy[i])%K[i]==0) {
            ++last[i];
            events.emplace_back(i,last);
        }
    if (events.size()!=13) throw logic_error("event count");
    size_t edges=0;
    for (const auto& e:events) edges+=states+e.ones.size();
    cout << states << " states per phase, " << edges << " edges over 13 phases\n";
    vector<int> p(states,0), tmp(states);
    for (int round=0;round<=50;++round) {
        auto d=p;
        for (const auto& e:events) e.advance(d,tmp);
        int slack=infinity;
        for (int z=0;z<states;++z) slack=min(slack,d[z]-20-p[z]);
        if (slack>=0) {
            cout << "updates " << round << ", minimum slack " << slack
                 << ", potential range [" << *min_element(p.begin(),p.end())
                 << ", " << *max_element(p.begin(),p.end()) << "]\n";
            if (*min_element(p.begin(),p.end()) < -17 || *max_element(p.begin(),p.end())>0)
                throw logic_error("potential range");
            return 0;
        }
        for (int z=0;z<states;++z) p[z]=min(p[z],d[z]-20);
    }
    throw logic_error("no certificate");
}
