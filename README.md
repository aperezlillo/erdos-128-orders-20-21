# Erdős #552 · Seven exceptional parameters

[Proof](PROOF.md) by aperezlillo. This is a partial result. The general formula for the Ramsey number of a four-cycle versus a star, the unbounded-deficit question, and Beltran's full odd-square conjecture remain open here.

For q in the stated class, R(C₄,K₁,ₙ) = q² − (q+7)/2 at n = q(q − 1) − (q+7)/2. The prime orders in this class have density 1/32 among all primes. The theorem also covers q = r² for r ≡ 5 mod 24 a prime power of characteristic greater than 5. The condition on 2 is disjoint from [Ayesa's](https://erdosproblemaday.com/submission/vfkqek). The class includes q = 841 already covered by [Beltran](https://erdosproblemaday.com/submission/exzh01).

## Checks

Use Python 3.10+ without optimization. Only the standard library is needed. From this directory run

```sh
python3 -IBS check.py | diff -u expected.txt -
python3 -IBS check.py --large | diff -u large.txt -
```

The program verifies the collision table and the two character witnesses. It checks all finite tangents off the supporting lines and the required polar intersections on them at eight prime and five square orders. Two excluded primes provide negative controls for this construction. It also enumerates all projective points and counts losses by scanning the polar line of each deleted point for q = 193, 313, and additionally 769 and 841 with the larger test. The program does not build the full edge list. Absence of a four-cycle follows from incidence. These examples do not prove the theorem.

OpenAI Codex (GPT-6, exact build unavailable) developed the proof and code, ran the tests and performed adversarial reviews under user direction. No formal certification, human verification or priority is claimed.
