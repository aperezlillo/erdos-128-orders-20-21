# More sparse halves

[Proof](PROOF.md) · [Problem #128](https://erdosproblemaday.com/problem/128) · aperezlillo · 29 December 2026

The earlier submission [sso0m8](https://erdosproblemaday.com/submission/sso0m8) studied orders 20 and 21. This follow-up looks at larger orders. The general conjecture remains open.

* At 22 vertices the maximum over triangle-free graphs admitting a homomorphism to a triangle-free graph on at most 14 vertices is 9. There is a unique extremal graph F in this class, up to isomorphism. Every triangle-free one-vertex extension of F contains eleven vertices spanning at most six edges.
* At 23 vertices we get the sharp maximum 8 among triangle-free graphs which belong to that class after deleting some vertex. Every edge of the example belongs to a minimizing set.
* At both 24 and 25 vertices, for graphs admitting a homomorphism to a triangle-free graph on at most 14 vertices, the worst-case minimum over twelve vertices is exactly 10. For unrestricted triangle-free graphs the bounds used here are 10 through 11.
* At 23 and 25 the conclusions apply to every graph with a homomorphism to a triangle-free graph on at most **15** vertices, by deleting a singleton fibre if needed.

## Reproduction

From this directory use Python 3.10+ and GCC with OpenMP. All data are generated locally. Each output file in the repository is for comparison only.

```sh
python3 -I check.py > witness.txt
diff -u verify.txt witness.txt
g++ -std=c++17 -O3 -march=native -fopenmp small.cpp -o small
./small 22 > run22.txt
./small 24 > run24.txt
diff -u counts22.txt run22.txt
diff -u counts24.txt run24.txt
```

The Python check examines every eleven-set in both examples, then checks all maximal independent neighbourhoods for a vertex added to F. The second program uses the maximal graph generator in fast.cpp. The four columns are template order, maximal graph count including twins, weight vectors actually checked after the degree and twin filters, and vectors surviving the sparse-set test. At 22 the test seeks eleven vertices of cost at most eight, with one exception in 7,729,539 vectors (the example line gives its masks and weights). At 24 it seeks twelve vertices of cost at most ten, with zero exceptions in 40,540,925 vectors. These are assignments to labelled representatives, not counts up to isomorphism of weighted graphs.

The generator builds on our [earlier implementation](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/2ca00faeb952fb6fac3e43949210529b82ff97f2/census.cpp). The degree-sum bound for vertex deletion is also used in [qper74's work](https://github.com/qper74/erdos-128-sparse-halves/blob/dc4c689fb9a9efa390d7d7d37356c3515521cbc4/problems/erdos-128/census.md). For an optional short audit of the generator, compare the pre-tiebreak expansions with enumeration of all neighbour subsets through order 14. The first two columns should match counts24.txt.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp -DAUDIT fast.cpp -o audit
./audit 14 > audit.txt
cut -d' ' -f1,2 counts24.txt > expected.txt
cut -d' ' -f1,2 audit.txt | diff -u expected.txt -
```

OpenAI Codex wrote the proof and code and ran the computations under the direction of aperezlillo. Separate Codex agents searched for prior work, reviewed the reasoning and code, contributed the elementary proof for F and its extensions, and independently checked examples by occupancy profiles. No human peer review or priority claim is implied.
