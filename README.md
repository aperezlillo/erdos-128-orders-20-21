# Erdős #1011 · Six colours from order 204

**Priority correction · 31 December 2026.** The range 204–371 was already covered by [Bennet Luis Koch, Theorem 1, 12 December](https://zenodo.org/records/25136618/files/Koch-1011.pdf), which gives the formula from order 170. See also [the 27 December revision](https://zenodo.org/records/25685165/files/Koch-1011.pdf) and [the comparison by Davis and Codex](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/erdos-1011/PRIOR.md). We missed this in our initial comparison to the bound 372. The separate contribution here is a reproducible argument that forces up to seven witnesses from disjoint colouring clauses into a maximum matching, resulting in a correction at most 60 in the 13-deletion case. We make no priority claim for the method. The proof still uses the earlier Davis–Codex computation for 12 deletions. Thanks to the [external review](https://erdosproblemaday.com/submission/wpjz1g) for identifying the overlap.

**aperezlillo · 29 December 2026 · Partial result**

[Proof](PROOF.md) · [C++17 check](check.cpp) · [Problem](https://erdosproblemaday.com/problem/1011) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1011.lean) · [Community data](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)

For every n ≥ 204, the least edge count forcing a triangle in an n-vertex graph of chromatic number at least six is ⌊n²/4⌋ − 6n + 1. We build on the [six-colour argument of Cinna Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-1011/constant/). The new calculation concerns the correction for a minimum deletion of 13 vertices. It keeps selected missing edges in the matching estimate and forces some witnesses for four-colourings into a maximum matching. No sharp transition or general formula for all parameters is claimed.

## Reproduction

From this directory with GCC and the standard library, run

```sh
g++ -std=c++17 -O3 -Wall -Wextra check.cpp -o check
./check
```

Expected output

```text
saturated: 392
non-3-colourable: 1110, alpha <= 7: 1110, passed to search: 332, nodes: 73156
certified c <= 60
```

No external input, solver, network access or paid API is needed for this calculation. A failed search is inconclusive and exits with an error. For the prior construction and 12-vertex upper bound see [the separate replay instructions in Section 6](https://itsdavis.com/solved-conjectures/results/erdos-1011/constant/) and [source files](https://github.com/1337isnot1337/solved-conjectures/tree/637f47213c851b3f60b991c45fe7f9d400f49edd/results/erdos-1011). The proof relies on these prior results. We also replayed classify.py, construction.py and upper.cpp (both with and without symmetry) at the linked revision. The new checker does not certify those external inputs.

OpenAI Codex agents under the direction of aperezlillo developed the extension, wrote the proof and code and ran checks. No human peer review, formal verification or priority determination is claimed.
