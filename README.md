# Rich lines from parallel arithmetic progressions

**aperezlillo · 31 December 2026 · [Erdős #669](https://erdosproblemaday.com/problem/669)**

[Proof](PROOF.md) · [Verifier](check.py) · [Reference output](expected.txt)

This is a **partial result**. For arbitrary point sets, the proof gives new bounds relative to the [tracker report](https://erdosproblemaday.com/report/669). For example, the normalized lower bound for four-point lines increases from $1/48$ to $1/28$, and the interval for five-point lines narrows from $[1/100,1/24]$ to $[1/56,3/80]$. The existence and values of the unrestricted limits for $k\ge4$ remain open here.

For $n$ points distributed in arithmetic progressions along $k$ distinct parallel lines, the maximum number of transversal lines is a quadratic function with a periodic correction from $n=2(k+1)A_k$ onward. Here $A_k$ is the smallest area of a convex lattice polygon with $2k$ vertices. For $k=4$ and $n\ge42$, the exact maximum is $\lfloor n^2/28+1/2\rfloor$. The proof also gives the leading term in the column class for $k=o(\sqrt n)$ and a construction for every $n\ge k$.

[A. Vince, Theorem 18](https://doi.org/10.37236/12133) gives the corresponding fixed-direction grid bound for the coordinate and diagonal directions. Section 5 explains the connection. The four-column result here allows arbitrary abscissae and steps. The lower bounds do not use estimates on graph crossings. The unrestricted upper bounds use published crossing inequalities. A separate strengthening uses a preprint dated 28 December 2026.

## Reproduction

Use Python 3.10 or later and the standard library. Run from this directory without optimization flags.

```sh
python3 -I check.py > actual.txt && diff -u expected.txt actual.txt
```

The program performs these checks.

* It generates all smooth subdivisions of a unimodular cone by repeated insertion, for $4\le k\le11$, and tests the matrix identities and minimum areas. The first minimum is 7, for an octagon.
* For $4\le k\le7$, it computes every residue correction in (7) by integer and rational arithmetic. It fixes the two translation coordinates and eliminates the last coordinate using the sum. An exact $LDL^T$ decomposition of the positive form reduces the search to nested intervals of integers, visited in order of distance to the current center. The initial bound on the squared norm is $2k$, larger than the rounding bound in §4. Cyclic shifts and reversals of the diagonal entries of $M$ describe the same form up to permutation.
* It counts the lattice points satisfying the strips for every residue at the first period above the threshold. For selected cases it also reconstructs planar points, enumerates every pair and groups them by normalized integer line equations. This final count uses neither the polygon area nor Pick's formula. The same census tests four columns at every order 42 through 83 and 20 translated examples with four to seven columns.
* It checks the four-column construction up to 350 points, compares coefficients for $4\le k\le1000$ and rejects a deliberately duplicated point.

The output reports when taking the floor of the quadratic expression **without** its periodic correction would overcount. For example, the five-column computation loses one at residues 4 and 24 modulo 28. These experiments supplement the proof. They do not prove the extremal estimates for arbitrary point sets or validate the external crossing inequalities.

Codex developed the argument and wrote and ran the code. No independent human mathematical review is claimed.
