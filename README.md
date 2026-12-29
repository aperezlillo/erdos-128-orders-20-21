# Repeated distances in planar four-sets from lattices

**aperezlillo · 29 December 2026 · Partial result on Erdős #1087**

The [tracker](https://erdosproblemaday.com/problem/1087), [community database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) and [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1087.lean) concern the maximum number of unordered four-element subsets of an arbitrary planar set of size $n$ whose six distances include a repetition.

[PROOF.md](PROOF.md) determines the coefficient of $n^3\log n$ with remainder $O_{L,K}(n^3)$ for the full intersection of any fixed planar lattice $L$ with dilates of any fixed convex body $K$. Up to similarity of the lattice, only a triangular lattice in a disk attains the largest coefficient in this family, $0.508522414828\ldots$. By padding, the same coefficient gives a lower bound with cubic error for the unrestricted maximum. The proof treats adjacent and disjoint equal-length edges separately and controls multiple witnesses. The error is pointwise in the fixed lattice and body. There is no claim of uniformity for varying lattice shapes or varying windows, or of optimality over arbitrary point sets.

## Context and scope of the contribution

* Erdős and Purdy, [Some extremal problems in geometry](https://users.renyi.hu/~p_erdos/1971-20.pdf), §4 (1971), introduced the problem. The order $n^3\log n$ as a lower bound from grids is classical.
* Despite the database's open label, Howe, Huffman, Kohlmeyer and Kruer [report a Lean proof of the planar exponent](https://github.com/Ghuffy1/erdos-1087) and identify the logarithmic factor as unresolved. We have not independently built their project. See also the tracker's [earlier upper bound by Wan](https://erdosproblemaday.com/submission/uhearb) and [Seijo's 28 December contribution in dimensions at least three](https://erdosproblemaday.com/submission/ofhqn0). Our question concerns the finer planar asymptotic within a specified family.
* Lu and Meng, [Asymptotic estimate on the distance energy of lattices](https://doi.org/10.55016/ojs/cdm.v20i2.76744) (2025), especially Theorem 5.4 and the appendix, already establish hexagonal optimality for **mean** second distance energy and treat the true second energy of the square lattice in a disk. Their arithmetic optimization is a close precedent. Section 7 explains a different coefficient for their square-lattice disk statistic and gives a separate derivation. Wu, [Counting the number of isosceles triangles in rectangular regular grids](https://arxiv.org/abs/1605.00180) (2017), studies rectangular grid recurrences.
* We use the [Brascamp–Lieb–Luttinger rearrangement theorem](https://doi.org/10.1016/0022-1236(74)90013-5) (1974), including its three-factor case. For uniqueness we use [Burchard's equality theorem](https://www.math.utoronto.ca/almut/preprints/riesz.pdf).

The proposed contribution is a common rotation count that handles the two actual finite-window statistics simultaneously, giving the leading term for distinct four-sets and optimizing both lattice and window. We did not find this joint statement in the surveyed sources. This search does not certify priority.

## Reproduction and limits

Run `python3 check.py` with Python 3.9 or later and assertions enabled. No packages, network access or paid APIs are required. The script compares the arithmetic means against exhaustive residue counts for 68 forms, verifies 2,802 rotation indices by counting images of matrices modulo the norm, and checks witness multiplicities by exhaustive four-set enumeration for two small disks. The exact counts of degenerate subsets are 4,897 among 21 square-lattice points and 24,253 among 31 triangular-lattice points. It also checks the two disk integrals by midpoint quadrature. These finite checks cannot prove the asymptotic statement.

OpenAI Codex agents selected the problem, developed and wrote the argument and prepared the Python checks under human direction. No human mathematical review or formal verification of this note is claimed.
