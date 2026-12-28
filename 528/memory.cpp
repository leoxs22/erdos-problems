// Independent fixed-point check for memory 14 on Z^d, 6 <= d <= 12.
// Compile with c++ -O3 -std=c++17 memory.cpp -o /tmp/memory
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

using U = std::uint64_t;
using Id = std::uint32_t;
using Wide = unsigned __int128;
constexpr unsigned K = 14;
constexpr Id table_size = 1u << 24;
constexpr Id max_states = 9300000;

void require(bool condition) {
    if (!condition) {
        std::fprintf(stderr, "Check failed\n");
        std::exit(1);
    }
}

// Relative steps backwards from the tip, newest in low nibble.
// Symbol 1+2*axis+sign. Zero terminates the word.
// Prepend a backwards step to a valid word. Return 0 for a collision.
U advance(U word, unsigned step) {
    int delta[8] = {};
    unsigned renumber[8] = {};
    unsigned next = 1;
    U result = 0;
    int norm = 0;
    for (unsigned age = 1; age <= K; ++age) {
        unsigned a = step / 2, s = step % 2;
        int &x = delta[a];
        norm -= std::abs(x);
        x += (s ? -1 : 1);
        norm += std::abs(x);
        if (norm == 0) return 0;
        if (age + norm > K) break;
        if (!renumber[a]) {
            renumber[a] = next + s;
            next += 2;
        }
        unsigned symbol = 1 + ((renumber[a]-1) ^ s);
        require(symbol <= 14);
        result |= U(symbol) << (4*(age-1));
        if (!word) break;
        step = (word & 15) - 1;
        word >>= 4;
    }
    return result;
}

struct Graph {
    std::vector<Id> edges, offset;
    std::vector<unsigned char> axes;
    Graph() {
        std::vector<U> words;
        words.reserve(max_states);
        edges.reserve(77000000);
        offset.reserve(max_states+1);
        axes.reserve(max_states);
        std::vector<Id> slots(table_size);
        auto intern = [&](U word) -> Id {
            // Multiplicative hashing, collision resolution by exact comparison.
            Id p = (word * 11400714819323198485ULL) >> 40;
            while (slots[p]) {
                Id i = slots[p]-1;
                if (words[i] == word) return i;
                p = (p+1) % table_size;
            }
            require(words.size() < max_states);
            words.push_back(word);
            slots[p] = words.size();
            return slots[p]-1;
        };
        intern(0);
        for (Id i = 0; i < words.size(); ++i) {
            U w = words[i];
            unsigned u = 0;
            for (U v=w; v; v>>=4)
                u = std::max(u, (unsigned(v & 15)+1)/2);
            require(u <= 7);
            axes.push_back(u);
            offset.push_back(edges.size());
            U fresh = advance(w, 2*u);
            require(fresh != 0);
            edges.push_back(intern(fresh));
            for (unsigned e=0; e<2*u; ++e) {
                U y = advance(w, e);
                if (y) edges.push_back(intern(y));
            }
            require(edges.size() <= 77000000);
        }
        offset.push_back(edges.size());
        std::printf("states=%zu transitions=%zu\n", axes.size(), edges.size());
        require(axes.size() == 9209674 && edges.size() == 75720192);
    }
    void verify(unsigned d, U numerator) const {
        std::vector<U> v(axes.size(), U(1)<<53), w(v);
        // Nonempty states only. The empty state cannot be re-entered.
        for (int iter=1; iter<=60; ++iter) {
            bool ok = true;
            for (Id i=1; i<axes.size(); ++i) {
                if (axes[i]>d) continue;
                Id j = offset[i];
                U total = 2*(d-axes[i])*v[edges[j]];
                for (++j; j<offset[i+1]; ++j) total += v[edges[j]];
                if (Wide(total)*1000000000 > Wide(numerator)*v[i]) ok = false;
                w[i] = total/(2*d-1);
                require(w[i] && w[i] <= (U(1)<<53));
            }
            if (ok) {
                std::printf("d=%u  upper=%llu/1000000000  iteration=%d\n",
                            d, (unsigned long long)numerator, iter);
                return;
            }
            v.swap(w);
        }
        require(false);
    }
};

int main() {
    std::setbuf(stdout, nullptr);
    Graph graph;
    const U targets[] = {10883942380,12905418117,14920468772,16931474000,
                         18939827220,20946368343,22951623933};
    for (unsigned d=6; d<=12; ++d) graph.verify(d, targets[d-6]);
}
