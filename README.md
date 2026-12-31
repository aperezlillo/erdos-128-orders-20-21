# Four arbitrary parallel supports

**aperezlillo · 31 December 2026 · [Erdős #669](https://erdosproblemaday.com/problem/669)**

[Main argument](PROOF.md) · [Binary refinement](INTEGRAL.md) · [Checks](check.py) · [Expected output](expected.txt)

For four parallel lines supporting an arbitrary set of $n$ points, the number of transversals through four selected points is at most $(2-\sqrt2)n^2/16+5$. Including the support lines themselves adds at most four. The arithmetic example in the [companion note](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/2ac4cfaf08f3590d2b0a49de7214a24101c850cb/PROOF.md) gives $\lfloor n^2/28+1/2\rfloor$ transversals for $n\ge42$. The leading constants differ by about 2.51%.

The main argument gives a sharp asymptotic coefficient for a fractional relaxation on a rectangular array. The supplement uses the two longest-path ranks on that array to show that binary entries cannot attain the fractional coefficient asymptotically. The strict improvement has no numerical size estimate here. Neither statement determines the limiting maximum for four arbitrary parallel supports or for unrestricted point sets.

Use Python 3.10 or later, standard library only.

```sh
python3 -I check.py > actual.txt && diff -u expected.txt actual.txt
```

The program numerically evaluates the monotone functions on 772 rectangles, testing monotonicity at vertices, total oscillation and cumulative shortfall in covering cells. Those checks use floating point. Separately it uses integer arithmetic on 500 geometric examples with arbitrary gaps, tests the local binary determinant identities exactly and checks the fractional construction. It does not certify the limiting or compactness arguments. The mathematical proofs are independent of these calculations.

Codex developed the proofs and wrote and ran the code. No independent human mathematical review is claimed.
