# Research notes · 31 December 2026

## Question and sources

[Erdős Problem a Day](https://erdosproblemaday.com/problem/503), [the community data](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) and [the Lean question](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/503.lean) ask for the greatest size of an isosceles set in every Euclidean dimension. Every triple must have two equal distances. Equilateral triples and equally spaced collinear triples are allowed. The answer in dimension 35 is the target of this partial result.

* [Lee and Yu](https://arxiv.org/html/2612.35306v1) give the binary rank comparison and a divisibility obstruction at equality. Their bound for the class considered here permits $B_d+2$ points when $d\equiv3\pmod8$, with $B_d=d(d+1)/2$.
* [Javi Lopez](https://erdosproblemaday.com/submission/eunven) uses a half-weight quadratic refinement and a sum of signs for a different odd residue class. See [the manuscript](https://github.com/Javilop/erdos-503-isosceles/blob/285cd1213bbd1e37275da950b72650414719cc3d/paper.tex). [OpenAI Codex and Cinna Davis](https://itsdavis.com/solved-conjectures/results/erdos-503-isosceles/proof/) use third moments and an integral pointwise lift in even dimensions. Their [review](https://itsdavis.com/solved-conjectures/results/erdos-503-isosceles/review/) also discusses earlier odd-dimensional work by Kevin Russell. We reviewed the accessible sources and did not verify every internal draft linked from that review.
* [Juan Beltran](https://erdosproblemaday.com/submission/92zjhg) identifies the gaps of one point in dimensions 27, 35 and 43. The ratio reduction in the proof follows these existing arguments. [Daniel Seijo](https://erdosproblemaday.com/submission/yz1xdb) treats large dimensions via a different moment bound.
* [Yi, Corollary 1.5](https://arxiv.org/pdf/2611.05421), [Bu et al., Theorem 1.1 and Proposition 4.1](https://arxiv.org/pdf/2610.40367v1), and the [Larman–Rogers–Seidel theorem](https://doi.org/10.1112/blms/9.3.261) give the reduction and relevant distance bounds. We use Yi and Lee–Yu as external inputs. We include the elementary ratio and rank arguments needed in dimension 35. The papers by Yi, Bu et al. and Lee–Yu are recent preprints.

The bounded literature and tracker search did not identify this particular exclusion in dimension 35. This is not a priority claim.

## Obstruction and next steps

The sign argument alone leaves an undetermined half-weight bit in the radical case. Forcing that bit from the integral lift requires using repeated indices in the symmetric third moment. The basis in §1 must be chosen so the off-diagonal block of the Gram matrix vanishes modulo four. Without this normalization, the intermediate matrix in (6) has additional terms.

For $d=27,43$ the two sign computations agree. The proof therefore gives no improvement in those dimensions. A further possibility is to lift the radical word $z$ itself one bit higher in (2), keeping the terms involving $\binom{r_i}{2}$ and comparing their second moments. This step is speculative. For larger dimensions more distance ratios survive the classical bound, so even a refinement for all $d\equiv3\pmod8$ would leave the general question open.

## Other candidates examined

* [#217](https://erdosproblemaday.com/problem/217) has a recent [nine-point exclusion by Wang](https://arxiv.org/abs/2611.03688). The prescribed multiplicities do not persist under deletion, making extension to all larger orders a separate problem.
* [#959](https://erdosproblemaday.com/problem/959) has [an unverified comparison with the unit-distance maximum](https://erdosproblemaday.com/submission/j9xpte). A constant-factor estimate would require new control over many nearly equal distance scales.
* [#653](https://erdosproblemaday.com/problem/653) already lists a verified solution. The separate [#502](https://erdosproblemaday.com/problem/502) has a different scope and status. This work makes no claim to a general solution of either.
