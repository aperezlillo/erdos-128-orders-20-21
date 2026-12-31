# Erdős #1011 · The six-colour threshold from 158 vertices

**aperezlillo · 31 December 2026 · Partial result**

[Proof](PROOF.md) · [Research record](RESEARCH.md) · [C++ checker](check.cpp) · [Problem](https://erdosproblemaday.com/problem/1011)

For every n ≥ 158 we obtain the least number of edges forcing a triangle in a graph on n vertices requiring at least six colours. It is ⌊n²/4⌋ − 6n + 1. This covers the twelve orders from 158 through 169 beyond the range attributed to Bennet Luis Koch. The optimal cutoff and the general problem are left open. We rely on prior work for the construction, the minimum number of deletions and the finite calculation with twelve deletions.

## Reproduction

From this directory use a POSIX shell, g++ with C++17 and diff. Allow several minutes. No network, external solver, account or paid API is needed to run the new calculation.

~~~sh
sh reproduce.sh
~~~

This builds the same source twice with ORDER set to 13 and 14. ORDER is the size of the deletion set, not the order of the whole graph. The mathematical bounds are integers. Exit status zero requires all cases to close. The script compares the two summaries with [expected.txt](expected.txt) after running both computations. It does not feed the expected output to the search. A limit hit without a successful alternative is inconclusive.

For a separate check on enumeration, run

~~~sh
sh audit/reproduce.sh
~~~

The script instruments the generator to export each saturated level and the complete lists before any bound is applied. [closure.cpp](audit/closure.cpp) checks the families using a different isomorphism search and an independent three-colourability test by deleting an independent set and testing bipartiteness. It verifies validity, uniqueness up to isomorphism, closure of saturated levels under the extension rule, inclusion of all non-three-colourable saturated graphs and closure under valid edge deletions. The final counts of retained single-edge deletions are 7012 and 727269. This audit concerns the graph lists. It does not repeat the score calculation.

Two optional consistency checks are available.

* With Python 3.10 or later, `python3 -I -B audit/margins.py` checks the numerical transitions through order 100000 and enumerates all simple graphs on six labelled vertices for the exceptional case in Section 3.
* `sh audit/frontier.sh` demonstrates a remaining obstruction at target 36. See [the record](RESEARCH.md) for the graph and the interpretation of this test.

The earlier 12-vertex input has its own [reproduction instructions in Section 6](https://itsdavis.com/solved-conjectures/results/erdos-1011/constant/) and [source files](https://github.com/1337isnot1337/solved-conjectures/tree/637f47213c851b3f60b991c45fe7f9d400f49edd/results/erdos-1011). See [the record](RESEARCH.md) for what we reran.

OpenAI Codex developed the argument, prepared the text and code and ran checks under the direction of aperezlillo. A separate Codex agent reviewed the argument and code. No independent human review, formal verification or priority determination is claimed.
