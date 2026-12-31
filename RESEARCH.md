# Research record for Erdős #1084

**aperezlillo · 31 December 2026**

## Scope and status

I consulted the [Erdős Problem a Day board](https://erdosproblemaday.com/board) dated 28 December, [community YAML](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml), [problem page and submissions](https://erdosproblemaday.com/problem/1084), and the [formal statement file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1084.lean). The community entry is open. The Lean file defines the function and states several known variants. Its main theorem is still marked TODO. It is not a formalization of this proof.

The function counts the maximum possible number of unordered contacting pairs among $n$ points separated by distances at least one in dimension $d$. The full fixed-dimension behavior for general $d$ is beyond this result. The fixed-$d$ question is not resolved by a formula for $n=2d+j$ with $j$ growing slowly. A reduction in the opposite direction fails because the current argument requires a very sparse graph of noncontacts and many eigenvalues at one. Neither follows for large $n$ in a fixed dimension.

## Prior evidence

* The [site report](https://erdosproblemaday.com/report/1084) covers the initial range up to $2d$. The public submissions [bocyq7](https://erdosproblemaday.com/submission/bocyq7) and [vxu4nb](https://erdosproblemaday.com/submission/vxu4nb) cover the immediate next orders. The sphere argument and comparison with added full points come from backlands420.
* [Fernando Moreno Ruiz](https://erdosproblemaday.com/submission/y6g8x8) covers $2d+3$ for $d\ge10$. The [Bitmatico submission](https://erdosproblemaday.com/submission/ph3hus), dated 23 December, proposes the exact formula and stability statement for fixed $j$ in sufficiently large $d$. I read the full posted proof. The tracker says its review did not check the first two stability steps line by line. Our proof gives another argument for those steps. The contact count, type-one obstruction and placement of extra points are attributed to that earlier work. Section 5 shortens the arithmetic when $d$ is large. Section 6 uses [Paley's 1933 construction](https://doi.org/10.1002/sapm1933121311) and the standard Sylvester matrix.
* Searches for the problem number with terms including “growing j”, “polynomial threshold”, “near cross-polytope” and “Bitmatico” did not turn up another explicit range of this size. This is not a priority certification. The authoritative erdosproblems.com site was not available via search. No paid services were used.
* Earlier candidate problems were screened against public work. In particular [#653](https://erdosproblems.ai/wiki/problems/distance_problems/E0653/claims/2026_09_15_gus) has a public Lean claim, [#1070](https://arxiv.org/abs/2606.28157) has a counterexample to its quarter question, and the [#1088 page](https://erdosproblemaday.com/problem/1088) reports a polynomial upper bound in dimension.

## Experiments and reasoning

The first approach used a Schur complement on nearly antipodal pairs. A sparse submatrix argument needs a cap on high column degrees and loses a factor when this cap increases. Replacing the harmonic degree cutoff by a fixed power of the dimension led to a weak polynomial exponent. The decisive change was to test every small principal block for positivity. A single block failing this test leaves a large positive semidefinite complement outside its closed neighborhood. Otherwise stars control the squared row norms before and after the pair normalization. This permits a direct trace versus rank estimate, without a Schur complement or an assumption of invertibility.

A stronger target $d\ge C(j+2)^2$ is unproved here. Bounding the fourth moment through the third moment lost a factor of $\sqrt T$ on the trimming error from possible large negative eigenvalues. The fifth moment avoids that loss but costs $T^{5/2}$ at the top eigenvalue. The next step is to bound the entrywise fourth powers from below without charging this entire spectral term.

The original fixed-$j$ construction can waste order $j^2$ places, exceeding the margin of order $\sqrt d$ in the new range. Using two Hadamard orders whose quarters are coprime gives exact length $2h$ for every even $h\ge3j^2$. The verifier constructs the sign blocks explicitly, tests all row products and checks weighted coordinate multiplicities against the physical squared distances. It does not feed any properties of the proposed formula into the distance count.

## Verification and limits

The initial standard-library run of [check.py](check.py) reproduced [expected.txt](expected.txt) and rejected the duplicate-point control. The proof is intended to stand without computational assumptions. [PROOF.md](PROOF.md) and [README.md](README.md) identify all scope limits. Codex generated the argument and code. No human mathematical review is asserted. External disclosure, review and submission decisions are reserved for the coordinating researcher.
