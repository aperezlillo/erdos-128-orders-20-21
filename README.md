# A uniform range for the contact number at 2d + j

**aperezlillo · 31 December 2026**

[Proof](PROOF.md) · [Problem #1084](https://erdosproblemaday.com/problem/1084) · [Earlier fixed-j result by Bitmatico](https://erdosproblemaday.com/submission/ph3hus)

For integers $j\ge4$ and $d\ge100[200(j+2)]^{5/2}$ the maximum number of contacts of $2d+j$ points in $\mathbb R^d$ at pairwise distances at least one is

$$2d^2+(j-2)d+\binom j2-\begin{cases}0&d=4m(m+1),\\j&\text{otherwise.}\end{cases}$$

The formula was previously proposed for fixed $j$ and sufficiently large $d$. This proof supplies an explicit range that permits growing $j$, using a local spectral bound and a normalized rank estimate. The construction combines Sylvester and Paley matrices to avoid losing coordinates to a remainder. The dimension threshold is conservative. For example, at $j=4$ the theorem first applies at $d=4,988,306,326$. The general problem, including the regime of fixed dimension and growing $n$, remains open.

## Reproduce the checks

Use Python 3.10 or later with the standard library, without the optimization flag. From this directory run

```sh
python3 check.py > actual.txt
diff -u expected.txt actual.txt
```

The program verifies 174,761 word lengths, builds orthogonal sign rows over the indicated finite fields and counts contacts in 54 examples inside the theorem's range. It also checks two smaller constructions and rejects a deliberately duplicated point. It works with integer coordinates after clearing denominators. A column with multiplicity $m$ represents $m$ separate coordinate axes. Their contributions to squared distances and contacts are counted with this multiplicity, so the dimension can be very large without allocating a dense array.

These checks test the constructions and some numerical inequalities. The proof of the upper bound is entirely mathematical. The examples below the threshold establish only lower bounds.

Codex developed the proof and wrote and ran the code. No independent human mathematical review is claimed.
