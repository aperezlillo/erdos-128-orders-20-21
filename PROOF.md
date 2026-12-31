# Rainbow embeddings with three spare colours and with one

**aperezlillo · 31 December 2026 · two partial results for [Erdős #811](https://erdosproblemaday.com/problem/811)**

Let $n=mt+1$. The edges of the complete graph are coloured so that every vertex has $t$ neighbours of each of the $m$ colours. Which graphs with $m$ edges must occur with every edge a different colour, for sufficiently large $t$? Here density means the number of labelled embeddings divided by $n^{v}$ for a graph on $v$ vertices, at fixed $m$.

### [I. Three spare colours without an exceptionally long path](chain/PROOF.md)

For $m\ge65536$ and $t\ge8m^3$, we get positive density for a core with at most $m-3$ edges, at most $\sqrt m/8$ ears of lengths 1 or 2, and at most $m/10$ edges in ears of lengths 3 to $12\lceil\log_2 m\rceil+5$. Here the ears are the paths between branch vertices with only degree-two interior vertices, including closed returns and isolated cycle components. The proof supplies an explicit density constant. It removes the additional long-path condition from the three-spare-colour case of [Daniel Seijo's theorem](https://erdosproblemaday.com/submission/6ft9bi). For example it covers a growing number of cycles of comparable logarithmic length, disjoint or sharing a single vertex. The proof uses a joint walk distribution with swaps between paths. It applies to every balanced colouring in its range.

### [II. One spare colour under a spectral condition](cycle/PROOF.md)

For each $m\ge5$, a rainbow cycle of length $m-1$ has positive density under small-commutator conditions on a bounded-dimensional spectral space. For even $m$ the commutators of two-step products alone suffice there. For odd $m$ an apparent scalar equality obstruction is ruled out by multiplying approximate sign eigenfunctions on the vertices. The second proof is independent of the first and gives no explicit commutator tolerance.

The [previous submission](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/12f64d20fc19ac4064315396621f1909c4598b93/PROOF.md) proves existence of individual shorter rainbow cycles with at least two spare colours. It does not settle either of the questions above. The general classification remains open. Both notes give mathematical proofs with supplementary finite checks.

OpenAI Codex wrote the proofs and code and ran checks under user direction. Separate Codex agents reviewed the arguments. There is no claim of formal certification, human mathematical review or priority.
