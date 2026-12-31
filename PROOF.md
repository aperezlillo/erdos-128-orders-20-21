# A density reduction for local two-point transversals

**aperezlillo** · 31 December 2026

This is a partial result on [Erdős 644](https://erdosproblemaday.com/problem/644). Write $P_r$ for the condition that any at most $r$ edges of a finite family $H$ admit a transversal of size at most two. We can equivalently test lists of length $r$ with repetitions. Write $\tau(H)$ for the minimum number of points meeting every edge, with $\tau(\varnothing)=0$. We consider nonempty edges. Testing exactly $r$ distinct edges instead affects only families of fewer than $r$ edges and hence changes no asymptotic conclusion here.

We show that a counterexample to the proposed $3/4$ asymptotic on at most $9k/4$ points must retain a substantial family of sparse profiles after a small deletion. The statement applies to **every** partition into at most $b\log k$ blocks, for a suitable positive constant $b$. The deleted points can depend on the partition. We also prove a limit theorem for all fixed $r$ under a density condition. The unrestricted questions remain open.

## 1. Statements

Fix a partition $V=V_1\sqcup\cdots\sqcup V_d$ of $n$ points, $n_i=|V_i|>0$. The profile of an edge $E$ has entries $a_i=|E\cap V_i|$. Write $H-D$ for the edges disjoint from $D$, on the remaining points. A profile occurring in $H-D$ has density

$$
\frac{\#\{E\in H-D:E\text{ has profile }a\}}
{\prod_i\binom{n_i-|D\cap V_i|}{a_i}}.
$$

A full profile includes all realisations of its counts. In all bounds, $\log$ denotes the natural logarithm.

**Theorem 1 (sparsity forced by a large transversal).** For every $0<\varepsilon<1/4$ there exist $b,c>0$ such that the following holds for all sufficiently large $k$. Suppose a $k$-uniform $P_7$ family on $n\le 9k/4$ points has $\tau(H)\ge (3/4+\varepsilon)k$. For every partition with $d\le b\log k$, there is $D$ of size at most $\sqrt{k}$ such that the union of the profiles in $H-D$ of density at most $k^{-c}$ has transversal number at least $\varepsilon k/2$.

In fact the sparse profiles witnessing this can be taken to have $a_i\le (2/3-3/m)n_i$ for all $i$, with $m$ any fixed integer at least $40/\varepsilon$, using the constants below for that $m$.

**Theorem 2 (limits under a density condition).** Fix $r\ge3$, $C>1$, and a positive integer block budget $d(k)=o(\log k)$ that is either constant or tends to infinity. Fix any nonnegative $\eta(k)\to0$. Let $g(k)$ be the largest transversal number of a $k$-uniform $P_r$ family on at most $Ck$ points admitting a partition into at most $d(k)$ blocks such that

> after every deletion of at most $\sqrt{k}$ points, every occurring profile has density at least $k^{-\eta(k)}$.

Then $g(k)/k$ has a positive limit. It equals the limit for unions of full profiles with the same ground-set and block budgets. For $r=7$ and $7/4\le C\le9/4$ the limit is $3/4$. For $r=7$ and $1<C<7/4$ it is $C-1$.

The density hypothesis allows the retained fraction to tend to zero. For instance, on a complete layer with $n=\lceil7k/4\rceil-1$ retain only edges containing a prescribed set of $\lfloor\sqrt{\log k}\rfloor$ points. Under any permitted deletion either the family disappears or the conditional fraction is at least $3^{-\sqrt{\log k}}$ for large $k$. This example only illustrates the hypothesis. Section 6 gives examples with large transversal number.

The key statement used for both theorems is stronger than an upper bound at one rank. It transfers the dense part, after **one** deletion, to full profiles at every integer scale.

## 2. A product-measure deletion lemma

Here and below an increasing event is an upward closed collection of subsets. Let $\mu_p$ be product measure with independent point probabilities $p_i$. Fixed coordinates with probability zero or one can be suppressed.

**Lemma 3.** Fix $0<\delta<1/4$ and $r\ge3$. Suppose $p_i(t)=p_i(0)+t$ for $0\le t\le\delta$, all lying in $[\delta,1-\delta]$, except for coordinates fixed throughout at zero or one. If an increasing event $F$ has $\mu_{p(\delta)}(F)\le 1-1/r$, then at most $k^{1/4}/\delta$ variable coordinates can be fixed at zero so that the resulting event at $p(0)$ has probability at most

$$
(r-1) k^{-2c},\qquad c=\frac{\delta}{200\log(4/\delta)}.
$$

This holds uniformly in the number of coordinates, for all sufficiently large $k$ depending only on $\delta$. Here $k$ is a size parameter, unrelated to the dimension in this lemma.

*Proof.* We include the influence estimate to specify the constants. It is the usual Fourier and hypercontractivity argument for a Kahn–Kalai–Linial type inequality. On a two-point space with both atom masses at least $\delta$, let $T_\rho$ keep the input with probability $\rho$ and resample otherwise, acting on functions by conditional expectation. For $\rho^2=\delta/4$ we have

$$
\|T_\rho h\|_2\le\|h\|_{3/2}.
$$

Indeed by positivity it suffices to take $h\ge0$, with $\|h\|_{3/2}=1$. Then $h\le\delta^{-2/3}$ and the second derivative of $x^{3/2}$ on the positive part of this interval is at least $3\delta^{1/3}/4$. Subtracting the corresponding quadratic makes the function convex, including at zero by continuity. Jensen's inequality gives

$$
1-(\mathbb E h)^2\ge1-(\mathbb E h)^{3/2}
\ge (3\delta^{1/3}/8)\operatorname{Var}(h).
$$

This bounds $(\mathbb E h)^2+\rho^2\operatorname{Var}(h)$ by one. The inequality tensorises by Minkowski's inequality. In detail, for two factors first apply the bound in $x$ to $T_y h$, then use
$\|g\|_{L_y^2(L_x^{3/2})}\le\|g\|_{L_x^{3/2}(L_y^2)}$
and apply the bound in $y$. Iterate over all factors.

At a fixed parameter write $f=1_F$ on the remaining variable coordinates and $I_i=\mathbb E(f|_{x_i=1}-f|_{x_i=0})$, so that the difference $\Delta_i f$ takes values in $\{0,1\}$. Put $I=\sum_i I_i$. Use the orthonormal basis of products of $(x_i-p_i)/\sqrt{p_i(1-p_i)}$ indexed by subsets $S$, with coefficients $\widehat f(S)$. The operator $T_\rho$ on all factors multiplies degree $j$ by $\rho^j$. The coefficient of $\Delta_i f$ at $S\setminus\{i\}$ equals $\widehat f(S)/\sqrt{p_i(1-p_i)}$ when $i\in S$. Thus

$$
\sum_S |S|\widehat f(S)^2
=\sum_i p_i(1-p_i)I_i\le I.
$$

For $L=\lfloor\log k/(24\log(4/\delta))\rfloor$, the sum of squares in degrees above $L$ is at most $I/L$. For degrees $1$ to $L$, counting each nonempty $S$ at least once gives an upper bound

$$
\rho^{-2L}\sum_i p_i(1-p_i)\|T_\rho\Delta_i f\|_2^2
\le (4/\delta)^L\sum_i I_i^{4/3}.
$$

If all $I_i\le k^{-1/4}$, this is at most $k^{-1/24}I\le I/L$ for large $k$. Writing $u=\mu_{p(t)}(F)$, differentiation of the product polynomial in the variable probabilities gives $u'=I$. Hence on every interval of small influences with $0<u<1$,

$$
\frac{d}{dt}\log\frac{u}{1-u}\ge L/2.
$$

Start at $t=\delta$ and move downwards. Whenever a variable has influence at least $k^{-1/4}$, fix it at zero and continue at that same parameter with the restricted event. Such a step drops the probability by $p_i(t)I_i\ge\delta k^{-1/4}$. Between steps the probability cannot increase in the downward direction. There are therefore at most $k^{1/4}/\delta$ steps. The first threshold encountered on a downward interval exists whenever needed, by continuity and finiteness. If the probability vanishes we are done. Otherwise integrating the log odds on the intervening intervals of total length $\delta$, with each restriction also decreasing the odds, gives final probability at most $(r-1)e^{-\delta L/2}$. This is at most the claimed bound for large $k$. $\square$

## 3. A single deletion for all profiles

Fix an integer $m\ge20$, let $\delta=1/m$ and use $c$ from Lemma 3 and $b=1/(8\log(m+1))$. Assume $d\le b\log k$. For any profile $a$ define the grid vector

$$
q_i(a)=
\begin{cases}
0 & a_i=0,\\
\min\{1,\delta(\lceil a_i/(\delta n_i)\rceil+2)\} & a_i>0.
\end{cases}
$$

In particular
$0\le n_i q_i(a)-a_i\le3\delta n_i$.
Leaving zero entries at zero will matter for the transversal estimate.

Let $F$ be the event that the random set contains an edge of $H$, and use $\mu_q$ for independent point probabilities $q_i$ on block $V_i$.

**Lemma 4.** For $k$ sufficiently large depending on $m,r$, there is $D$ of size at most $\sqrt{k}$ such that every profile of density greater than $k^{-c}$ in $H-D$ satisfies
$$
\mu_{q(a)}(F)>1-1/r.
$$
This step does not use $P_r$.

*Proof.* Call a grid vector low when this last strict inequality fails. There are at most $(m+1)^d\le k^{1/8}$ grid vectors. For each low vector separately, apply Lemma 3 with variable probabilities moving from $q_i-\delta$ to $q_i$ on blocks with $0<q_i<1$. We only need grid values that arise from the displayed rounding, so every variable probability lies in $[\delta,1-\delta]$. Blocks with $q_i=0,1$ are fixed. Include in $D$ all the points prescribed for deletion in all these applications, and every block of size less than $k^{2/5}$. Thus
$$
|D|\le m k^{3/8}+d k^{2/5}\le\sqrt{k}.
$$

Fix an occurring profile $a$ with low $q=q(a)$. Use the lower probabilities of Lemma 3 on $V\setminus D$ and include no point of $D$. Monotonicity gives probability at most $(r-1)k^{-2c}$ of containing an edge. On every surviving variable block the expected count is at least
$$
a_i+\delta n_i-m k^{3/8}\ge a_i+\delta n_i/2.
$$
The additional deletions within such a block number at most $m k^{3/8}$, since whole small blocks were removed separately. A fixed-one block contains enough points because $a$ occurs. A fixed-zero block needs none. Chebyshev's inequality and a union bound show that with probability at least $1-4d/(\delta^2 k^{2/5})\ge1/2$ all counts reach their targets. Conditional on this, selecting a uniform $a_i$-subset of the available points in each block gives a uniformly random realisation of $a$ in $V\setminus D$, by symmetry. Its being an edge implies $F$. Thus the profile density is at most $2(r-1)k^{-2c}\le k^{-c}$. $\square$

## 4. Exact transfer at all integer scales

For full profiles, [Plasma AI, Block profile convergence](https://erdosproblems.ai/wiki/research/erdos_644/block_profile_convergence) uses positive-coordinate inflation, keeps zeros and scales to arbitrary integer factors with a transversal estimate. We adapt that framework. For incomplete profiles the extra steps here are the simultaneous density filter and the random map proving that the completed, inflated profiles satisfy the local condition. See also Plasma's [Boolean factor reduction](https://erdosproblems.ai/wiki/research/erdos_644/boolean_factor_reduction) for a distinct use of influence.

Suppose now that $H$ has $P_r$. Use one deletion $D$ from Lemma 4 and let $G$ consist of all edges of profiles of density greater than $k^{-c}$ in $H-D$. We regard $G$ as a family on the original blocks. For each of its profiles put
$$
B_i(a)=\lceil n_iq_i(a)\rceil,\qquad
h_i=\lceil3\delta n_i\rceil+1,\qquad h=\sum_i h_i\le3\delta n+2d.
$$
Thus $a_i\le B_i(a)\le a_i+h_i-1$, and $B_i(a)=0$ when $a_i=0$.

**Proposition 5.** Replace block $i$ by a block of $L n_i$ points for any positive integer $L$. Let $J_L$ be the union of the full profiles $L B(a)$ over profiles of $G$. Then $J_L$ has $P_r$, its edges have size at most $L(k+h)$, and
$$
\tau(J_L)\ge L\big(\tau(G)-h\big).
$$

*Proof.* Suppose $r$ edges of $J_L$ have no transversal of size two. For each original point of $V_i$, independently choose a uniform point of enlarged block $i$. The preimages of the chosen edges then have no two-point transversal, since its image would be one for the original list. Each preimage separately is a product sample with point probabilities $B_i(a)/n_i\ge q_i(a)$. By Lemma 4 and monotonicity each contains an edge of $H$ with probability greater than $1-1/r$. The union bound gives simultaneous success with positive probability. The resulting edges of $H$ cannot have a two-point transversal, contradicting $P_r$.

For the other assertion take a transversal of $J_L$ with sizes $z_i$ in the enlarged blocks. In the original blocks take arbitrary subsets of sizes
$$
s_i=\min\{n_i,\lfloor z_i/L\rfloor+h_i\}.
$$
If an edge of $G$ misses these subsets then $a_i\le n_i-s_i$ in each block. When $a_i>0$, truncation at $n_i$ was inactive. Since $B_i(a)\le a_i+h_i-1$ and $\lfloor z_i/L\rfloor+1>z_i/L$, we have $L B_i(a)\le L n_i-z_i$. The same inequality is automatic for $a_i=0$. This would allow an edge of $J_L$ disjoint from the transversal. Thus the original subsets meet $G$, and $\tau(G)\le\sum_i s_i\le\sum_i z_i/L+h$. $\square$

## 5. The seven-edge bound

We recall the elementary three-edge argument used in [Moreno Ruiz's full-profile bound](https://erdosproblemaday.com/submission/7qu4ti). If $A,B,C\in H$ have empty common intersection and $P_7$ holds, then
$$
\tau(H)\le |A\cup B\cup C|/2+3/2.
$$
Indeed their union is the disjoint union of $A\setminus C,B\setminus A,C\setminus B$. Each part misses one edge, so a pair covering the three edges must use two different parts. Split each part into two halves differing in size by at most one, labelled zero and one. For each of the four binary triples of even sum take the union of the three indicated halves. Every pair from different parts is contained in at least one such union. If none of these four unions hits $H$, add an edge missing each union to $A,B,C$. No pair covers this list, contradicting $P_7$.

If a profile in $G$ satisfies $a_i\le(2/3-3\delta)n_i$ for all $i$, then $q_i(a)\le2/3$. Independently for each original point in block $i$, choose exactly one of the three row-pairs with probability $q_i(a)/2$ each, or no pair with the remaining probability, placing the point in precisely the chosen rows. Each row has law $\mu_{q(a)}$. By Lemma 4, with probability greater than $4/7$ all three rows contain edges of $H$. There is no common point. The union of the rows has expectation at most $3(k+3\delta n)/2$ and variance at most $n$. By Chebyshev's inequality, with probability at least $3/4$ this union is no larger than its expectation plus $2\sqrt n$. The events overlap, so the preceding argument gives
$$
\tau(H)\le 3k/4+(9/4)\delta n+\sqrt n+3/2.
$$

Under Theorem 1's hypotheses choose $m\ge40/\varepsilon$. The preceding inequality is impossible for large $k$. Consequently every occurring profile of $H-D$ with all entries at most $(2/3-3\delta)n_i$ has density at most $k^{-c}$. Within each original block mark any $\lceil(1/3+3\delta)n_i\rceil$ points. Every edge avoiding the marks has counts within these bounds. Together, the marks and $D$ have size at most
$$
(1/3+3\delta)n+d+\sqrt k\le(3/4+\varepsilon/2)k.
$$
Adding a transversal of the indicated sparse profiles of $H-D$ would cover $H$, proving Theorem 1.

## 6. Existence of the restricted limits

Let $g_0(k)$ denote the full-profile maximum with Theorem 2's budgets. It is at most $g(k)$ since deleting points in full profiles leaves all surviving profiles full. Both ratios are bounded by $C$, and their liminfs are positive. Indeed, take all $k$-subsets on $\lfloor(1+\alpha)k\rfloor$ points with $0<\alpha<\min(C-1,1/(r-1))$. Any $r$ such sets have a common point by the union bound on their complements. Their transversal number is $\lfloor(1+\alpha)k\rfloor-k+1$.

Write $w=\limsup g(k)/k$. Take a subsequence attaining this limsup, and for now fix $m$ large enough that $3\delta C<w/4$. For sufficiently large $k$ on the subsequence, $d(k)\le b\log k$ and $\eta(k)<c$. Apply Lemma 4 to a maximiser. Every occurring profile of $H-D$ qualifies, so $G=H-D$ and $\tau(G)\ge g(k)-\sqrt k$. Put $K=k+h$. On this subsequence $n>K$ for large $k$, since $n-k+1\ge g(k)$ and $h\le3\delta Ck+2d(k)$.

Freeze this seed $k$. For every sufficiently large target rank $s$ let $L=\lfloor s/K\rfloor$. Then $Ln\ge s$, $Ln\le Cs$ and $d(s)\ge d(k)$ by the hypothesis on the block budget. Take all $s$-subsets of the enlarged ground set containing an edge of $J_L$. They form a union of full profiles with $P_r$, since a transversal of one chosen contained edge per row also hits the rows. Their transversal number equals
$$
\min\{\tau(J_L),Ln-s+1\}.
$$
Indeed either hitting all contained edges or leaving fewer than $s$ points suffices. Otherwise a missed edge can be extended in the remaining points since every edge has size at most $LK\le s$.

Using $n-K\ge g(k)-h-1$, Proposition 5 now gives
$$
\liminf_{s\to\infty}g_0(s)/s\ \ge\frac{g(k)-\sqrt k-h-1}{k+h}.
$$
First send $k$ to infinity on the subsequence and then $m$ to infinity. This gives $\liminf g_0(s)/s\ge w$, proving both limit statements.

For $r=7$, $C\le9/4$, Theorem 1 excludes any asymptotic upper coefficient above $3/4$ in this class. Also $n-k+1$ always bounds the transversal number. To attain the lesser coefficient take the complete layer on
$$
n=\min\{\lfloor Ck\rfloor,\lceil 7k/4\rceil-1\}
$$
for large $k$. In any list of seven edges some point is in at least five by $7k>4n$, and the at most two remaining edges intersect because $n<2k$. This gives $P_7$ and proves the claimed values.

For a deterministic non-full example attaining the same coefficient, partition the ground set into two nearly equal auxiliary parts and keep the edges meeting the first part in an even number of points. Use a single block for Theorem 2. A set of $k+1$ available points meets both auxiliary parts since $n<2k$ and each part has size at most $k$. Removing an appropriate point gives even parity, so the transversal number is at least $n-k$. After any permitted deletion the two auxiliary parts have sizes $n/2+o(k)$. A uniformly sampled $k$-set can be generated by first selecting $k-1$ points and then a final point uniformly from the remainder. For each auxiliary part the number left has expectation $(n-k)/2+o(k)$ and variance $O(k)$, by the hypergeometric variance formula (or negative covariance between distinct membership indicators). With probability tending to one both parts thus have at least a third of the remaining points. Either required parity then has conditional probability at least $1/3$, giving the density hypothesis for some $\eta(k)\to0$. This example has full profiles under a different partition.

Here is an example where **no** partition into $o(k)$ blocks gives full profiles. On the same ground set, include each $k$-set independently with probability $p=1/\log k$, for large $k$. The local property is inherited. With probability tending to one the following hold simultaneously.

* Every deletion of at most $\sqrt k$ points leaves density at least $p/2$ on the surviving layer. Indeed the number $N$ of available $k$-sets is exponential in $k$, since $n/k$ tends to a constant strictly above one. The probability of density below $p/2$ is at most $4/(Np)$ by Chebyshev's inequality, and there are only $\exp(o(k))$ such deletions.
* Every $(k+2)$-set contains an edge, because $2^n(1-p)^{\binom{k+2}2}=o(1)$. Thus $\tau(H)\ge n-k-1$.
* No transposition preserves the family. For any two points the transposition exchanges $\binom{n-2}{k-1}$ disjoint pairs of potential edges. The probability all pairs agree is $(1-2p(1-p))^{\binom{n-2}{k-1}}$, so a union bound over the pairs of points suffices.

Here the one-block density condition holds with $\eta(k)=\log(2\log k)/\log k$. Full profiles on any partition with a nonsingleton block would force a transposition symmetry.

The general gap is explicit. The proof transfers dense profiles only. Sparse surviving profiles can in principle carry linear transversal number, and no bound ruling this out for arbitrary $P_7$ families is proved here. For a restricted class we can remove the ground-set bound as follows.

## 7. Removing the ground-set bound

**Theorem 6.** Drop the bound $n\le Ck$ from Theorem 2, allowing arbitrary finite ground sets. Keep the deletion and density hypothesis and let the positive integer block budget $d=d(k)$ be fixed or tend to infinity. Suppose
$$
d\log(2d)=o(\log k),\qquad \eta(k)d\log(2d)\longrightarrow0.
$$
Then the extremal ratio still has a positive limit equal to the full-profile limit with this same block budget and unrestricted finite ground sets. In particular any fixed number of blocks and any $\eta(k)\to0$ are allowed. For $r=7$ and at most three blocks the limit is $3/4$, using the three-block bound of [Juan Camilo Osorio Oviedo](https://erdosproblemaday.com/submission/vbwuhy) for full profiles.

**Proof.** Write $g,g_0$ here for the two maxima without a ground-set bound. They exist since $\tau\le2k$ for every such family. Indeed the union of a maximal collection of pairwise disjoint edges is a transversal and there cannot be three disjoint edges. The complete layers of Section 6 give a positive lower bound on both ratios.

Put $R=\min(\log k,1/\eta(k))$ with the reciprocal interpreted as infinity when $\eta(k)=0$. We can choose integers $m\ge20$ with
$$
d=o(m),\qquad m\log(4m)=o(R).
$$
For example take $m=\lceil d\sqrt{R/(d\log(2d))}\rceil$ for large $k$. Writing $x=R/(d\log(2d))\to\infty$ bounds the ratio $m\log(4m)/R$ by $O((1+\log x)/\sqrt x)$.

Use $\delta=1/m$ and the constants in Lemmas 3 and 4. Here is why the proofs still apply along this varying sequence. We have $m=O(\log k)$, $d\log(m+1)=o(\log k)$ and $c\log k\to\infty$ with $\eta(k)=o(c)$. The Fourier cutoff $L$ in Lemma 3 tends to infinity, $k^{-1/24}\le1/L$ eventually, and $\delta L/2\ge 2c\log k$. At most $mk^{1/4}$ points are deleted per low grid vector. In Lemma 4 the grid has at most $k^{1/8}$ entries, $m k^{3/8}+d k^{2/5}\le\sqrt{k}$, $m k^{3/8}\le\delta k^{2/5}/2$ and $4d/(\delta^2k^{2/5})=o(1)$. The last factor $2(r-1)$ is absorbed by $k^c$. In particular no estimate takes a union bound over the number of vertices. Apply these lemmas to a maximiser. As before all profiles of $G=H-D$ pass the filter.

The cost $h$ in Proposition 5 could be arbitrarily large on such a ground set. Instead, for the target of the transfer only, use
$$
n_i'=\min(n_i,5k),\quad n'=\sum_i n_i',\quad B_i'(a)=\lceil n_i'q_i(a)\rceil,\quad
h_i'=\lceil3\delta n_i'\rceil+1,\quad h'=\sum_i h_i'=o(k).
$$
Indeed $h'\le15\delta dk+2d$. We still have $B'_i(a)\le a_i+h'_i-1$, by $q_i(a)\le a_i/n_i+3\delta$, and $B'_i(a)$ is positive exactly when $a_i>0$.

For any positive integer scale $L$, take all realisations of the profiles $LB'(a)$ on blocks of sizes $Ln_i'$. The random map in Proposition 5 now sends each of the **original** points of a block independently into the corresponding capped and scaled block. The probabilities $B_i'(a)/n_i'\ge q_i(a)$ prove $P_r$ in precisely the same way. All edges have size at most $L(k+h')$.

A transversal of size at least $2Lk$ already satisfies the desired lower bound $L(\tau(G)-h')$. For a smaller transversal there are more than $3Lk$ free points in every block with $n_i>5k$. This accommodates every required count there because $LB_i'(a)\le L(k+15\delta k+1)<3Lk$. Choose no points from these original blocks in the pullback of the transversal. In every other block use the same sizes $s_i$ as in Proposition 5 with $h'_i$ in place of $h_i$. A missed original edge would then allow a disjoint realisation in every target block. This proves the claimed transversal bound.

Finally $n'-k+1\ge g(k)$ by the usual bound if no block was capped and by $n'\ge5k$ and $g(k)\le2k$ otherwise. Freeze a sufficiently large seed on a limsup subsequence, now with $K=k+h'$. Since $n'>K$, the rank extension of Section 6 works for every sufficiently large target rank, giving
$$
\liminf_{s\to\infty}g_0(s)/s\ \ge\frac{g(k)-\sqrt{k}-h'-1}{k+h'}.
$$
Taking $k$ to infinity proves the assertion. For $r=7$ with at most three blocks, the cited full-profile theorem gives $\tau\le\lfloor3k/4\rfloor+2$ (split blocks further if necessary). The complete-layer lower example in Section 6 gives the reverse limiting inequality. This last identification uses Osorio Oviedo's theorem. The transfer itself uses no such bound.
