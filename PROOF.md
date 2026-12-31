# Closing the two-pair gap in odd dimensions

**aperezlillo · 31 December 2026 · follow-up to [i7s58w](https://erdosproblemaday.com/submission/i7s58w), a partial result on [Erdős #1085](https://erdosproblemaday.com/problem/1085)**

Let $E_d(n)$ be the minimum number of unordered pairs at distance different from one among $n$ distinct points in $\mathbb R^d$, so the maximum number of unit distances is $\binom n2-E_d(n)$. Short distances are allowed.

**Theorem.** For every odd $d\ge35$ and $11d-7\le n\le12d-10$,
$$
 E_d(n)=21n-126d+61 .
$$
The same formula holds in every odd dimension $d\ge3$ in this interval for the minimum restricted to a sphere of radius $1/\sqrt{2}$. In the same respective ranges we also prove $E_d(12d-9)=126d-127$. The unrestricted result together with the previous note thus gives exact values throughout $6d-3\le n\le12d-9$ for odd $d\ge35$.

We cite [our previous note at 080fa7f](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/080fa7f799b1175244035c5e0b420d3363dfcc2d/PROOF.md) as [P]. In particular [P, §8, (3)] proves for $b$ distinct lines through zero in odd dimension $d\ge3$, with $a$ nonorthogonal pairs,
$$
 a\ge 10b-30d+14. \tag{3}
$$
This numbering matches [P]. A clarification to [P, §8] in the rank-two case of the seven-clique argument is that the 21 edges leaving the clique require at least three outside neighbors since any one sees at most seven clique members. The present proof uses (3), the construction and the nonspherical estimates of [P], in turn based on [Angaisb_, d665kx](https://github.com/Angais/erdos-lean/blob/f1356aa2a2509d75e9e70e586bbc0bf85c4fab8a/notes/1085/README.md).

The new step is to show that **equality in (3) is impossible at $b=6d-4$ and $6d-3$**. In any equality case the maximum nonorthogonality degree is at most ten, by applying (3) after any single deletion. We first rule out large planar blocks in a minimal example, then force such a block by counting supports in a special basis. We say that a line sees another if they are nonorthogonal.

## 1. Capacities and large planes

Use the graph joining nonorthogonal pairs of distinct real lines through the origin. Write $a$ for its edge count and $b$ for its size. Assume throughout that the maximum degree is at most ten.

**Size and capacity.** A set $F$ of such lines in dimension $h$ has size at most $6h$. Indeed, partition it into six classes minimizing the number of internal edges. Each member has internal degree at most one by the moving argument of [P, §1]. Each class consists of mutually orthogonal blocks of one or two distinct lines, and hence is linearly independent. Write $u=6h-|F|$. The capacity
$$
C(F)=\sum_{x\in F}(10-\deg_F x)=10|F|-2a(F)
$$
bounds the number of edges from $F$ to all other lines. We have
$$
 C(F)\le 12u,\qquad C(F)\le 10u-28\quad(h\text{ odd}).
$$
For the first bound, extend any one class to a basis of the span, of dimension $h'\le h$, using members of $F$. Among the columns of inner products with this basis, at most $h'$ are supported at one position since the lines are distinct, and none has empty support. Therefore
$$
 \sum_{x\in B}(1+\deg_F x)\ge 2|F|-h',\qquad
 \sum_{x\in B}(10-\deg_F x)\le 12h'-2|F|\le 2u.
$$
The sum on the class is at most that on the basis by nonnegativity. Sum over the six classes. The second bound is (3) directly for odd $h\ge3$, and also holds in dimension one, where $|F|\le1$. In particular $u\ge3$ in odd dimension. Finally, a line outside $F$ with nonzero projection onto the ambient $h$-space sees at least $6-u$ members of $F$, since its perpendicular hyperplane contains at most $6(h-1)$ of them.

**Dimension three.** There is no example with $b=14$ and $a=64$, or with $b=15$ and $a=74$. To see this, view the lines as points of the real projective plane. Write $t_j$ for the number of projective lines containing exactly $j$ of these points, for $j\ge2$. The points are not collinear by the size bound in dimension two. Melchior's inequality gives
$$
 t_2\ge3+\sum_{j\ge4}(j-3)t_j.
$$
For completeness, dualize to the arrangement of $b$ projective lines. It is not a pencil. The induced cell decomposition has $V=\sum_j t_j$, $E=\sum_j j t_j$ and $F=1+E-V$ by Euler's formula. Every face has at least three sides, as distinct projective lines meet only once, and each line meets the rest in at least two points. Thus $3F\le2E$, proving the inequality.

For each of our original points its perpendicular projective line contains $h_i=b-1-\deg i\ge b-11$ points. These $b$ projective lines are distinct, and $\sum h_i=b(b-1)-2a$. For $b=14$ the sum is $54$, and for $b=15$ it is $62$. Every $h_i$ is at least three. Consequently
$$
 3+\sum_i(h_i-3)\le t_2\le \binom b2-\sum_i\binom{h_i}2,
$$
the upper bound using uniqueness of the line determined by each pair of points. Balancing integers minimizes the sum of binomial coefficients. For $b=14$ its minimum is $12\cdot6+2\cdot3=78$, and for $b=15$ it is $13\cdot6+2\cdot10=98$. This gives $15\le t_2\le13$ and $20\le t_2\le7$, respectively.

**Large planes.** Let $d\ge3$ be odd, $b=6d-\delta$ with $\delta\in\{3,4\}$ and $a=10b-30d+14$. If a plane $P$ contains $k\ge6$ of the lines, then it is orthogonal to every line outside it. Thus such a plane cannot occur in a connected example. Here $k$ counts *all* the lines contained in $P$.

By the dimension-three exclusion take $d\ge5$. Suppose the set $X$ of lines outside $P$ not perpendicular to it is nonempty. Put $q=|X|$, $t=k+q$, and let $Y$ be the remaining lines, all in $P^\perp$. Each member of $X$ sees at least $k-1$ of the $k$ lines in $P$, and each member in $P$ sees at least $k-2$ others there. Thus
$$
 q(k-1)\le k(12-k),\qquad
 t\le12+\left\lfloor\frac{12-k}{k-1}\right\rfloor\le13.
$$
In particular $t=13$ requires $k=6$. Write $m=6(d-2)-|Y|=t+\delta-12\le5$. As $d-2$ is odd, $m\ge3$. The number of edges between $X$ and $Y$ lies between $q(6-m)$ and $10m-28$ by the capacity bounds. Hence $m=3$ is impossible, so $t\ge12$.

Let $U\subset P^\perp$ be the span of the projections of $X$ there, of dimension $s\ge1$. Let $Y_1$ be the $l$ members of $Y$ seeing $X$ and put $Y_0=Y\setminus Y_1$. The latter lines lie in $(P+U)^\perp$, in dimension $d-2-s$. Choose $s$ members of $X$ whose projections form a basis of $U$. Between them they see every member of $Y_1$, and each sees at most $11-k\le5$ members of $Y_1$. Thus
$$
 l\le 5s,\qquad u=6(d-2-s)-|Y_0|=m+l-6s,\qquad 0\le u\le m-s\le5-s.
$$

Suppose first $s\ge2$. At least $2l-5s$ members of $Y_1$ see exactly one of the chosen $s$ members, by counting incidences with the basis. At most $s$ of these can lie inside $U$, since for each singleton support there is only one possible line in $U$. Consequently at least $2l-6s$ of the lines in $Y_1$ have nonzero projection onto $(P+U)^\perp$. Each of these sees at least $6-u$ lines in $Y_0$.

If $s$ is even, $d-2-s$ is odd so $u\ge3$, forcing $s=2$, $u=3$, $m=5$ and $l=10$. Thus at least eight lines see at least three members each of $Y_0$, although $C(Y_0)\le2$. If $s\ge3$ is odd, then $u\le2$, and $l\ge6s-m$ gives $2l-6s\ge6s-10\ge8$. Thus at least eight lines see at least four members each of $Y_0$, although $C(Y_0)\le24$. If $d-2-s=0$ the existence of even one line with nonzero projection there is already impossible.

It remains that $s=1$. All members of $X$ lie in the same three-space $P+U$, and each sees all $l$ members of $Y_1$. Every member of $X$ has at least
$$
 (q-1)+(k-1)+l-10=t+l-12
$$
orthogonal partners in $X$. Since $u=m+l-6\ge0$, we have $l\ge6-m$.

In the orthogonality graph of distinct lines in three-space any two vertices have at most one common neighbor. Thus minimum degree three implies $3q\le\binom q2$, and $q=7$ would force every degree equal to three, impossible by parity. As $q=t-k\le7$, we obtain $t+l-12\le2$. Since $m=t+\delta-12$, this implies
$$
 18-t-\delta\le l\le14-t.
$$
It follows that $\delta=4$, $l=14-t$ and $u=0$. Now $C(Y_0)=0$ and $Y_0$ spans $(P+U)^\perp$ by the size bound. Therefore every member of $Y_1$ lies in $U$, so $l\le1$. In fact $t=13$ and $l=1$. The fourteen lines in $P+U$ are orthogonal to $Y_0$, which has $6(d-3)$ members and $30(d-3)$ edges. The assumed equality gives exactly
$$
 10(6d-4)-30d+14-30(d-3)=64
$$
edges on these fourteen lines, contradicting the dimension-three exclusion.

If needed, an isolated plane of $k$ lines can be deleted while preserving equality and the permitted deficits. Indeed its edge count is at least $\binom k2-\lfloor k/2\rfloor\ge10k-60$, with equality possible only for $k=10,11,12$. Apply (3) to the remainder in odd dimension $d-2$ and add the two inequalities. Equality is forced in both, so the new deficit $\delta'=\delta+k-12$ is at most $\delta$ and at least three by the odd capacity bound. In particular only $k=11,12$ can occur under these hypotheses.

## 2. Small planes and a basis with few pairs

Assume a counterexample of smallest odd dimension. By §1 we have $d\ge5$ and every plane contains at most five of the lines. In the nonorthogonality graph choose a subset $I$ maximizing $3|I|-2a(I)$, where $a(I)$ counts internal edges. As in [Angaisb_, Lemma 1], removing or adding one vertex shows that the internal degree in $I$ is at most one, and that every member of its complement $W$ has at least two neighbors in $I$. Thus $I$ consists of mutually orthogonal blocks, each a singleton or two distinct nonorthogonal lines, so it is linearly independent. Call the latter blocks pairs and write $p=a(I)$.

Define the support of $w\in W$ as its neighbors in $I$. Write $X$ for the sum of support sizes minus $2|W|$. Using $a(W)\ge8|W|-20d+9$ from [P, §6, (2)] gives
$$
 10b-30d+14=a(W)+2|W|+X+p\ge10(b-|I|)-20d+9+X+p.
$$
Hence $10(d-|I|)+X+p\le5$. In particular $I$ is a basis and $X\le5-p$. Call the members of $W$ of support size two ordinary, and all others exceptional. Put
$$
 D_I=\sum_{i\in I}(10-\deg i)=2\delta-2p-X,\qquad
 H=\sum_{w\text{ exceptional}}|\operatorname{supp}w|\le3X.
$$
The first identity counts edges between $I$ and $W$ and uses $b=6d-\delta$. The second holds because every exceptional member contributes at least one unit to $X$.

**Ordinary incidences.** The decomposition by blocks is orthogonal. An ordinary member supported at two singleton positions lies in their plane, with nonzero projections on both. At a paired block $A=\{x,y\}$ a member seeing only $x$ projects onto the line perpendicular to $y$ in that plane.

If an ordinary member $w$ sees $x$ in a paired block and has its other support position $z$ outside the block, then $z$ must be a singleton. Indeed, replacing $x$ by $w$ in $I$ leaves the objective unchanged, and $z$ would otherwise have internal degree two in another maximizer. In particular no ordinary member links two different paired blocks.

For a pair $A$, let $c_A$ be the number of ordinary members supported on both of its positions. These $c_A$ lines and the two basis lines are all the lines of the configuration in that plane, so $c_A\le3$. No two lines there are perpendicular, since replacing $A$ by a perpendicular pair would improve the objective. For a singleton $i$ let $R_i$ count ordinary members using $i$. For a paired block $A$ let $R_A$ count ordinary members using one or both positions there, counting each once.

For two distinct blocks $i,j$ linked by ordinary members let $t_{ij}$ be their number. There are two types.

* For two singletons $t_{ij}\le3$ by the plane bound. Each such line sees all other ordinary members using just one of these two blocks, and at least $t_{ij}-2$ others in the group, since it has only one perpendicular direction in the plane.
* For a paired block $A=\{x,y\}$ and singleton $j$, the group splits into supports $\{x,j\}$ and $\{y,j\}$. Each type has size at most four, since its lines and $j$ lie in a plane. Thus $t_{Aj}\le8$. Within each type all lines see each other. Indeed, if two with support $\{x,j\}$ were perpendicular, replacing $x$ by the first in $I$ would leave the second with only one neighbor in a maximizing set. At most one member of the other type is perpendicular to any fixed line of the first type, since that line has nonzero projection on $j$ and hence onto the plane of the other type. Finally any member of the group sees every ordinary line using just one of the two blocks. For the shared singleton this is immediate. For the shared paired block the projection of our member is perpendicular to one basis line, say $y$. The other member's projection cannot lie along $y$. For an internal ordinary line this follows by distinctness, and for another link it follows since its projection is perpendicular to $x$ or $y$, neither perpendicular to $y$.

Counting the two basis neighbors of any member of a link group, the two outside counts $R_i-t_{ij}$ and $R_j-t_{ij}$, and at least $t_{ij}-2$ within its group gives
$$
 R_i+R_j\le10+t_{ij}. \tag{7}
$$
In particular $R_A\le10$ for a paired block with any link. If $c_A>0$, any one of the internal ordinary lines sees the other $R_A-1$ ordinary lines at this block and both basis lines. For a link this uses that its projection is perpendicular to a basis line, distinct from the internal one. Thus $R_A\le9$ when $c_A>0$, and $R_A\le10$ always.

**At most one paired block.** For each $A$ let $D_A$ denote the contribution of its two positions to $D_I$, and $H_A$ their contribution to $H$. The two basis lines see each other, so
$$
 R_A=18-D_A-H_A-c_A.
$$
If $c_A=0$ we get $D_A+H_A\ge8$, and otherwise at least $9-c_A\ge6$. Therefore
$$
6p\le D_I+H\le 8-2p+2X\le18-4p,
$$
so $p\le1$.

## 3. Excluding the last two cases

**No paired block.** Put $T=\sum R_i$. There are at most $X\le5$ exceptional members, so $T\ge10d-2\delta-2X\ge10d-18$. Sum (7) over ordinary links with multiplicity. We obtain
$$
 T^2/d\le\sum R_i^2\le13T/2,
$$
so $d\le5$. Thus $d=5$ and the even integer $T$ equals 32. The only possible lists of the five $R_i$, up to order, are
$$
 (6,6,6,7,7),\quad(5,6,7,7,7),\quad(6,6,6,6,8).
$$
Indeed, the five integers $R_i-6$ sum to two and their squares sum to at most four. In the first list an index with seven can link only to sixes, necessarily in groups of three by (7), impossible. In the second it can link to at most two other indices, giving at most six. In the third the eight has no possible link.

**One paired block.** Write $c=c_A$, $x=R_A$, and $T=x+\sum R_i$ with the sum over the $d-2$ singletons. Since $X\le4$, counting ordinary members twice except the $c$ internal ones gives $T\ge10d-16-c$. There are $x-c$ mixed links counted with multiplicity, and $(T-2x+c)/2$ ordinary members on singleton pairs. Summing (7) gives
$$
 \frac{(T-x)^2}{d-2}+x(x-c)
 \le\sum R_i^2+x(x-c)
 \le13(T-2x+c)/2+18(x-c).
$$
In other words
$$
 \frac{(T-x)^2}{d-2}+x^2-(5+c)x-\frac{13}2T+\frac{23}2c\le0. \tag{8}
$$
Here $c=0,1,2,3$ and $0\le x\le10$ with $x\le9$ if $c>0$. The left side increases with $T$ on this range, since $T-x\ge10(d-2)-9$ and $d\ge5$. At $T=10d-16-c$ it increases with $d$, as the terms depending on $d$ reduce, up to constants, to $35(d-2)+(4-c-x)^2/(d-2)$. At $d=5$ it decreases with $x$ up to the allowed maximum, since its derivative is $(8x-83-c)/3$. Substituting that maximum for $c=0,1,2,3$ gives respectively
$$
21,\quad16,\quad28/3,\quad10/3.
$$
All are positive, contradicting (8). This finishes the exclusion of equality in (3) at both sizes.

## 4. Returning to points

On the specified sphere use the antipodal completion of [P, §7] with slope 21. After translation and rescaling exceptions are nonorthogonal pairs of unit vectors. For a vector with missing opposite and at most twenty exceptional neighbors, insert its opposite. Otherwise remove the vector. This never decreases $21n-e$, where $e$ is the exceptional count. With all remaining points paired, the score becomes $41b-4a$. Deleting a line of degree at least eleven increases it, so assume maximum degree ten. Then $b\le6d-3$ by §1. At $b\le6d-5$, (3) gives
$$
 41b-4a\le b+120d-56\le126d-61.
$$
At the other two sizes we have just gained at least one edge in (3), hence four units in this score. The bound $126d-61$ therefore holds throughout.

For unrestricted points we must **also** improve the nonspherical transfer of [P, §11]. Delete points of exceptional degree at least 21, without decreasing the score. If the remainder is on a sphere of the specified radius, use the result just proved. Otherwise the matrix argument in [P, §§9–10] applies with $L=21$. Its basic estimate gives $B_{21}=4609/39$ and $B_{21}(d+2)<126d-61$ for $d\ge39$. For the two smaller odd dimensions we record the updated §10 calculation below.

With $R=d+2$ and $S_0=126d-60$, set $H=\lfloor(22\cdot419R-78S_0)/18\rfloor$. For $0\le z\le\lfloor H/22\rfloor$ set $U=H-22z$, $V=\lfloor400U/39\rfloor$, $N=\lceil(2S_0-V)/22\rceil$. The margins $(N-R-z)F(21,z)-21(2+z)U$ of [P, §10, (6)] are as follows in increasing order of $z$.

| d | H | Margins |
|---|---|---|
| 35 | 98 | 5274, 3933, 3432, 3801, 5040 |
| 37 | 30 | 9720, 9621 |

All are positive, with $F(21,z)>0$ throughout. This excludes $21n-e\ge S_0$, as required.

For attainment take the 26 normalized nonzero vectors of $\{-1,0,1\}^3$ in a three-dimensional block and 22 unit vectors in each of $(d-3)/2$ orthogonal planes. In each plane take five disjoint full quarter-turn orbits and two perpendicular members of a sixth orbit. Scale all points by $1/\sqrt{2}$. There are 229 exceptions in the three-dimensional block and $\binom{22}{2}-21=210$ in each plane. Indeed among the thirteen unoriented cubic directions there are 24 orthogonal pairs (three among axes, six between an axis and a two-coordinate line, three inside signed pairs, and twelve involving body diagonals). This gives $11d-7$ points with $105d-86$ exceptions. Adding the missing two members of each sixth orbit one at a time costs 21 exceptions per point. This attains the claimed values. $\square$

## 5. One more point

We also have $E_d(12d-9)=126d-127$ in the same dimension ranges. We first prove the strengthening
$$
 b\le6d-4\quad\text{for odd dimension }d\ge3\text{ and maximum degree at most ten}. \tag{9}
$$
In the remaining case $b=6d-3$, §1 gives $a\le5b=30d-15$ and §§1–3 exclude $a=30d-16$, so the graph must be ten-regular. Suppose such a family exists in the least possible odd dimension. In dimension three we would have fifteen lines with four orthogonal partners each. The same count as in §1 gives $18\le t_2\le15$, impossible.

For a plane with $k\ge6$ use the notation of §1. If $q>0$ then $t\le13$ and $m=t-9\le4$. As before $m\ge3$ and $q(6-m)\le10m-28$, ruling out $m=3$. For $m=4$ we need $t=13$, hence $k=6$, $q=7$ and $14\le12$, also impossible. If $q=0$, the capacity bound in dimension $d-2$ forces $m=k-9\ge3$ and therefore $k=12$. Removing this plane leaves a smaller ten-regular example, impossible.

All planes now contain at most five lines. Repeat §2 with $a=10b-30d+15$ and $\delta=3$. The changed budget is $p+X\le6$. Since $D_I=0$, in fact $X=6-2p$. All ordinary incidence arguments still hold. Thus $6p\le H\le 18-6p$, giving $p\le1$. With no pair we have $T\ge10d-6-12=10d-18$, and with one pair $T\ge10d-6-8-c\ge10d-16-c$. The contradictions of §3 apply in both cases. This proves (9).

At point slope 22 the completed score is $43b-4a$. Again we can delete lines of degree at least eleven. For $b\le6d-5$ bound (3) gives $43b-4a\le3b+120d-56\le138d-71$. At $b=6d-4$ the strict improvement gives $43b-4a\le138d-72$. This exhausts the possibilities by (9).

After the usual deletion of points of exceptional degree at least 22, the nonspherical case uses $B_{22}=10603/82$, so $B_{22}(d+2)<138d-71$ for $d\ge39$. As explained in [P, §9], the weighted argument uses no congruence restriction on $L$. For $d=35,37$ use [P, §10] with $S_0=138d-70$, $H=\lfloor(10603R-82S_0)/19\rfloor$, $U=H-23z$, $V=\lfloor441U/41\rfloor$, $N=\lceil(2S_0-V)/23\rceil$. The positive margins $(N-R-z)F(22,z)-22(2+z)U$ are

| d | H | Margins |
|---|---|---|
| 35 | 104 | 5952, 4485, 3944, 4384, 5776 |
| 37 | 29 | 11076, 11088 |

This yields $e\ge22n-138d+71$. At $n=12d-9$ it is attained by adding a point on the normalized, scaled direction $(2,1,1)$ to the final configuration of §4. It is perpendicular to just two of the thirteen cubic directions, $(0,1,-1)$ and $(-1,1,1)$, so it costs 22 exceptions. $\square$

The general unit-distance problem remains open. The proof and checks were developed using OpenAI Codex under user direction. No formal certification or human mathematical review is asserted.
