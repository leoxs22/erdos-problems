# Erdős Problem #336: least-order variant

**Result.** Let g(r) be the largest finite exact order of an additive basis whose order is
*exactly* r. This is the function Erdős and Graham defined in *On bases with an exact order*
(Acta Arith. 1980). We prove, unconditionally,

    g(d) ≥ ⌈(d+2)²/3⌉ − 2   for every d ≥ 3,   so   liminf g(r)/r² ≥ 1/3.

The example is B = {n ≥ 1 : n ≡ 1 or s (mod N)}, with explicit N and s for each residue of d
mod 3. The proof is in [proof.md](proof.md).

## What this does and does not settle

- **This is a variant.** The erdosproblems.com wording of #336 uses h(r), the maximum over bases of
  order *at most* r. Our result concerns Erdős and Graham's original g(r), where the order must be
  exactly r. Since g(r) ≤ h(r), the periodic examples already known bound h(r) from below, but they
  do not bound g(r), because their order can be smaller than r.
- **The limit is conditional.** Combined with the upper bound h(r) ≤ r²/3 + O(r), our bound gives
  lim g(r)/r² = 1/3. That upper bound comes from C. Snyder's Lean 4 proof (posted as a proof claim
  on the erdosproblems.com forum, July 2026), which has not been refereed. Only the lower bound is
  proved here.
- **Novelty check.** Plagne (2004) states his examples for bases of order *at most* h. We could not
  read Grekos (1988). If Grekos already shows that the order is exactly r, this note is only a
  short self-contained proof of it.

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
