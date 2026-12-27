# Erdős Problem #336: least-order variant

**Result.** Let g(r) be the largest finite exact order of an additive basis whose order is
*exactly* r. This is the function Erdős and Graham defined in *On bases with an exact order*
(Acta Arith. 1980). We prove, unconditionally,

    g(d) ≥ ⌈(d+2)²/3⌉ − 2   for every d ≥ 3,   so   liminf g(r)/r² ≥ 1/3.

The example is B = {n ≥ 1 : n ≡ 1 or s (mod N)}, with explicit N and s for each residue of d
mod 3. The proof is in [proof.md](proof.md).

## Prior work found after publication (27 December 2026)

**This result is not new as a value.** A preprint by the author of
[nik190799/math-proofs](https://github.com/nik190799/math-proofs/tree/main/erdos-336)
(Zenodo, [doi:10.5281/zenodo.25250461](https://doi.org/10.5281/zenodo.25250461), 15 December 2026)
claims h(r) = ⌊r(r+4)/3⌋ for every r ≥ 2. Its proof is computer-assisted and has not been
peer reviewed. Its Proposition 2.4 deduces g(r) = h(r) from the fact that h(r) is strictly
increasing. Our bound ⌈(d+2)²/3⌉ − 2 equals ⌊d(d+4)/3⌋, so it is exactly that value.

What this note adds is narrow: a short, computer-free and unconditional proof that Plagne's
two-residue examples have order exactly d. The deduction in the preprint needs the upper bound
for h(r−1), which is the computer-assisted part.

Other notes:

- The erdosproblems.com wording of #336 uses h(r) (order *at most* r). Our statement concerns
  g(r), Erdős and Graham's original function (order *exactly* r).
- C. Snyder's Lean proof (July 2026, not refereed) gives h(r) ≤ r²/3 + O(r). With it, our bound
  gives lim g(r)/r² = 1/3.
- We did not read Grekos (1988).

## Code

These scripts are numerical checks. The proof does not depend on them.

- `code/ver.c`: breadth-first search confirming, for 1 ≤ u ≤ 300 (d ≤ 902), that the three
  families have order exactly 3u, 3u+1 and 3u+2, and that gcd(s−1, N) = 1.
  Build and run with `gcc -O2 code/ver.c -o ver && ./ver`.
- `code/dl.c`: for d ≤ 40, the largest N admitting an example with two residues.
  Run with `./dl 40`.
- `code/lshape.py`: recovers the L-shaped tile parameters (l, h, c) used in the proof.

## How AI was used

The problem was chosen, and the construction, proof and code were written, by Claude (Anthropic,
Claude Opus 5.5). A separate Claude instance did an adversarial review without being told the
verdict. It found no fatal error, and its objections are fixed in this version. A human
(Leandro Narosky) directed the work and published it.

Contact: Leandro Narosky, services@narosky.com
