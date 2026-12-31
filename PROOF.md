# Many disjoint obstructions for the denominator gap problem

**aperezlillo · 31 December 2026 · partial result for [Erdős #287](https://erdosproblemaday.com/problem/287)**

Erdős asks whether distinct integers greater than one whose reciprocals sum to one always have a successive gap of at least three. Xuyang Peng's recent [preprint, version 1](https://hexagonmath.org/pdf/2612.00039v1) gives a finite reduction. We give a quantitative extension for large maxima. It bounds a tradeoff between gaps and the reduced denominator even when the target rational varies. It leaves the finite range unresolved.

**Dependency.** We prove an implication from the sieve estimates in Peng, specifically (2) and (3) for the construction in §§2–4 as applied in §6. We use those estimates as external results. We do not independently certify the dispersion estimates, the other analytic inputs to that preprint or its separate Lean development. The result below is conditional on the cited estimates if their status is taken as provisional. Merely knowing the finite reduction would not give the quantitative conclusion.

## Statement

Let $k=26\cdot 2^{16000000}$ and $R=M/(\log M)^k$. Under the cited input there are constants $c,\lambda>0$ such that for every sufficiently large integer $M$ the following holds.

* There are at least $cR$ pairwise disjoint two-element intervals in $[0.368 M,M]$, with each endpoint marked by a prime dividing it in $[\lambda M,M]$. **All the marks are distinct.** This collection is fixed before choosing any sum.
* Let $A\subseteq\{2,\ldots,M\}$ have maximum $M$ and minimum at most $0.368 M$. Write $Q$ for the reduced denominator of $\sum_{a\in A}w_a/a$, with positive integer weights $w_a\le\sqrt M$. With $\Delta$ ranging over successive gaps in $A$, one has

$$
\sum_{\Delta}\left\lfloor\frac{\Delta-1}{2}\right\rfloor
+\#\{p\text{ prime}:p\mid Q,\ \lambda M\le p\le M\}\ \ge\ cR. \tag{1}
$$

In particular, for unit weights and sum one, $\min A\le M/e+1$ by integral comparison. Thus at least $cR$ **disjoint adjacent pairs** inside the span are missing, for every such representation at large $M$. A single long gap can account for many pairs. In the opposite direction, if all gaps are at most two and the endpoint hypotheses hold, $\log Q\gg M/(\log M)^{k-1}$. These bounds are asymptotic and the exponent is enormous.

## 1. How much weight hits eight groups?

We spell out the inputs so the implication can be checked separately. Fix Peng's template from Lemma 2.2, with $G=26$ groups of equal size, $d_0=7$, template points $a_i$, spacing $S$ and $D=\operatorname{lcm}_i a_i$. Put $A_i=D/a_i$, $T_i(n)=A_i n+1$, $N=SM/D$ and $\mathcal I=(6.997N,6.999N]$. These forms, the auxiliary squarefree modulus $W$ and all kernel parameters are fixed independently of $M$. All primes dividing any slope or slope difference divide $W$, which also contains all primes up to $2k$.

Use the nonnegative weight $\omega$ in §4 of Peng. Write $Z$ for its sum on $\mathcal I$, $P_i$ for the sum restricted to $T_i(n)$ prime, and $P_{ij}$ for the sum restricted to both prime. The input, with $u=10^{-5}$, $\eta=10^{-7}$, $C_s=2/0.5399+0.0003$, is

$$
0<Z\le(1+u)\mathcal H I,\qquad P_i\ge(1-u)\mathcal H J,\qquad P_{ij}\le(C_s+u)\mathcal H L,
$$

where the last estimate is needed only for distinct indices in a common group. Here $\mathcal H\asymp N/(\log N)^k$ by the definition at the start of §4 (the fixed product is positive), and $I,J,L>0$ are fixed with $kJ/I\ge(1-\eta)T$, $L/I\le(1+\eta)(T/k)^2$, $T>3100$. In particular $Z\ge P_1\gg N/(\log N)^k$.

Take expectation under $\omega/Z$. For the prime count $X_g$ in group $g$, and $Y$ the number of groups with $X_g>0$, Cauchy–Schwarz gives $\mathbb E Y\ge(\sum_g\mathbb EX_g)^2/\sum_g\mathbb E X_g^2$. As in Peng's Proposition 3.1, the diagonal in the denominator contributes $\sum P_i/Z$ and there are at most $k^2/26$ ordered off-diagonal terms. Hence

$$
\frac{26}{\mathbb E Y}\le
\frac{26(1+u)}{3100(1-u)(1-\eta)}
+\frac{(C_s+u)(1+u)(1+\eta)}{(1-u)^2(1-\eta)^2}<3.7133.
$$

Since $Y\le26$, the weight fraction on $E=\{n\in\mathcal I:Y\ge8\}$ is at least $(26/3.7133-7)/19>0$. We now extract an unweighted count at the same logarithmic exponent.

## 2. A fourth moment for the divisor sum

We include a proof to avoid an extra prime-distribution hypothesis. With $\delta=1/3200$, the weight has the form $\omega(n)=1_{W\mid n}|B(n)|^2$, where

$$
B(n)=\sum_{d_i\mid T_i(n)\ \forall i}
\left(\prod_i\mu(d_i)\right)
f\left(\frac{\log d_1}{\log N},\ldots,\frac{\log d_k}{\log N}\right).
$$

On the nonnegative orthant $f$ is the upper-tail integral of the fixed smooth kernel in Peng (4), integrating each coordinate from the displayed argument to infinity. Thus it vanishes unless $\prod d_i\le N^\delta$. It has a smooth compactly supported extension to $\mathbb R^k$: extend each one-dimensional factor in that finite tensor sum a little to the left of zero, integrate and cut off smoothly on the negative side.

We claim
$$
\sum_{n\in\mathcal I}\omega(n)^2\ll N/(\log N)^k. \tag{2}
$$

Discard terms with a divisor sharing a prime with $W$ since $W\mid n$. Expand the fourth power. For a quadruple of tuples, divisibility and $W\mid n$ give either no residue or one residue modulo $W$ times the lcm of all divisors, by invertibility and CRT. Replacing the count by interval length times density costs $O(1)$ per term. There are $O_k(N^\delta(1+\log N)^{k-1})$ tuples in each copy, by summing over the first $k-1$ coordinates with the harmonic bound. The coefficients are bounded. The total error is $O_k(N^{4\delta}(1+\log N)^{4k})=o(N/(\log N)^k)$.

The density contribution is $|\mathcal I|/W$ (real length divided by $W$) times a fourth moment on a finite product space. At each prime $p\le N^\delta$ outside $W$ choose an independent uniform residue for $n$ modulo $p$. With probability $1/p$ it makes $p$ divide form $i$, for each $i$, and these $k$ events are mutually exclusive. This model gives exactly the simultaneous densities just used, conditional on $W\mid n$.

Write $L_N=\log N$. By Fourier inversion, with the normalization absorbed in $\widehat f$, the random divisor sum is

$$
\int_{\mathbb R^k} \widehat f(t)
\prod_{\substack{p\le N^\delta,\ p\nmid W\\ p\mid T_i(n)\ \text{for some }i}}
(1-e^{\mathrm i t_i\log p/L_N})\,dt .
$$

Indeed each prime in the product has a unique index $i$. Expanding first uses only finite products. Inversion restores the support restriction even for products exceeding the cutoff.

For fixed $t$ the expectation of the absolute fourth power of the product is

$$
\prod_{\substack{p\le N^\delta\\ p\nmid W}}
\left(1-\frac{k}{p}+\frac1p\sum_i|1-e^{\mathrm i t_i\log p/L_N}|^4\right).
$$

It is $\ll_k(\log N)^{-k}\prod_i(2+|t_i|)^C$ for some absolute $C$, allowing constants depending on the fixed template. Indeed $1+x\le e^x$ and Mertens' estimate for $\sum 1/p$ give the first factor. For each coordinate put $B=2+|t_i|$. Below $N^{1/B}$ use $|1-e^{\mathrm i v}|\le |v|$ and $\sum_{p\le y}(\log p)^4/p\ll(\log y)^4$ for $y\ge2$ by partial summation from Chebyshev's bound. This costs $O(1)$ in the exponent. Above that split use $|1-e^{\mathrm i v}|^4\le16$ and Mertens again, costing $O(1+\log B)$, also if $N^{1/B}<2$ since then $B>L_N/\log 2$. The Fourier transform decays faster than any power. Minkowski's integral inequality in $L^4$ now gives (2) after restoring the interval factor and error.

By Cauchy–Schwarz, $|E|\ge(\sum_E\omega)^2/\sum\omega^2\gg N/(\log N)^k\gg R$.

## 3. Disjoint witnesses and the tradeoff

From each $n\in E$ select just one pair of prime forms in groups at cyclic distance at least seven. This is possible by Peng's Lemma 2.3 argument. Otherwise after rotating a hit to zero, all hits lie in $[-6,6]$, where any span at least seven gives the required distance on the 26-cycle. A smaller span contains at most seven positions.

In the original group order take indices $i<j$ of this pair. By the template properties $d=a_j-a_i$ divides both endpoints and $6.9999\le d/S\le19.0001$. As in Peng, use consecutive integers

$$
z=(Dn+a_i)/d=(a_i/d)T_i(n),\qquad z+1=(Dn+a_j)/d=(a_j/d)T_j(n).
$$

Both lie in $[0.368 M,M]$, since $6.997/19.0001>0.368$ and $(6.999M+\max_i a_i/S)/6.9999<M$ for sufficiently large $M$. The two distinct prime marks are at least $\lambda M$ for $\lambda=\min(1/2,6.997S/\max_i a_i)$. A fixed prime occurs at most $k$ times across the selected pairs since each slope allows at most one $n$. Greedily retaining a pair and deleting all pairs touching either mark therefore retains at least $|E|/(2k)$ pairs. They have disjoint endpoints as well, since $(\lambda M)^2>M$ eventually.

If a retained pair has an endpoint in $A$, choose one such endpoint and its mark $p$. Set $K=\lceil 1/\lambda\rceil$ and $U=\operatorname{lcm}(1,\ldots,K)$. Multiply the weighted sum by $pU$ and reduce modulo $p$ in the rationals with denominators coprime to $p$. The only surviving terms come from $a=pj$ and give the integer

$$
\sum_{j:pj\in A}w_{pj}U/j\in[1,KU\sqrt M].
$$

For sufficiently large $M$ this is less than $p$, so $p$ must divide $Q$. Different pairs charge distinct primes. Every pair left over lies wholly in a gap, where disjointness allows at most $\lfloor(\Delta-1)/2\rfloor$ of them. This proves (1).

The packing and fourth-moment steps quantify the obstruction. The template, prime moment estimates, occupancy argument and the basic exclusion idea are Peng's. No priority claim is intended.
