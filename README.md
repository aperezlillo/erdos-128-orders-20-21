# Erdős #167 · A local extension criterion for Tuza's conjecture

[Proof](PROOF.md) · [Finite verification](check.py) · 29 December 2026

**Partial result.** A state recurrence for edge partitions into cliques gives sufficient conditions on which edges can participate in external triangles. The two tables apply to graphs of unrestricted size. The second includes a quantitative saving. The Steiner triple system example (including affine spaces over the field of order three) and its quadratic saving also have a proof independent of the program.

## Reproduce

Run `python3 check.py` with Python 3.10 or later. No dependencies or network are needed. The exhaustive checks pass for the following counts of labelled exposure patterns.

| Clique | First table | Second table |
|---|---:|---:|
| K3 | 7 | — |
| K4 | 42 | 38 |
| K5 | 728 | 381 |
| K6 | 17,098 | 9,883 |

These are checks of bounded local states. The proof in arbitrary graph order comes from the extension lemma. There is no claim of Lean verification. A first approach of covering all exposed edges within each local budget already fails for a K4 with an exposed triangle. Even the extension test can fail on a fully exposed triangle block. The next question is whether nonuniform weights can handle additional exposure patterns.

## Scope and related work

- [Problem and recent submissions](https://erdosproblemaday.com/problem/167), [board](https://erdosproblemaday.com/board), [community database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml), [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/167.lean). The universal question is open in the consulted catalogue.
- [Puleo, Tuza's Conjecture for Graphs of Maximum Average Degree Less Than 7](https://arxiv.org/abs/1308.2211) uses reducible sets. Here the interactions between blocks persist during a greedy packing. In the example the minimum degree itself can be arbitrarily large.
- [Tuza's Conjecture for Line Graphs](https://aixiv.online/abs/2610.02209) also separates triangles internal and external to cliques, and uses an Euler-tour colouring in a root graph. The present test allows many cliques through a vertex. For at least three copies the example contains an induced claw at a line vertex, with one neighbor in each of three copies, so is outside the line graph class.
- The [December 28 tracker entries](https://erdosproblemaday.com/problem/167) discuss cographs and constructions from triangle-free graphs by disjoint unions and joins. The example is connected and contains triangles. Its complement is connected as all points in distinct copies are adjacent there and each line vertex has neighbors off the line. Thus it cannot come from that construction.
- [A third of the way from 3 to 2](https://arxiv.org/abs/2612.12882) concerns the general multiplicative bound. This note does not improve the general bound. No claim of exhaustive bibliographic coverage or priority is made.

Prepared using OpenAI Codex for research, mathematical argument, writing and computation under the project direction of aperezlillo. No human proof certification is claimed.
