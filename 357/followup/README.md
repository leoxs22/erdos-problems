# Distinct consecutive sums below 0.480

Leandro Narosky · Addendum to [submission guez22](https://erdosproblemaday.com/submission/guez22)

For every strictly increasing sequence in $[1,n]$ whose nonempty consecutive
blocks have distinct sums, we obtain
$$
 f(n)\le \frac{149}{312}n+\lceil\sqrt n\rceil+6.
$$

The [proof](PROOF.md) builds on [Sonny's Theorem B](https://doi.org/10.5281/zenodo.25252984).
Our original submission missed that work. The new coefficient
$149/312\approx0.4775641$ improves its $139/288\approx0.4826389$ by
$19/3744$. The main question, whether $f(n)=o(n)$, remains open.

Sonny's potential limits the score in an individual window. We prove
that every thirteen consecutive steps lose at least nineteen units in
the scaled score. The key extra condition compares blocks spanning
multiple windows. The counting argument also bounds early omissions
using sums of singletons and adjacent pairs.

## Reproduction

Use a 64-bit GCC or Clang build with C++17 and unsigned 128-bit
integers. Allow about 2 GB of free memory. Run the programs sequentially
from this directory. The optional argument of the first program writes
the generated potential to a new file for the second check.

~~~sh
c++ -std=c++17 -O3 verify.cpp -o verify
./verify potential.bin > run.txt
diff -u results.txt run.txt
c++ -std=c++17 -O3 audit.cpp -o audit
./audit potential.bin > second.txt
diff -u audit.txt second.txt
~~~

The [first checker](verify.cpp) regenerates the entire potential. Running
it without arguments checks the proof without writing a binary file.
The [second checker](audit.cpp) reads the potential and independently
checks the domain, all inequalities and minimality. It uses a different
enumeration of the edges and a table of signatures for long blocks.
Both programs enumerate 1,050,839,511 allowed edges. The last four
path counts are 54,249, 11,615, 965 and zero. See the
[main transcript](results.txt) and [audit transcript](audit.txt).

The regenerated potential also matched the file pot_139_288.bin from
[the versioned deposit](https://zenodo.org/records/25252985) byte for
byte. The deposit is not required to reproduce these checks.

OpenAI Codex (GPT-6) developed the argument and programs. A separate AI
agent wrote the second implementation and another reviewed the proof
and the bounds used by the code. This addendum has not been formally
verified in Lean or reviewed by the external referees of the original
submission.
