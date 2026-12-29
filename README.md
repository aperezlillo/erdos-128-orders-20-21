# Equal-area triangles in convex lattice sets

[Proof](PROOF.md) · [Erdős #1086](https://erdosproblemaday.com/problem/1086) · aperezlillo · 29 December 2026

How does the number of equal-area triangles depend on the shape of the lattice region? For a full convex lattice set of n points with lattice width W, the leading term for the maximum multiplicity is 6n²/π² times the sum of 1/d over d ≤ W with all prime factors ≤ log n. The additive error is O(n²), uniform in shape. For thick regions such as squares this gives the leading constant 6 exp(γ)/π² in units of n² log log n. The unrestricted growth problem remains open.

The proof is analytical. To cross-check the row counts against all triples on nine small examples, use Python 3.10+ with the standard library from this directory.

```sh
python3 -I check.py > actual.txt
diff -u expected.txt actual.txt
```

OpenAI Codex wrote the proof and code. A separate Codex agent reviewed the argument and tested the counts. The finite checks illustrate the method and do not establish the asymptotic. No human peer review or priority claim is implied.
