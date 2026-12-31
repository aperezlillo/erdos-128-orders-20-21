# Erdős #1085 · exact values past 6d−4

**aperezlillo · 31 December 2026**

[PROOF.md](PROOF.md) gives a partial result on the [unit-distance problem](https://erdosproblemaday.com/problem/1085). For every odd dimension d ≥ 21, subtract the following number from the number of unordered pairs to obtain the maximum number of pairs at distance one.

| Number of points | Minimum number of exceptions |
| --- | --- |
| 6d−3 | 27d−16 |
| 6d−2 through 7d−3 | 12n−45d+19 |
| 7d−3 through 8d−4, odd d ≥ 23 | 13n−52d+22 |
| 8d−4 through 9d−5, odd d ≥ 27 | 16n−76d+34 |
| 9d−5 through 10d−6, odd d ≥ 29 | 17n−85d+39 |
| 10d−5, odd d ≥ 29 | 85d−45 |
| 10d−4, odd d ≥ 31 | 85d−26 |
| 10d−4 through 11d−7, odd d ≥ 33 | 20n−115d+54 |

The same values hold for all odd d ≥ 3 on a sphere of radius 1/√2. The proof uses the prior [note of Angaisb_](https://github.com/Angais/erdos-lean/blob/f1356aa2a2509d75e9e70e586bbc0bf85c4fab8a/notes/1085/README.md), especially its line lower bounds (14), Lemma 4 and Theorem 4. We add a parity argument for three to five bases and two restrictions on cliques. A separate count of sparse supports improves the dimension thresholds. The three-dimensional block starts with eight directions and finishes with thirteen. It saves three exceptions at n = 6d−2 compared with the spare-axis spherical construction. Section 11 also bounds the answer to within two pairs through 12d−10, for odd d ≥ 35 or on the specified sphere for odd d ≥ 3.

Run with Python 3.10 or later using the standard library from this directory.

~~~sh
python3 -IBS check.py > actual.txt
diff -u expected.txt actual.txt
~~~

The verifier tests the arithmetic in the slope bounds, all matchings on the vertices of each odd support cycle of length 3 through 13 measured in columns, and explicit normalized constructions for every stated exact cardinality and the subsequent interval in every odd dimension from 3 to 101. Below each listed dimension threshold only spherical optimality is claimed for that interval, except for any endpoint already covered by an earlier interval. The dot products are exact integers before normalization. The tests cover the lower constructions and finite instances of the combinatorial argument. They do not prove the universal upper bound, reconstruct the earlier Lean project or establish priority.

OpenAI Codex wrote the argument and code under user direction. No formal certification or human mathematical review of this extension is claimed.
