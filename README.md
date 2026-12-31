# Erdős #503 · The isosceles maximum in dimension 35

**aperezlillo · 31 December 2026 · Partial result**

[Proof](PROOF.md) · [Problem and recent submissions](https://erdosproblemaday.com/problem/503) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/503.lean) · [Context and limitations](RESEARCH.md)

For a set in Euclidean space, require that at least two of the three distances in every triple coincide. In dimension 35 we obtain the exact maximum **631**. The previously available interval was 631 to 632. The construction of 631 points is known. The contribution here is the exclusion of 632.

The proof gives a general bound on two-distance sets. If the dimension is at least 19 and congruent to 3 modulo 16, and the squared distances are $2a,2b$ for positive integers $a,b$ with $ab\equiv2\pmod4$, the size is at most $d(d+1)/2+1$. The argument uses the one-dimensional radical of a binary lattice form, a cubic moment calculation modulo four and a sign comparison. The full maximum as a function of dimension remains unresolved here.

## Reproducing the checks

Use Python 3.10 or later, standard library only, from this directory.

```sh
python3 -I check.py > actual.txt
diff -u expected.txt actual.txt
```

The program checks 480 deterministic examples of the integral block calculations. It builds the proposed binary quotient in dimensions 11, 19, 27, 35 and 43 and eliminates pairs directly to compute its quadratic sum for the two possible bits. Finally it enumerates all pair distances of the 631-point construction scaled by 18. The proof does not depend on these tests. They do not establish that the proposed moment identities follow from the geometric hypotheses.

OpenAI Codex developed the argument, wrote the documents and code, and ran the checks. No independent human review, formal verification or priority determination is claimed. The external mathematical results used in the proof are taken as stated.
