# A gap versus denominator bound for Erdős #287

[Proof](PROOF.md) and [research notes](RESEARCH.md). The implication uses the specific sieve moment estimates in Peng's December 2026 preprint. The open finite range is outside its scope. The constant exponent in the asymptotic is too large for a practical estimate.

Run in this directory with Python 3.10 or later using only the standard library.

```sh
python3 -I -B check.py > actual.txt
diff -u expected.txt actual.txt
```

The checks cover the rational margin, the fourth-moment product rule on 5,005 residues, and the marking argument with a two-form example at M = 100,000. The sum test holds both ends fixed and varies the ten sites of five pairs with all other sites absent. It counts just those pairs and their ten marks, including states where all the cost falls on gaps or on primes. The larger toy sample also has collisions between prime marks. Two negative controls deliberately break independence or the weight cap. These finite checks cannot test Peng's analytic input or the asymptotic theorem.

Signed **aperezlillo**. OpenAI Codex wrote the argument and controls. No human mathematical review or formal verification of this extension is claimed.
