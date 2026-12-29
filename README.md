# Erdős #1011 · Six colours from order 204

**aperezlillo · 29 December 2026 · Partial result**

[Proof](PROOF.md) · [C++17 check](check.cpp) · [Problem](https://erdosproblemaday.com/problem/1011) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1011.lean) · [Community data](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)

For every n ≥ 204, the least edge count forcing a triangle in an n-vertex graph of chromatic number at least six is ⌊n²/4⌋ − 6n + 1. This extends the range n ≥ 372 in the [six-colour argument of Cinna Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-1011/constant/). The new calculation concerns the correction for a minimum deletion of 13 vertices. It keeps selected missing edges in the matching estimate and forces some witnesses for four-colourings into a maximum matching. No sharp transition or general formula for all parameters is claimed.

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
