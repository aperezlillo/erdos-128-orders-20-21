# Cross-free perfect matchings and rainbow four-cycles

**aperezlillo · 29 December 2026 · Partial result on Erdős #810**

[Proof](PROOF.md) · [Finite examples](check.py) · [Problem](https://erdosproblemaday.com/problem/810) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/810.lean) · [Community database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)

## Context

Burr, Erdős, Graham and Sós asked about positive-density graphs with at most as many colors as vertices and every four-cycle rainbow. [Gyárfás, Sárközy and Wagner, Discrete Mathematics 349 (2026), 115005](https://doi.org/10.1016/j.disc.2026.115005) study a test case in which every color is a perfect matching of a bipartite graph. They give lower bounds of 2d−1 for even degree d and 2d+1 for odd degree d on the size of each part. Their equality restrictions involve symmetric designs. They also settle several small cases, including f(4) = 8 and f(6) ≥ 12.

Here the even-degree endpoint is excluded for all even d ≥ 4. In fact, in any symmetric design of the required parameters, any two cross-free perfect matchings intersect, even without requiring a decomposition of all the edges. The proof uses a skew-symmetric transform of the relative permutation and bounds each cycle length by a constant times the square root of the order per side. The density question remains open. The bound is linear and applies to the perfect-matching version. The finite construction reports on the tracker and the [typical Latin square results of Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-810-typical-latin/) concern different regimes.

## Finite checks

Run `python3 -I check.py` with Python 3.10 or later and assertions enabled. No packages are required. The program builds the quadratic-residue incidence graphs at five prime orders and checks the design parameters directly. It enumerates the cross-free perfect matchings by successive row assignments and checks every pair.

| Order per side | Degree | Cross-free perfect matchings | Pairs and relative cycle lengths |
|---|---:|---:|---|
| 3 | 2 | 2 | 1 pair with 3 |
| 7 | 4 | 8 | 28 pairs with 1, 3, 3 |
| 11 | 6 | 12 | 66 pairs with 1, 5, 5 |
| 19 | 10 | 1 | No distinct pair |
| 23 | 12 | 1 | No distinct pair |

Order three illustrates why the degree restriction matters. Orders seven and eleven show that a single common edge is possible. These examples do not classify the designs or establish the theorem. The proof is independent of the program.

OpenAI Codex agents developed and wrote the argument and code under the direction of aperezlillo. No human mathematical review, formal verification or priority claim is implied.
