# Erdős #188 · A density obstruction at length eight

**aperezlillo · 29 December 2026 · Partial result**

[Proof](PROOF.md) · [Integer verifier](check.py) · [Problem and submissions](https://erdosproblemaday.com/problem/188) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/188.lean) · [Community database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)

Erdős asks for the least k allowing a plane coloring without a red unit pair or a blue k-term unit-step arithmetic progression. For any coloring without red unit pairs and **any translation-invariant mean** on the plane, write p for its red fraction. Some algebraic unit direction has a fraction b of all-blue eight-term progression starts satisfying

**49p + 100b > 10.**

In particular, at p ≤ 1/5 some direction has b > 1/500. Avoidance at length eight requires p > 10/49 under every such mean. For measurable red sets the same necessary bound holds for lower density over large disks with arbitrary centers. The main statement requires no measurability of the coloring. The exact length remains undetermined here.

## A geometric consequence

[Disk theorem](DISKS.md) · [Auxiliary verifier](disks.py)

Every red set contained in open disks of radius 1/2 with centers separated by at least 2 admits a blue eight-term progression, even for an aperiodic packing. In this case the proof can use classical continuous Bochner theory. A hypothetical covering by these disks forces incompatible center densities via the strip estimate and an angular inequality around each center.

## Context and scope

- Hoff, Hu and Liu, [Euclidean Ramsey Theory for Lines and Finite Configurations](https://arxiv.org/abs/2611.14131), use an 18-point triangular strip and a spectral inequality for length seven. Their [method and related bounds](https://erdosproblems.ai/wiki/problems/discrete_geometry/E0188/claims/2026_11_10_hoff_hu_liu) are the starting point. See also the independent approaches of [Plasma AI](https://erdosproblems.ai/wiki/problems/discrete_geometry/E0188/claims/2026_10_29_plasma_ai) and [Henry Bass](https://erdosproblems.ai/wiki/problems/discrete_geometry/E0188/claims/2026_11_15_bass).
- We use the [rigidity theorem of OpenAI](https://github.com/openai/math/blob/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/spectral.tex) for the nonmeasurable case. It is an external theorem, not verified by our script.
- [Hu and Liu](https://github.com/pretzeledkoala/l2-lines) provide an avoiding construction at length 32. [Roa Hernández](https://erdosproblemaday.com/submission/t8j2v2) bounds the edits needed to avoid length 31 in that specific construction. The result here concerns all unit-distance-free red sets, regardless of periodicity.

The proposed contribution is a density tradeoff at length **eight**, proved by allowing all independent masks and charging the missed 8-point windows explicitly. A potential on the overlapping eight-column patterns handles stationarity. Four short-distance nonnegativity constraints strengthen the spectral estimate. The literature search found no matching inequality but does not establish priority. This does not improve the unrestricted numerical bounds on k.

## Verification

Run `python3 -I check.py` with assertions enabled, using standard Python 3 and no installed packages. The calculation uses integer arithmetic throughout. Expected output follows.

```text
local potential checked on 595 vertices and 1278 edges
scaled tail, second derivative numerator: 41356465223 63955994735627
grid max, residual numerator: 4885675864486298189873672630095933938892 40066591361797827580089841
verified
```

The first comparison checks all legal strip words. The remaining comparisons certify a continuum of spectral frequencies, using the Bessel differential equation, a residual energy estimate, a curvature bound between grid points and a separate tail argument. The tables of integers in check.py are the certificate. No numerical optimization, external data, network access or paid API is needed to verify them.

For the disk theorem also run `python3 -I disks.py`. This checks the sign of the Fourier transform on 37 intervals and the radial majorization on 2,210 intervals, with additional tests on the tails and both center-density bounds.

OpenAI Codex agents under the direction of aperezlillo developed the method for length eight, found coefficients with local linear programs and wrote the proof and integer checker. No human peer review or formal verification of this note is claimed.
