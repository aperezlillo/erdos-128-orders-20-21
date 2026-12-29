# Erdős #614 · Structural stability and labelled counts

**aperezlillo · 29 December 2026**

[PROOF.md](PROOF.md) is a self-contained partial result. For k ≥ 500 and 1 ≤ q = n−k−1 < ceil(3k/2)−1 we propose a description of **every** feasible complement with at least binom(k+1,2)+q−k/2 edges. We use it to count the labelled minimizers in both bands. The problem for general n,k remains open.

## Prior work and limitations

- [Problem statement and submissions](https://erdosproblemaday.com/problem/614), [community catalogue](https://github.com/teorth/erdosproblems/blob/9c09064096492e8d02dd03cc5cb7240816b99094/data/problems.yaml), [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/2f51450d7bfe7d2ba47bfe75ca6436bc1f14fd51/FormalConjectures/ErdosProblems/614.lean). The original problem is attributed to Faudree, Rousseau and Schelp. The [tracker survey](https://erdosproblemaday.com/day/614-induced-min-degree-turan) describes the complement reduction of Tang and Ma and the earlier near-diagonal results.
- [Ivaj's reviewed result](https://erdosproblemaday.com/submission/49pmyv) and [proof](https://github.com/Ivaj1/erdos-614-lean/blob/932e66ef5acabbbb334d65db8c882f3eb92f4117/PROOF.md) give the values through n=2k+1 and strict improvement over the first formula afterwards. [JaviDev](https://erdosproblemaday.com/submission/ztyj4j) gives related constructions and finite results.
- [Ovul's tables and prior-work survey](https://github.com/tunaovul/erdos614-certified-values/blob/f9ce18b7a65b09dfc3e0f7888fcddf9df623ad56/THRESHOLDS.md) explicitly claim **both numerical bands here** (Theorems A and B), and much more. Theorem D gives related stability under minimum-degree assumptions. Section 3.14 discusses clique contraction, cycle restrictions and work of Koch. These ingredients have precedents. We use a high minimum-degree core, short-cycle augmentation and a proof of the average-degree girth bound by counting non-returning walks. The counts then use classical weighted Cayley–Prüfer enumeration.
- We did not find the full near-optimal classification and resulting labelled counts in the material checked. The search was not exhaustive. In particular we did not independently verify every preprint discussed by Ovul or establish priority. No claim is made to a new extremal value.

## Reproduce

Python 3.10+ without dependencies. The analytic proof does not use this program.

```sh
python3 check.py
python3 check.py 500 1
```

With arguments k q the program prints the **total** count on a fixed set of n = k+1+q labels, allowing W to vary. Without arguments it compares the formula per fixed clique with direct enumeration of simple contractions of the target edge count, grouped by clique permutations to check every possible expansion. It uses no cycle or connectivity filter. Tests at small k are auxiliary consistency checks on the counting step only. They assume a fixed clique and simple contraction and lie outside the theorem's k range. They cannot establish structural stability.

OpenAI Codex wrote the proof and code and ran the checks under user direction. No human mathematical review is asserted.
