# A uniform asymptotic gap for five supports

**aperezlillo · Addendum to the [five-support bound](PROOF.md) · 31 December 2026**

In fact, for some absolute $\epsilon>0$ and all sufficiently large $n$, at most
$$
 (1/48-\epsilon)n^2
$$
lines contain at least five of the $n$ points if the points lie on the union of five lines. We do not give a value of $\epsilon$. The explicit all-order bound on parallel supports in the main note is useful independently.

## 1. Reduction to a limit

Suppose otherwise. By §6 of the main note we can take a sequence of parallel examples of increasing order with $T/n^2\to1/48$. Prune levels of degree less than $(1-\rho)n/24$, updating $n$ but keeping $\rho$ fixed within each example. For initial order $n_0$, take $\rho=o(1)$ tending to zero slowly enough that $\rho n_0\to\infty$ and the initial absolute error $|T-n_0^2/48|+132$ is $o(\rho n_0^2)$. Each deletion until half are deleted increases $T-n^2/48$ by at least $\rho n_0/48-1/48$. By the main theorem only $o(n_0)$ deletions can occur and the limit persists.

Pass to a rational or irrational subsequence as defined in the main note. Throughout, take subsequences so all finitely many normalized sizes used at each stage converge. Write lower-case letters for their limits.

## 2. At least one irrational cross ratio

The strict class bounds $0.09<p<0.24$ in §3 hold eventually. Indeed $p(1-p)/4$ and $(1-p)^2/28$ must be at least $1/48$ in the limit, with strict numerical margins at the indicated endpoints. The polynomial exclusion is still valid, since $3(11n/48)^{3/2}=o(n^2)$. Thus the trace inequality (5) holds.

Use exactly the rounding of §5 after replacing $x_v=n/(24d_v)$ by $\min(x_v,1)$. This changes any label by at most $\rho/(1-\rho)=o(1)$ uniformly, and all labels are at least $0.16$. Take a subsequential limit of the ordered retention probabilities and the expected masses on the 462 types, possible since the total mass tends to one. In (6) the integral of $S$ before rounding and clipping was exactly two, and that of $H$ at least $545/288$. Clipping changes them by $o(1)$, and independent rounding preserves the clipped integrals in expectation. In the first inequality of (7), half the retained original label sum integrates in expectation to $p_j$ before clipping. Clipping this sum costs $o(1)$ and the same rounding correction then applies. The last two inequalities of (7) are unchanged since the pair and four-support estimates work for any independent retention rule. Hence the limit satisfies (6) and (7), contrary to the certificate.

## 3. Rational positions

In the cyclic pentagon the connected diagonals form a noncrossing set. It extends to a triangulation, whose two diagonals share a vertex $A$. With cyclic labels $A,B,C,D,E$, the graphs for $BD,CE,BE$ are therefore all disconnected. Interchange $B,E$ and $C,D$ simultaneously if necessary so that the mean size $s$ for $BD$ is at most that for $CE$.

For each of those three disconnected graphs divide its components into two nonempty groups. For now take $BD$ with limit mean sizes $x\le y$, $x+y=s\le(1-a)/4$. Every side of every group has limiting size at least $1/24$ by pruning. Removing the smaller group and applying the main bound gives
$$
 x^2\ge [1-(1-2x)^2]/48,\qquad x\ge1/13.
$$
This first inequality applies to all three graphs. The limiting one-chain bound (2) also applies to each with output $A$. We record its equality property. For an array of limiting mean size $v\ge a/2$ and half-difference $w$ in absolute value, if $2w\le a$ the mass divided by $n^2$ is at most $av-a^2/4-w^2$ in the limit by peeling chains. If $2w>a$, the row bound is $a(v-w)<av-a^2/4$. Thus equality with $g(v,a)$ requires equal side sizes.

For $BD$ we must have $x>a/2$. Otherwise, if $y<a/2$, the product bound gives at most $1/50$ as in §2. For $y\ge a/2$, the same argument there gives
$$
 x\le a/2-(\sqrt3/2)|a-1/6| .
$$
This includes equality at $x=a/2$ only for $a=1/6$. The closed endpoint ranges of (3) and both splits at $2/25$ still apply. The test dropping $C$ still forces $c<0.21$ and the two-chain estimate is strictly less than $1/48$ even at the endpoints, a contradiction.

With $x>a/2$ the two one-chain bounds sum to $as-a^2/2\le 1/48-3(a-1/6)^2/4$. Equality forces $a=1/6$, $s=5/24$, both groups balanced and $b=d=5/24$. Thus $(c+e)/2=5/24$. Repeating for $CE$ gives $c=e=5/24$ as well, using the reversed cyclic order and the same value of $s$.

For $BE$ the mean size is now also $5/24$. If its smaller group has size $x\in[1/13,1/12]$, use $A,C$ as opposite classes for the larger group. Its two-chain bound gives a total at most
$$
 x^2+0.586(5/24-x)(1/6+5/24)/2<1/48
$$
by convexity and the endpoint values. Thus all three pairs have balanced groups whose sizes on each side are strictly between $1/12$ and $1/8$.

## 4. Intersecting the partitions

Write $B_i,D_i$ for the two groups of $BD$ and $B'_j,E'_j$ for those of $BE$. Let $d_i,e_j$ denote the limiting sizes of $D_i,E'_j$ divided by $n$, respectively. The normalized intersections $P_{ij}=|B_i\cap B'_j|/n$ are understood in the limit. They have row sums $d_i$ and column sums $e_j$. For the rectangle $(B_i\cap B'_j)\times D_i$ every occupied cell must use an output in $E'_j$. Put $P=P_{ij}$, $d=d_i$, $e=e_j$. Since $0\le P\le d$, the loss relative to $Pd$ from the one-chain bound is at least
$$
 \tfrac14\big(P-(e-d)_+\big)_+^2 .
$$
Indeed when $e\ge d-P$ the peeling loss $(P+d-e)_+^2/4$ suffices. Otherwise the row bound loses at least $P(d-e)\ge P^2$. These statements follow for the limiting sizes by continuity at the boundary.

Both pairs $(d_1,d_2)$ and $(e_1,e_2)$ have sum $5/24$ and entries between $1/12$ and $1/8$. Thus $\sum_{ij}(e_j-d_i)_+\le1/24$, since for pairs centered at $5/48$ with half-spreads $u,v$ the sum is $2\max(u,v)$. By Cauchy–Schwarz the total loss is at least
$$
 (5/24-1/24)^2/16=1/576.
$$
But the total product bound is $\sum_i d_i^2<(1/12)^2+(1/8)^2=1/48+1/576$, a contradiction. This proves the claimed gap. $\square$

The argument uses the certificate in the main note and no further computational input. It was developed with OpenAI Codex under user direction. No formal certification, human verification or priority is claimed.
