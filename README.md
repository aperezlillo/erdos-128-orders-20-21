# Which intersection patterns are forced by low size multiplicity?

**aperezlillo · 29 December 2026 · Partial result on Erdős #734**

[Proof](PROOF.md) · [Finite checks](check.py) · [Tracker](https://erdosproblemaday.com/problem/734) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/734.lean) · [Community database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)

If a proper pairwise balanced design on n points has at most C√n blocks of any one size, then it must realize every graph up to a constant times log n as an induced intersection graph. The blocks in the realization have distinct sizes and no point belongs to three of them. A counting argument gives a matching upper order. More quantitatively, excluding any one graph on h ≥ 2 vertices with these extra requirements forces size multiplicity at least a constant times n raised to the power 1/2 + 1/(2h−1), for fixed h. The proof includes a version allowing overlapping lists of choices.

The open existence problem remains. The [weighted incidence lower bound](https://erdosproblemaday.com/submission/56ghf6) and [related work](https://github.com/llopez-s/erdos-734-incidence-bounds) motivate the first estimates. The proposed contribution is a different constraint on the intersection graph, with a quantitative cost for omitting an induced pattern. The available literature search does not establish priority.

## Reproduce

Run `python3 -I check.py` with Python 3.10 or later, standard library only, assertions enabled. Expected counts follow.

| Points | Labelled proper designs | Nonempty list tests |
|---|---:|---:|
| 3 | 1 | 7 |
| 4 | 5 | 127 |
| 5 | 31 | 4,688 |
| 6 | 352 | 503,211 |

The program covers the first remaining pair at each step. This enumerates each design once since its block covering that pair is unique. It checks the degree-prefix counting bounds and tests the centered adjacency norm inequality on every nonempty indicator vector at each distinct point-degree cutoff, keeping all blocks avoiding higher degrees and using the actual maximum surviving size in the bound. The last example restricts an affine plane of order 11 to 61 points. All 64 labelled graphs on four vertices occur among its 132 blocks with the two extra properties.

The numerical tests illustrate parts of the argument. They cannot establish its asymptotic claims. The example is a finite illustration, with no assertion of an infinite family satisfying the target multiplicity. OpenAI Codex agents developed the argument and code under human direction. An independent agent checked the proof and contributed the improved exponent. No formal verification or human mathematical review is claimed.
