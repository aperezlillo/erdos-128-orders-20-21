# Equal-area triangles in all convex lattice sets

Partial result for [Erdős #1086](https://erdosproblemaday.com/problem/1086), by aperezlillo, 29 December 2026.

Let $g(n)$ be the largest possible number of unordered triples of a common positive area among $n$ planar points. Erdős and Purdy proved $g(n)\gg n^2\log\log n$ using lattice points. We study how far one can push this construction **over all full convex lattice sets**. The unrestricted upper bound is left open.

## Result

Let $K$ be any two-dimensional convex polygon with integer vertices and $P=K\cap\mathbb Z^2$, $n=|P|$. Write $W$ for the minimum of the ranges of $u\cdot x$ on $K$ over nonzero integer vectors $u$. Let $T_D$ count triples in $P$ of area $D/2$, for positive integers $D$. Put

$$
H(W,y)=\sum_{1\le d\le W,\;P^+(d)\le y}\frac1d,
$$

where $P^+$ is the largest prime factor, with $P^+(1)=1$. All logs are natural. We prove, uniformly in shape and width, as $n\to\infty$,

$$
\boxed{\max_{D\ge1} T_D=\frac{6}{\pi^2} n^2 H(W,\log n)+O(n^2).}
$$

The same formula holds for $T_D$ itself at $D=\operatorname{lcm}(1,\ldots,\lfloor (\log n)/10\rfloor)$. The error is absolute. It is lower order whenever $W\to\infty$. The statement transfers under any invertible affine map, with width measured before the map and area rescaled accordingly.

Consequently, for every such set,

$$
\max_D T_D\le (6 e^\gamma/\pi^2+o(1)) n^2\log\log n.
$$

There is equality to leading order for **every** sequence with $\log W/\log\log n\to\infty$, including the square grids. Thus

$$
\liminf_{n\to\infty}\frac{g(n)}{n^2\log\log n}\ge\frac{6 e^\gamma}{\pi^2}.
$$

Here $\gamma$ is Euler's constant. At the thin end, if $2\le W\le\log n$, the formula becomes $(6/\pi^2)n^2\log W+O(n^2)$. No asymptotic equivalence is asserted at bounded width.

## 1. Choosing rows

The minimum defining $W$ exists since all ranges are positive integers. A minimizing vector is primitive. By Bézout, use it as the vertical coordinate of a unimodular change of basis, and translate so the bottom and top rows have ordinates $0,W$. This preserves $T_D$ and lattice width. Write $A$ for the area of $K$. Pick's theorem gives $A\le n$. Every horizontal chord has length at most $2A/W$, by forming triangles with a bottom and a top point.

Take a segment joining a bottom to a top vertex. By an integer shear in the horizontal direction, give this segment slope $|\Delta x/\Delta y|\le 1/2$. Every horizontal section meets it. Hence the horizontal range of $K$ is at most $W/2+4A/W$, and is at least $W$ by minimality. Thus $W^2\le 8n$.

Set $M=n/W$. Each row $i$ consists of $a_i$ consecutive lattice points (possibly none), with $\max a_i=O(M)$, $\sum a_i=n$. The real chord lengths are concave by convexity, so their total variation is at most twice their maximum. Each differs from $a_i$ by at most one. Since $W=O(M)$, the sequence $(a_i)$ extended by zero has total variation $O(M)$.

## 2. A weighted row sum

For any nonnegative sequence $b_i$ supported in $0\le i\le W$, of maximum and total variation $O(M)$ and total $B\le n$, define

$$
F_D(b)=2\sum_{0\le i<j\le W} b_i b_j
 \sum_{d\mid\gcd(D,j-i)}\frac{\varphi((j-i)/d)}{(j-i)/d}.
$$

With implied constants depending only on the two bounds in units of $M$ (absolute in both applications below), we claim uniformly in $D$,

$$
F_D(b)=\frac{B^2}{\zeta(2)}\sum_{d\mid D,\;d\le W}\frac1d+O(n^2). \tag{1}
$$

Indeed $\varphi(q)/q=\sum_{r\mid q}\mu(r)/r$. For each $d\mid D$ with $d\le W$ the corresponding summand in $F_D$ becomes

$$
2\sum_{r\le W/d}\frac{\mu(r)}r\sum_{i=0}^W b_i\sum_{t\ge1} b_{i+drt}.
$$

The innermost sum is $(dr)^{-1}\sum_{j>i}b_j+O(M)$, by dividing the tail into consecutive blocks of length $dr$ and bounding each difference between its final value and its average by its variation. This incurs total error $O(nM(1+\log(W/d)))$ for this $d$. The remaining expression is

$$
\frac{B^2-\sum b_i^2}{d}\sum_{r\le W/d}\frac{\mu(r)}{r^2}
=\frac{B^2}{d\zeta(2)}+O(nM/d+n^2/W).
$$

We used $\sum b_i^2=O(nM)$ and an absolute tail estimate. Even summing the errors over every integer $d\le W$ costs only $O(n^2)$, since $\sum_{d\le W}(1+\log(W/d))=O(W)$ and $MW=n$. This proves (1).

## 3. Counting triples

Triples with two points on one row contribute at most $\sum_{i\ne j}a_i a_j\le n^2$: on row $i$ the base length is fixed by $D$ and the other row $j$, so its left endpoint fixes the right one.

For three different rows the bottom and top points are unique. Write these as $(x,i),(z,j)$, put $s=j-i$, and use middle row $i+h$, $1\le h<s$. The middle abscissa must be

$$
x+\frac{h(z-x)\pm D}{s}.
$$

For either sign this is integral only if $d=\gcd(h,s)$ divides $D$. In that case $z$ is prescribed modulo $q=s/d$ for fixed $x$. For endpoint intervals of sizes $b_i,b_j$ the number of integral candidates for this sign is $b_i b_j/q+O(b_i)$, by counting in an interval. There are $\varphi(q)$ choices of $h$ at each $d\mid s$ with $q>1$. Summed over rows and $h$, rounding costs $O(nW^2)=O(n^2)$. The extra terms $q=1$ included in $F_D$ cost at most $B^2$. Both signs count different triples because $D>0$.

Ignoring membership of the middle point gives $T_D\le F_D(a)+O(n^2)$. Conversely trim $D$ lattice points off each end of each row, keeping $b_i=\max(a_i-2D,0)$. Every remaining endpoint can move horizontally by any real amount in $[-D,D]$ inside $K$. By moving both endpoints by $\pm D/s$ and interpolating, every integral candidate belongs to $P$. Thus $T_D\ge F_D(b)-O(n^2)$. For $1\le D\le n^{1/3}$, $b$ still meets the variation and maximum bounds and $n-B=O(DW)=O(n^{5/6})$. The reciprocal divisor sum truncated at $W$ is $O(1+\log W)$, so (1) gives

$$
T_D=\frac{6n^2}{\pi^2}\sum_{d\mid D,\;d\le W}\frac1d+O(n^2). \tag{2}
$$

The upper direction holds for every $D$.

## 4. Maximizing the truncated divisor sum

Set $y=\log n$. Any relevant $D$ is at most $2A\le 2n$. The product $\prod_{p\le y}(1-1/p)^{-1}\sim e^\gamma\log y$ by Mertens' product theorem. There are $O(y/\log y)$ prime factors of $D$ above $y$ counting multiplicities, so their Euler factors multiply to $1+O(1/\log y)$. Multiplying out both products shows that **all** reciprocal divisors involving such a prime together contribute only $O(1)$. The rest up to $W$ contribute at most $H(W,y)$.

For the converse take $D=\operatorname{lcm}(1,\ldots,\lfloor y/10\rfloor)$. By the prime number theorem in the form $\psi(x)\sim x$, $\log D\sim y/10$, so (2) applies for large $n$. For $p\le y$ let $e_p$ be the first positive exponent with $p^{e_p}>y/10$. Every integer counted by $H(W,y)$ missing from the divisor sum is a multiple of some $p^{e_p}$. Its total missing weight, summed over all such integers, is bounded by

$$
\prod_{p\le y}(1-1/p)^{-1}\sum_{p\le y}p^{-e_p}
\ll (\log y)\frac{10\pi(y)}y=O(1),
$$

where $\pi(y)$ counts primes. This proves the boxed formula and the upper bound.

Finally, the part of the full product arising from integers $d>W$ has weight at most

$$
\frac{1}{\log W}\sum_{P^+(d)\le y}\frac{\log d}{d}
=\frac{1}{\log W}\prod_{p\le y}(1-1/p)^{-1}
\sum_{p\le y}\frac{\log p}{p-1}
\ll\frac{(\log y)^2}{\log W}
$$

for $W>1$, by summing geometric series and using partial summation with the prime number theorem. This is $o(\log y)$ in the stated thick regime. Apply the result to the square grid of side $\lfloor\sqrt n\rfloor$ points (its lattice width is that side minus one), then add arbitrary distinct points to reach $n$. Existing triples survive. This proves the claimed unrestricted lower bound. For $W\le y$ the truncated sum is simply harmonic.

## Scope and references

- [Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1086.lean) and [public board](https://erdosproblemaday.com/problem/1086). P. Erdős and G. Purdy, *Some extremal problems in geometry*, J. Combinatorial Theory A 10 (1971), 246–252, are credited for the order of the lower bound. O. E. Raz and M. Sharir, [*The number of unit-area triangles in the plane, Theme and variations*](https://arxiv.org/abs/1501.00379), give the general upper exponent 20/9.
- The proposed refinement is the shape-uniform width formula with absolute additive error, including its matching constant for thick sets. No claim of bibliographic priority or improvement in the unrestricted exponent is made. Removing arbitrary points can invalidate the interval count. The argument does not imply the conjectural upper order for all planar sets.
- Standard number-theoretic inputs include the prime number theorem, Euler's product for $\zeta(2)$ and [Mertens' theorems](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/).
- OpenAI Codex prepared the argument and computations under the direction of aperezlillo. This is an AI-assisted research note, without claimed human mathematical verification.
