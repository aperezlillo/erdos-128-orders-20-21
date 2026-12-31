# The second term for random monochromatic sublattices

**aperezlillo** · 31 December 2026 · Partial result on [Erdős #1183(i)](https://erdosproblemaday.com/problem/1183)

All logarithms are to base two. A sublattice is a nonempty family of subsets closed under binary unions and intersections. Write $M(c)$ for the maximum size of a monochromatic sublattice in a colouring $c$ of all subsets of $[n]$, and $f(n)=\min_c M(c)$ over two-colourings.

**Theorem.** For independent fair colours, with probability tending to one,
$$
n\log n+n\log\log n-O(n)
\quad \le M(c) \le \quad
n\log n+n\log\log n+O(n).
$$
The lower bound holds for a sublattice containing $\varnothing$. In particular the second-order coefficient in probability is 1. Section 1 improves the upper error to $O(n\log\log n/\log n)$ for both $M(c)$ with high probability and $f(n)$ deterministically. The random lower bound gives no lower bound for $f(n)$, whose order remains open here.

**Context.** [Chojecki, Theorem 1.3](https://www.ulam.ai/research/erdos1183.pdf) used a quotient poset and a random colouring to give an upper bound with leading coefficient 3. [Yi Yu, first preprint](https://aixiv.online/abs/2612.00776) reports the leading asymptotic in probability and an upper bound for $f(n)$ with error $O(n\log\log n)$. [Yu's second preprint](https://aixiv.online/abs/2612.01034) reports a lower bound of $n\log n-n\log\log\log n-O(n)$ in the colour of the empty set. These are comparisons with the indexed statements. The argument below proves both bounds directly. See [the source notes](RESEARCH.md) for limits of the literature check.

## 1. An encoding by ranks of strict predecessor sets

For a finite poset $P$ let $J(P)$ denote its family of order ideals, including the empty ideal. Put $a(P)=|J(P)|$.

**Lemma 1.** There are at most $\binom{m+k-1}{k}$ isomorphism types of $k$-point posets with at most $m$ ideals.

**Proof.** Write $D_x=\{y:y<x\}$. Assign new labels $1,\ldots,k$ by processing vertices in order of increasing $|D_x|$. Since $y<x$ implies $D_y\subsetneq D_x$, all predecessors have already received new labels when a size group is processed. Sort that group lexicographically by the increasing lists of the new labels of its predecessors, breaking ties arbitrarily. This gives a linear extension with the strict predecessor sets nondecreasing in size-lexicographic order.

Let $r_i$ be the one-based rank of $D_i$ among the ideals of the first $i-1$ vertices in size-lexicographic order. Old ideals remain ideals at every subsequent step. The new ideals at step $i$ all contain $D_i\cup\{i\}$, hence come strictly after $D_i$. The next predecessor set comes no earlier than $D_i$, so $1\le r_1\le\cdots\le r_k\le m$. From the sequence one recovers every $D_i$ by enumerating the ideals of the already reconstructed prefix. Counting weakly increasing sequences proves the claim. ∎

Every sublattice $\mathcal L$ is the family of ideals of a poset of at most $n$ variable coordinate classes, with each class replaced by the corresponding group of coordinates and a fixed base adjoined. Indeed remove the always-present and always-absent coordinates and identify coordinates having identical membership on the family. Set $y\le x$ if every member containing $x$ contains $y$. This is a partial order on the classes. The intersection of all members containing $x$ gives its principal ideal, and unions generate all ideals, with the empty ideal supplied by the minimum member.

For a fixed poset representative on $k\le n$ classes the coordinates must cover all $k$ classes, and two additional groups of constant coordinates are optional. Permute the $n$ coordinates and divide them into these $k+2$ ordered groups, with sizes positive for the first $k$ and nonnegative for the two constant groups. This gives at most $n!\binom{n+1}{k+1}$ assignments, allowing overcounting within groups. For $0\le k\le n$,
$$
\binom{m+k-1}k \bigg/ \binom{m+n-1}n
=\prod_{i=k+1}^n\frac{i}{m+i-1}\le(n/m)^{n-k}.
$$
Summing over $k$ and using $\binom{n+1}{k+1}=\binom{n+1}{n-k}$ bounds the number of sublattices with exactly $m$ members by
$$
A_m=n!\binom{m+n-1}n(1+n/m)^{n+1}\le (m+n)^n(1+n/m)^{n+1}.
$$
Each is monochromatic with probability $2^{1-m}$. For $m\ge 2n$, successive terms $A_m2^{1-m}$ have ratio at most $(m+n)/(2m)\le3/4$.

In fact the upper estimate can have sublinear error. Write $x=\log n$, $y=\log x$ and set $m=\lceil n(x+y+3y/x)\rceil$. Then $\log(m+n)=x+y+(\log e+o(1))y/x$ by expansion at 1, while $\log(1+n/m)=O(1/x)=o(y/x)$. Thus $\log A_m\le n(x+y+(\log e+o(1))y/x)$. Since $\log e<3$, the union bound and the geometric tail give
$$
\Pr(M(c)\ge m)\le4 A_m2^{1-m}=2^{-\Omega(ny/x)}.
$$
This proves the upper bound and also gives $f(n)\le n\log n+n\log\log n+O(n\log\log n/\log n)$.

## 2. Many different posets on one support

Put
$$
 L=\lfloor\log\log n\rfloor,\quad w=L+\lfloor\log L\rfloor-12,\quad
 a=w^2,\quad b=a+4L,\quad D=(w-1)w^2,\quad H=D+a\log w.
$$
Subsequent estimates are for sufficiently large $n$, uniformly for all integers $n/\log n\le N\le n$. In particular $w\sim L$ and
$$
 2^w\le L2^L/4096\le w\log N/2048,
$$
because $\log N\ge (1-o(1))2^L$.

**Lemma 2.** On a fixed labelled set of $a$ positions there is a collection $\mathcal P$ of at least $2^{H-2b}$ posets, each with the same number $s\le 16w2^w+1$ of ideals. For any two different members $P,P'$,
$$
|J(P)\setminus J(P')|\ge 2^{w/4-1}.
$$
For any $j$ positions, at most $1+16(j/w+2)2^w$ ideals of a member are supported on these positions.

**Proof.** Partition the labelled set into $w$ ordered levels of size $w$, each an antichain. Every vertex is below every vertex at least two levels higher. Between consecutive levels choose a bipartite graph of comparabilities, directed upwards. Transitivity holds by construction.

At least half the graphs at one interface have both of the following properties for large $w$.

* Every upper vertex has at least one and at most $3w/4$ neighbours below.
* The two-level poset has at most $16\cdot2^w$ ideals.

For the first property use the binomial tail bound and a union bound, giving failure probability at most $w(2^{-w}+e^{-w/8})$. For the second, in an independent fair graph the expected number of ideals is
$$
\sum_{u=0}^w \binom wu(1+2^{-u})^w,
$$
where $u$ is the number of missing lower vertices. The $u=0$ term is $2^w$. The terms $1\le u<2\log w$ sum to at most $2^{O((\log w)^2)}(3/2)^w=o(2^w)$, and the rest sum to at most $2^w(1+w^{-2})^w$. Markov's inequality proves the assertion.

Keep only such graphs. An ideal whose highest occupied level is $t$ fills all levels through $t-2$, leaving at most two levels to choose. If it is supported on $j$ positions then $t\le j/w+2$. This gives both ideal-count bounds, treating the first level separately and adding the empty ideal.

The ordered levels can be recovered from the labelled poset. A vertex at level $t$ ends a chain of $t$ vertices by the positive lower degree condition, and cannot end a longer one. Thus before fixing the ideal count there are at least
$$
\frac{a!}{(w!)^w}\,2^{D-(w-1)}
$$
distinct labelled posets. The factorial ratio is at least $(w/e)^a$, using $a!\ge(a/e)^a$ and $w!\le w^w$. Pigeonholing over at most $16w2^w+1$ possible ideal counts costs $O(w)$ bits, so at least $2^{H-2b}$ posets remain for one common $s$, since $\log e<2$.

For two distinct posets choose a comparison $x<y$ present in one and absent in the other, interchanging them if needed. Work in the one where it is absent. If the level of $x$ is at or above the level of $y$, fill all levels strictly below that of $y$, include $y$, exclude $x$, choose the other positions at the level of $y$ freely and take nothing higher. There are at least $2^{w-2}$ choices. Otherwise $x$ is exactly one level below $y$. Fill all levels strictly below that of $x$, include every required neighbour of $y$ on the level of $x$, exclude $x$, choose the other lower vertices there freely and take precisely $y$ on its level and nothing above. This gives at least $2^{w/4-1}$ choices. In either case these ideals are forbidden in the other poset. Equal cardinality gives the same difference in the other direction. ∎

## 3. Adjusting the size of the ideal family

**Lemma 3.** For every integer $M\ge1$ there is a poset $T$ on at most $2\lfloor\log M\rfloor$ vertices with exactly $M$ ideals, each vertex belonging to at least $M/4$ ideals.

**Proof.** Begin with the empty poset, with one ideal. Read the binary digits after the leading one. Double the count by adjoining an isolated vertex. For a one digit, follow this by placing a new minimum below everything, which adds one ideal. At its creation each vertex belongs to at least half the current $m\ge2$ ideals. If $h$ more doublings occur, this number grows by a factor $2^h$. At most one addition occurs before the next doubling and at most one after each doubling, so $M\le2^h(m+2)$. Hence the final fraction is at least $m/(2m+4)\ge1/4$. ∎

For given $N$ set
$$
Q=\lfloor b\log N+H-b\log b-5b\rfloor,\qquad M=Q-s-4L.
$$
Here $s\le 1+a\log N/128$ and $Q\sim b\log N$. Hence $0.98 b\log N\le M\le 1.01 b\log N$ for large $n$. Use Lemma 3 with $d=|T|\le3L$. On an ordered set of $b$ positions take the ordinal sum
$$
R_P=P\oplus C_{4L-d}\oplus T,
$$
where $C_u$ is a chain on $u$ vertices, and every position of an earlier part is below all of a later part. Fix the labelling within each part identically for every $P$. Since an ordinal sum of two posets has the sum of their ideal counts minus one, the number of nonempty ideals is
$$
q= s+(4L-d)+M-2=Q-d-2.
$$
In particular $Q-4L\le q\le Q$. Distinct shapes still differ in at least $2^{w/4-1}$ nonempty ideals in each direction.

**Lemma 4.** For any $1\le j<b$, any $j$ positions support at most $0.9j\log N$ nonempty ideals of $R_P$.

**Proof.** If $j<w/2$, use $2^j=o(\log N)$. If any of the first $a$ positions is missing, every supported ideal lies in $P$. For $j\ge w/2$, Lemma 2 gives the bound
$$
1+16(j/w+2)2^w\le 1+(j+2w)\log N/128\le 1+5j\log N/128.
$$
If a chain position is missing, no ideal reaching $T$ is supported, giving at most $s+4L\le 0.02j\log N$ when $j\ge a$. In the remaining case a position of $T$ is missing, which excludes at least $M/4$ ideals by Lemma 3. Since $j\ge a$ and $b/a\to1$, the supported count is then at most $Q-M/4\le 0.8j\log N$ for large $n$. ∎

## 4. One random extension

Fix a base set $B$ already of the desired colour, with $N$ coordinates unused. Assume colours strictly above its rank are fresh and independent. For each $b$-subset $S$ of the unused coordinates and each $P\in\mathcal P$, map the ordered positions to $S$ in increasing order and ask for all $q$ sets
$$
B\cup I,\qquad I\in J(R_P)\setminus\{\varnothing\},
$$
to have the desired colour. The base together with this family is a sublattice and contains its new top $B\cup S$.

Let $X$ count successes. For two independent uniformly chosen candidates let $h$ be the number of common requested sets. Then
$$
\frac{\operatorname{Var}X}{(\mathbb E X)^2}=\mathbb E_{\rm pair} 2^h-1,
$$
since a joint request has probability $2^{-2q+h}$. Disjoint supports contribute nothing to the expectation of $2^h-1$. For support intersection size $1\le j<b$, Lemma 4 gives $h\le0.9j\log N$. A union bound over the $j$-subsets of one support gives probability at most $(b^2/N)^j$. These terms total $O(b^2N^{-0.1})$.

Equal supports have probability $1/\binom Nb\le(b/N)^b$. Conditional on this, equal shapes have probability $1/|\mathcal P|$. Their contribution is at most
$$
(b/N)^b 2^{q-H+2b}\le 2^{-3b}.
$$
For distinct shapes on that support, the ordering is identical. Their contribution is at most
$$
(b/N)^b2^{q-2^{w/4-1}}\le 2^{H-5b-2^{w/4-1}}.
$$
Consequently the conditional probability of no extension is at most $p_n=2^{-\Omega(L^2)}$ by the second moment inequality, uniformly in the history. The search only needs colours through rank $|B|+b$.

## 5. Stacking the extensions

Start at $B=\varnothing$, using its colour. While $N=n-|B|\ge n/\log n$, test one extension as above. On success append its sublattice to the accumulated family and use the top as the new base. On failure take any fixed $b$ unused positions, then examine all single-coordinate enlargements of their union with $B$. These are $N-b$ fresh sets of rank $|B|+b+1$. If one has the right colour, append just that set and use it as the new base. Otherwise abort. Every choice can use deterministic tie-breaking. The new base dominates all earlier sets, so adjoining a successful block preserves both closure requirements. After either type of step all higher ranks remain unexamined.

The total abort probability is at most $n2^{b-n/\log n}=o(1)$. There are at most $n/b$ tests, so the expected number of coordinates spent on failures is at most $(b+1)(n/b)p_n$. By Markov's inequality, with probability tending to one failures use at most $n/\log n$ coordinates. Including the unused tail, at most $2n/\log n$ positions then lie outside successful blocks.

On a success with $N$ positions remaining we gain
$$
q\ge b(\log N+ L-O(1))
$$
new sets, since $H/b=w+\log w-O(1)$, $\log b=2\log w+o(1)$ and $w-\log w=L-O(1)$. Charge each of the $b$ coordinates its share. As the remaining count decreases from $n$, the sum of the $\log N$ charges is at least $\log(n!)- (2n/\log n)\log n=n\log n-O(n)$. The other charges contribute at least $nL-O(n)$. Replacing $L$ by $\log\log n$ changes the bound by $O(n)$. This proves the claimed lower bound. ∎
