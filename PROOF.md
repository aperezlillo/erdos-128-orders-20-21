# A sixteen-line block and exact unit distances through 14d − 10 points

**aperezlillo · Partial result on [Erdős #1085](https://erdosproblemaday.com/problem/1085)**

Let $E_d(n)$ be the minimum number of unordered pairs at distance different from one in a set of $n$ distinct points in $\mathbb R^d$. Thus the unit-distance maximum is $\binom n2-E_d(n)$. Short distances are allowed.

**Theorem.** For odd $d\ge33$,
$$
\begin{aligned}
 E_d(n)&=24n-162d+88 &&(12d-8\le n\le13d-9),\\
 E_d(n)&=25n-175d+97 &&(13d-9\le n\le14d-10).
\end{aligned}
$$
Both formulas hold on the sphere of radius $1/\sqrt2$ for all odd $d\ge3$. The previous exact interval ended at $13d-11$, so the extension gives $d+1$ additional sizes per dimension. For unrestricted points we also obtain
$$
 E_{27}(n)=20n-115\cdot27+54\quad(266\le n\le290),
 \qquad E_{29}(340)=126\cdot29-104,\qquad E_{29}(341)=126\cdot29-80.
$$
This leaves the general problem open.

We cite the following previous notes, which build on [Angaisb_, d665kx](https://github.com/Angais/erdos-lean/blob/f1356aa2a2509d75e9e70e586bbc0bf85c4fab8a/notes/1085/README.md).

* [P, initial intervals](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/080fa7f799b1175244035c5e0b420d3363dfcc2d/PROOF.md)
* [Q, closing the gap](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/53e4931c7755e2304bf5337aa522d48296177271/PROOF.md)
* [R, six almost full bases](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/d59418974b958297b3cb400dcc80f74b0c9d3668/PROOF.md)
* [D, lower dimension thresholds](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/eaae4f624e42c00cafe1e2cae1be361d32602194/PROOF.md)
* [E, the slope 24 estimate](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/1a10c308108ccec83af374ae47c048df2688507d/PROOF.md) including its [size proposition](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/1a10c308108ccec83af374ae47c048df2688507d/SIZE.md).

## 1. The line inequality

Join **nonorthogonal** pairs in a family of $b$ distinct lines through zero, and let $a$ count its edges. For odd $d\ge1$ we claim
$$
 a\ge12b-42d+23. \tag{1}
$$
Dimension one is direct. In higher odd dimensions delete vertices of current degree at least twelve. Each restoration preserves (1). By [E, size proposition] the remainder has $b=6d-j$ for $j\ge3$. At $j=3$ we have $a\ge30d-13$ by [R, (3)], and at $j=4$ we have $a\ge30d-25$ by [Q, §§1–3]. Both suffice. At $j\ge5$, [P, (3)] gives $a\ge30d-10j+14\ge30d-12j+23$.

Consequently any family of maximum degree at most twelve in odd dimension has $b\le7d-4$, by $a\le6b$ and integrality. Its capacity for edges to other vertices in a larger graph of the same degree bound is at most
$$
 12b-2a\le12(7d-b)-46. \tag{2}
$$
In arbitrary dimension $h$ maximum degree twelve implies $b\le7h$. Indeed, partition into seven classes minimizing internal edges. Each vertex sees at least as many in each other class as in its own, so internal degrees are at most one. Every class is therefore linearly independent, being made up of mutually orthogonal blocks of one or two distinct lines.

## 2. Equality at $7d-4$ is impossible

Suppose equality in (1) with $b=7d-4$, in the smallest possible odd dimension. The maximum degree is at most twelve by applying (1) after any single deletion. Here $a=42d-25$. Dimension one is immediate.

### The case $d=3$

There would be seventeen lines and $\binom{17}2-101=35$ perpendicular pairs. In this paragraph edges denote **perpendicular** pairs. The graph has minimum degree four and no four-cycle, since two lines have at most one common perpendicular. Counting nonbacktracking two-step paths from a vertex of degree $D$ gives $3D\le16$. Thus exactly two vertices have degree five and the rest degree four.

The [finite check](ortho17.py) uses the sign test of [R, finite lemma]. Label a degree-five vertex 0, with neighbors 1 through 5. They induce a matching of size $t\le2$, as a path of length two would close a four-cycle. Each of the remaining eleven vertices sees at most one of these five. The required edges to those eleven number at least $15-2t$, so $t=2$, each of the five has degree four and each remaining vertex sees exactly one of the five. Pair 1 with 2 and 3 with 4. Assign the remaining vertices in consecutive groups of sizes $2,2,2,2,3$ to the five. Up to permutation of the matched pairs and of vertices within them and within groups, the second degree-five vertex can be taken to be 6 or 14.

For a vertex still requiring neighbors try every subset of the required size among available nonneighbors, forbidding any pair of its neighbors, old and new or both new, from already having a common neighbor. This prevents exactly the new four-cycles. For each triangle of a completed graph take its three lines as coordinate axes. Every other line has a sign triple with zeros exactly at its neighbors among the axes. Orient it so its first nonzero sign is positive. Along any edge between two other lines the coordinatewise products of their signs must either all be zero or include both signs. The program tries all such assignments by recursion and rejects the graph if any triangle admits none. Of 288 completed graphs, with possible isomorphic repetitions, none survives.

### Planes containing at least six members

Now $d\ge5$. Suppose a plane $P$ contains $k\ge6$ members, counting all of them. Write $X$ for the $q$ other lines not orthogonal to the plane and $Y$ for the rest. Put $t=k+q$. Each member of $X$ sees at least $k-1$ on the plane, and each on the plane sees at least $k-2$ others there. Thus
$$
 k\le14,\qquad q(k-1)\le k(14-k),\qquad
 t\le14+\lfloor(14-k)/(k-1)\rfloor\le15.
$$
The deficit $m=7(d-2)-|Y|=t-10$ is at least four by §1. Each member of $X$ sees at least $7-m$ members of $Y$, since those perpendicular to it lie in dimension $d-3$. By (2), $q(7-m)\le12m-46$. For $m=4$ this forces $q=0$. At $m=5$ we have $t=15$, forcing $k\le7$, so $q\ge8$ and $2q>14$, impossible. Thus $k=14$ and the plane is isolated. Each member there has its unique perpendicular partner by the degree bound. Removing this plane and its 84 edges gives the same equality in dimension $d-2$, a contradiction.

### Small planes

Suppose then every plane contains at most five members. As in [Q, §2], choose $I$ maximizing $3|I|-2a(I)$. Removal or insertion of one line shows that internal degrees are at most one and every exterior line sees at least two members of $I$. Thus $I$ is independent in the linear algebra sense. Let $p=a(I)$, and let $Z$ sum the sizes of exterior supports (neighbors in $I$) minus two per exterior line. Apply [P, (3)] to the exterior lines to get
$$
 12b-42d+23\ge12(b-|I|)-30d+14+Z+p.
$$
Hence $I$ is a basis. For its total deficiency $D_I$ from degree twelve we have
$$
 0\le D_I=8-2p-Z.
$$

A line of support two is ordinary. The remaining exterior lines contribute at most $3Z$ incidences. Use the orthogonal decomposition of $I$ into singletons and $p$ pairs. For each block $i$ let $R_i$ count ordinary lines touching it, counting each once. They are either internal to a pair or links joining two blocks. We recall the local arguments of [Q, §2] with the degree bound increased to twelve.

* Links between two paired blocks are impossible. Replacing a support position in one pair by the link preserves the objective but creates internal degree two at the other pair.
* For singletons $i,j$ the multiplicity $r$ of their link group is at most three by the plane bound. For a pair and a singleton it is at most eight, since each of the two support types lies in a plane with the singleton. Within a mixed support type all members see each other. Otherwise replacing the paired support position by one of two perpendicular members leaves the other with just one neighbor in a maximizing set. Each member is perpendicular to at most one of the other type, by its nonzero projection to the other type's plane.
* A link sees every ordinary line meeting just one of its two blocks. At a shared pair its projection is perpendicular to the unused basis member. An internal ordinary line is distinct from that basis member, and the two possible projections of links to that pair are nonorthogonal. Counting the two basis neighbors, $R_i+R_j-2r$ links or internal lines touching just one block and at least $r-2$ members inside the group gives $R_i+R_j\le12+r$. For singleton links the right side is at most fourteen after refinement. At $r=3$ one of the three sees both the others since perpendicularities form a matching.
* For a paired block $A$ put $x=R_A$ and let $c\le3$ count its internal ordinary lines. Thus $x\le12$ by the link bound and $R_j\ge r$ at any linked singleton. When $c>0$, $x\le11$ since an internal line sees the two basis members and all $x-1$ other ordinary lines at the block. Indeed no perpendicular pair in this plane is possible by maximality of the objective.

Each paired block therefore requires at least $22-x-c\ge8$ units from the basis deficiency and the incidences of nonordinary exterior lines together. Hence
$$
 8p\le D_I+3Z=8-2p+2Z\le24-6p,
$$
so $p\le1$.

Write $S=\sum R_i$ over singletons. If $p=0$, then $S\ge12d-8-2Z\ge12d-24$. Summing the bound fourteen over links with multiplicity gives $S^2/d\le\sum R_i^2\le7S$, impossible since $d\ge5$.

For $p=1$ we have $Z\le6$ and $S\ge12d-8-2Z-x-c\ge12d-34$. There are $x-c$ mixed links, each with endpoint sum at most twenty. Summing the bounds as before gives
$$
 S^2/(d-2)+x(x-c)\le7(S-x+c)+20(x-c).
$$
But $S/(d-2)\ge12-10/(d-2)\ge26/3$ and $S\ge26$. Hence $S(S/(d-2)-7)\ge130/3>169/4\ge(13-x)(x-c)$, a contradiction. This completes the exclusion.

## 3. Spherical bounds and construction

On the sphere of radius $1/\sqrt2$ centered at zero, exceptional pairs are nonorthogonal. For their number $e$, [E, §1] already gives $24n-e\le162d-88$. To bound $25n-e$ add the antipode of an unpaired point if its exceptional degree is at most 24, and delete the point otherwise. This never decreases the score. At completion the score is $49b-4a$ on antipodal directions. Delete lines of degree at least thirteen, increasing the score. Then $b\le7d-4$ by §1. For $b\le7d-5$ we have $49b-4a\le b+168d-92\le175d-97$ by (1). At $b=7d-4$ the strict improvement in §2 saves four units of score and suffices.

In a three-dimensional block let a triple $(x,y,z)$ stand for the direction $(x,\sqrt2 y,z)$. Use the following sixteen triples
$$
\begin{gathered}
 (1,0,0),\ (0,1,0),\ (0,0,1),\ (0,3,2),\ (0,1,\pm2),\\
 (\pm1,0,1),\ (-2,\pm1,0),\ (\pm1,-1,3),\ (1,\pm1,\pm1)
\end{gathered}
$$
with independent signs. They give 31 perpendicular pairs. The two triples $(0,3,2)$ and $(1,-1,3)$ are perpendicular and each has three perpendicular partners in the full list. These assertions are also checked by integer products in [check.py](check.py).

Temporarily omit those two and take both orientations of the other fourteen lines, scaled to the specified sphere. There are 26 perpendicular pairs among the fourteen lines, giving 274 exceptions among the 28 points. In each of $(d-3)/2$ orthogonal complementary planes take six disjoint quarter-turn orbits as in [E, §1], contributing 252 exceptions per plane. This gives $12d-8$ points and $126d-104$ exceptions. Add one point on each omitted line and two perpendicular points of a fresh orbit in each plane. These $d-1$ additions are mutually orthogonal and each costs 24 exceptions, reaching $13d-9$. Add their antipodes one at a time at cost 25 each, reaching $14d-10$. This attains both bounds throughout.

## 4. Unrestricted point sets

For slope $L$ delete points of exceptional degree at least $L$ until none remains, without decreasing $Ln-e$. For $L=24$ the unrestricted bound is already in [E, §2]. At slope 25 for $d\ge47$ the basic nonspherical estimate of [P, §§9–10] gives $Ln-e\le26\cdot599(d+2)/94<175d-97$. We exclude a nonspherical remainder with $Ln-e\ge S=Cd-A$ in the following cases.

| $L$ | $C$ | $A$ | odd $d$ |
|---|---|---|---|
| 20 | 115 | 54 | 27 |
| 23 | 150 | 80 | 29 |
| 25 | 175 | 97 | 33 to 45 |

Here nonspherical means not contained in any sphere of radius $1/\sqrt2$. We use the notation and filters (1) and (3) of [D, §1] and the component count of [E, §2]. We give a sharper replacement for [D, (2)].

Write $M_{ij}=1-\|x_i-x_j\|^2$. As in [D], its rank is at most $R=d+2$ and any three or fewer columns are independent. Let $w_i=L-1-\deg i$ for exceptional degrees. Write $D=\sum w_i$, so $2(Ln-e)=(L+1)n+D$. Take the greedy row basis $B$ of largest weights first, with total weight $W$ and maximum weight $M_*$.

At a nonempty threshold $I=\{i:w_i\ge t\}$, $1\le t\le L-1$, put $J=I\cap B$, $b=|J|$ and $s=|I|$. These rows of $J$ span the rows of $I$. By [D, §1] applied to $J$ itself, the principal matrix on $J$ has rank at least $b-1$. Indeed any kernel vector of coordinate sum zero, extended by zeros, has quadratic form zero. The squared-distance identity then gives zero weighted sum of point vectors, hence its matrix product is constant and thus zero, contrary to independence unless the vector vanishes.

Choose spanning columns on rows $I$, using at least $b-1$ from $J$ and retaining a largest-weight column in $J$. This is possible since its diagonal is one. A selected column $i\in J$ has at most $L-w_i$ entries. If a replacement is needed, the extra column has at most $L-1$ entries, by its weight if in $I$ and its missing diagonal otherwise. Thus the entry bound $(L-1)b$ is reduced by at least $P_t$, the sum of $w_i-1$ on $J$ omitting its second largest weight if present. In the case $b=1$ the sole column is retained.

By the entry count of [D, §1],
$$
 (2L-3)s\le (L-1)^2 b-(L-2)P_t.
$$
Indeed, if $p_1,p_2$ count restricted rows of supports one and two, then $p_2\le(L-1)(b-p_1)$ by triple independence. Combine the two lower bounds $2s-p_1$ and $3s-2p_1-p_2$ for the entries with coefficients $L-3$ and one. Use a fixed tie order throughout the thresholds. Summing $P_t$ gives the sum of $w_i(w_i-1)$ over $B$ except the second largest weight. The remaining weights after the two largest sum to at least $x=\max(0,W-2M_*)$. Balancing them on $R-2$ positions, padding with zeros, gives for $x=q(R-2)+h$, $0\le h<R-2$,
$$
 D\le \left\lfloor\frac{(L-1)^2W-(L-2)[M_*(M_*-1)+(R-2)q(q-1)+2hq]}{2L-3}\right\rfloor. \tag{3}
$$

The script [check.py](check.py) uses the same loops as [E, §3], additionally trying every integer $\lceil W/R\rceil\le M_*\le\min(W,L-1)$ and replacing [D, (2)] by (3). For clarity $z$ denotes the sum of the positive excesses over two of column supports on $B$. For each surviving $z$ take the largest surviving $W$ and $M_*$ separately, denoted $U$ and $M_0$, and the smallest surviving lower bound $N$ on $n$. As in [E] try every partition of totals through $z$ into positive component excesses $m=(c-2)_+$ with $\sum_{m>0}(m+2)\le R$.

For an exterior column of support at most two, let $u$ count basis rows in its row representation. For $a=L-2$, [E, §2, (1)] bounds the sum of the quantities $t_i$ there on these rows below by
$$
 f(u)=\max\left((u-1)a-1-3\binom u2,\ (u-2)a-2-2\binom u2\right).
$$
Since $t_i-w_i\ge0$ and their total is at most $3z-2\sum m$ by [E, §2], we can omit from $3\le u\le4+m_1+m_2$ all values with
$$
 f(u)>\min(U,uM_0)+3z-2\sum m.
$$
Here $m_1,m_2$ are the largest two excesses, padded with zeros. If none remain we have a contradiction since $N>R+z$, checked in the script. Otherwise put $F$ equal to the minimum remaining $f(u)$. This is positive in every tested case. The left side of [E, §2, (2)] must not exceed the right, but the calculation gives
$$
 (N-R-z)F>2a(U+3z-2\sum m)+\sum_m b_m(am-b_m),\qquad
 b_m=\min(F,\lfloor am/2\rfloor).
$$
See [expected.txt](expected.txt) for the least differences. This finishes the nonspherical exclusion.

The spherical bounds and constructions at slopes 20 and 23 are [P, §9] and [R, §§4–6]. For the value at $12d-7$ in dimension 29 apply the restoration argument of [R, §6] unchanged, since we excluded even nonspherical equality at slope 23 and $(12d-9-25)/2>23$. Together with §3 this proves the theorem. $\square$

The proof and computations were developed with OpenAI Codex under user direction. No formal certification, human verification or priority is claimed.
