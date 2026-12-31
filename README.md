# Finite bounds for Erdős #1066

**aperezlillo · 31 December 2026 · partial result on [Erdős #1066](https://erdosproblemaday.com/problem/1066)**

- [Patch theorem](PROOF.md). A minimum of 6,402,338 sites for beating 69/221 within arbitrary cuts through whole blocks of Castro Puertas's 410-site packing. The proof gives the optimal leading boundary cost in this class and an upper bound valid at every order.
- [Limit approximation](LIMIT.md). Finite certificates of any prescribed additive precision in principle, with a bound on convergence at each order. No numerical evaluation of the limiting fraction.


## Reproduction

Use Python 3.10 or later with its standard library in this directory.

```sh
python3 -B check.py > actual.txt && diff -u expected.txt actual.txt
python3 -B geometry.py > actual-geometry.txt && diff -u geometry.txt actual-geometry.txt
```

The mathematical proof uses the packing and selection published by Castro Puertas. The checks are a separate reconstruction of those ingredients and of our bookkeeping. Neither program reads the saved outputs. Leave assertions enabled.

**Counting.** The site count is the sum of interior counts plus the number of applicable rows of Castro Puertas's Table 3. The checker counts each such row on the witness, without first using the perimeter formula. It also compares the run formulas with direct link counts on every one-cell selection and 2,000 deterministic samples across twelve cells, tests the candidate integer pairs by enumeration, and checks 100,000 parameter choices. The proof covers all finite choices.

**Geometry.** The second program reconstructs the six blocks, reflected or rotated as specified by Castro Puertas, from Tables 1–3. The marks are his Table 4. For each local augmented graph it branches on a vertex. Inclusion forbids its closed neighborhood, exclusion removes the vertex. At degree zero or one inclusion suffices, by exchanging its sole neighbor if necessary. The local maxima are 10, 10, 12, 12, 10 and 10.

The formal basis has generators $R^2=33$, $S^2=321$ and $I^2=-3$, with physical points $x+Iy=(x,\sqrt3\,y)$. The real basis $1,R,S,RS$ is independent since 33, 321 and their product are nonsquares. The exact comparisons use integers after scaling by 2808. A nonzero real element is enclosed by approximating each radical with its floor on a refining grid and bounding the error by the sum of absolute coefficients times the grid spacing. Enclosures eventually decide the sign.

After checking the 18 joins and their designated contacts the program tests all 756,245 pairs from the five shifts up to sign with both translation indices of absolute value at most one. These suffice by the bounds $|x|\le17$, $|y|\le8$, $U_x\ge22$, $|U_y|\le1$, $|V_x|\le4$, $V_y\le-14$ checked in the code. For a larger first index dominating the second the horizontal gap is at least $2(22-4)-34=2$. For a larger second index dominating the first the gap in the unscaled vertical coordinate is at least $2(14-1)-16=10$. No overlap or marked contact occurred.

OpenAI Codex (GPT-6, exact build unavailable) wrote the proof and code and ran checks. Additional Codex agents conducted adversarial reviews. The user directed the project. No claim of human mathematical review or priority.
