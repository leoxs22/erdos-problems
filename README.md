# Erdős problems

Results on open problems of Paul Erdős, one folder per problem number. Each folder has its own README with the exact statement, what is proved and what is not, earlier work, and how to run the checks.

| Problem | Subject | Result | Status |
| --- | --- | --- | --- |
| [336](336/README.md) | Exact order of additive bases (Erdős and Graham), least-order variant | Computer-free proof of $g(d) \ge \lceil (d+2)^2/3 \rceil - 2$ for every $d \ge 3$; the same value was obtained earlier (Zenodo 10.5281/zenodo.25250461, computer-assisted) | Not new as a value; short independent proof of the lower bound |
| [357](357/README.md) | Distinct sums of consecutive terms | $f(n) \le (163/336)n+\lceil\sqrt{2n}\rceil+6$ for increasing sequences | [PARTIAL](https://erdosproblemaday.com/submission/guez22) · Weaker leading coefficient than [Sonny's 16/33](https://doi.org/10.5281/zenodo.25252984) |
| [528](528/README.md) | Self-avoiding walks on integer lattices | Seven upper bounds for dimensions 6–12, including $\mu(\mathbb{Z}^8)<14.919820$ | Partial · [Reviewed](https://erdosproblemaday.com/submission/kg4q64) |
| [811](811/README.md) | Rainbow subgraphs in balanced colourings | Positive density of seven-cycles and of a triangle and a square meeting at one vertex for every fixed $m\ge7$ | [PARTIAL](https://erdosproblemaday.com/submission/vxnnz3) · First reading and both finite checks passed, second reading pending |
| [838](838/README.md) | Minimum number of convex subsets of $N$ points in the plane (Erdős and Hammer) | $\limsup \log_2 f(N)/(\log_2 N)^2 < 0.4886$ | **Superseded, not new.** Weaker than two earlier results: $< 0.466$ ([Ibáñez Sánchez](https://zenodo.org/records/25490913), 21 December 2026) and $\le 0.45374$ ([wispiANt](https://github.com/wispiANt/lean-proofs/tree/main/erdos-hammer-838), 22 December 2026) |
| [839](839/README.md) | Sequences avoiding consecutive sums | Upper logarithmic density and lower natural density at most $0.6165015635$ | Partial · [Reviewed](https://erdosproblemaday.com/submission/rd24pq) |
| [901](901/README.md) | Property B for uniform hypergraphs | Lower bounds on $m(n)$ of 146, 302, 624, 1285, 2636 and 5395 for $n=7,\ldots,12$ | Partial · [Original and refined bounds reviewed](https://erdosproblemaday.com/submission/j55srr) · [Addendum](901/followup/README.md) |

The proofs, programs and texts were produced with AI; each folder says what was done by which model and how it was reviewed.

Author: Leandro Narosky (services@narosky.com)
