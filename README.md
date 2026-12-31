# Erdős #1156 · Polynomial sets of chromatic numbers

**aperezlillo · 31 December 2026**

[Proof](PROOF.md) · [Problem](https://erdosproblemaday.com/problem/1156) · [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1156.lean)

For the chromatic number of a random graph $G(n,p)$, let $M_K(n)$ be the largest probability carried by any $K$ integers, with arbitrary gaps. For fixed $0<p<1$, $0\le c<1/2$ and $K_n\le n^{c+o(1)}$, put $u=2/\log(1/(1-p))$ and $p_*=1-e^{-2}$. The proof gives the following bounds.

| Edge probability | Upper bound on $\liminf M_{K_n}(n)$ | Threshold $t$ | $\Delta_t$ |
|---|---|---|---|
| $p\le p_*$ | $2c$ | $2c<t<1$ | $(t-2c)^2/(2t)$ |
| $p>p_*$ | $0$ | $0<t<1$ | $1-\max\{u,2c\}$ |

For these thresholds, the set of orders with $M_{K_n}(n)\le t$ has lower logarithmic density at least $\Delta_t$ and lower natural density at least $B_t/(e^{1/u}-1)$. At $p=1/2$ its lower limiting fraction in $[N,2N]$ is at least $(1+\sqrt2)B_t$. Here $B_t=[u(e^{(t-2c)/u}-1)-(t-2c)]/t$ for $p\le p_*$ and $B_t=e^{\Delta_t/u}-1$ otherwise.

The exponent $1/2$ for the cardinality needed to capture probability tending to one uniformly over all large orders is sharp. The note includes an entropy corollary.

**Scope and priority.** The $c=0$ case gives an independent proof of the negative answer to #1156(i). [Howe, Huffman, Kohlmeyer and Kruer](https://hexagonmath.org/2611.00582v1) proposed both answers in November 2026. A [subsequent review](https://erdosproblems.ai/wiki/problems/graph_coloring/E1156) identified a normalization issue. [Chan's December 2026 preprint](https://hexagonmath.org/pdf/2612.04864v1) addresses it and gives a theorem implying both answers at $p=1/2$. We make no priority claim for either answer.

Sections 1–6 combine Heckel's location estimates and the planting method of Heckel and Riordan at two different sizes. They give the explicit phase and density bounds above for general fixed edge probabilities. They do not prove the every-order assertion in #1156(ii). Section 7 explains separately how Chan's written endpoint estimates imply a stronger zero limit inferior at $p=1/2$ for all $c<1/2$, with qualitative density bounds.

## Reproduction

Run in this directory with Python 3.10 or later and standard shell tools.

```sh
python3 -I check.py > actual.txt && diff -u expected.txt actual.txt
```

The program independently enumerates the 33,868 labelled graphs of orders zero through six. It compares exact laws at three rational edge probabilities with the planting and variance identities. It also checks selective summation on all ordered pairs of five-point laws with denominator six and all selections of values, and checks variance bounds and cancellation in finite examples. All arithmetic in these checks is exact. The program does not read the expected output.

The checks test finite steps. The argument for the asymptotic theorem is written mathematics. The program does not verify the cited location theorems or the limits.

**Attribution.** Codex AI agents developed the argument, prepared the text and code and performed an adversarial review. No independent human verification or Lean proof is claimed.
