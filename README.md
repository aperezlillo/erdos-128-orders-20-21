# Erdős #128 · What happens at 20 and 21 vertices?

[Proof and method](PROOF.md) · [Problem](https://erdosproblemaday.com/problem/128) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/128.lean)

**Computer-assisted partial result by aperezlillo, 27 December 2026.** Among triangle-free graphs on 21 vertices, the largest possible minimum edge count induced by ten vertices is **6**. At 20 vertices the known value is **8**. We find just two extremal graphs up to isomorphism, the balanced expansions of the pentagon and the Petersen graph. Every uniform t-fold expansion of a triangle-free graph of order 21 admits a floor half costing at most **6t² + 4t floor(t/2)**, sharp for every positive integer t. We also obtain a deficit bound at order 20. The general conjecture is unresolved by this work.

## Reproduction

No downloads or libraries are required beyond Python 3.10+ and a C++17 compiler supporting GCC/Clang bit-count builtins. Run the following in this directory on a Unix-like system. A full audit may take several minutes. It explores the graph space from the singleton, without external graph files. The expected files are for comparison only.

```sh
sh reproduce.sh
```

For a quick check using the 33 stored representatives at order 20, run:

```sh
python3 -I check.py
python3 -I witness.py
c++ -O3 -std=c++17 extension.cpp -o extension
./extension < audit6.graphs
```

The quick check is conditional on completeness of the stored lists. Run the full generation for that part.

| File | Meaning |
| --- | --- |
| census.cpp | Generate and deduplicate eligible maximal triangle-free graphs. AUDIT adds direct checks of extensions, retained subsets and maximality. |
| audit6.txt, audit7.txt | Order and number of survivors for the two exclusion thresholds. |
| audit6.graphs, audit7.graphs | Final small layers from order 19 onward. Order followed by decimal adjacency masks, bit i for vertex i, starting at 0. |
| extension.cpp, extension.txt | Independently test every possible neighbourhood of the added vertex for every retained order-20 parent. Columns give parent index, ten-set minimum, count of nine-sets costing at most six, count of ten-sets costing seven, and neighbourhood count. |
| check.py, checks.txt | Quotient, edge count, minimum, minimizer count, set of positive edge frequencies and number of missing edges from their union. |
| witness.py, witness.txt | Number of ten-sets, minimum, minimizer count and minimum doubled cost when another vertex is selected at half weight in the order-21 example. |

The full census command takes the last order, subset size, cutoff and an optional argument requesting the graph dump. Each surviving graph has every subset of that size strictly above the cutoff. The tagged layers in the output end at the first zero. The generation strategy is related to maximal triangle-free expansion methods such as [Brinkmann, Goedgebeur and Schlage-Puchta](https://arxiv.org/abs/1208.0501). The sparse-set pruning idea was already used by [qper74](https://github.com/qper74/erdos-128-sparse-halves/blob/dc4c689fb9a9efa390d7d7d37356c3515521cbc4/problems/erdos-128/census.md). This implementation uses minimum-degree deletion, exact adjacency checks and its own isomorphism filter.

## Scope of review

OpenAI Codex (GPT-6 family, exact build unavailable) wrote the proof, code and documentation and ran the computations. Separate agent contexts checked literature and reviewed the algorithm and mathematical argument. One reviewer contributed the direct subset and extension audit. Another supplied the elementary half-mass argument. The account holder directed the project. No independent human verification, publication priority or Lean formalization is claimed.
