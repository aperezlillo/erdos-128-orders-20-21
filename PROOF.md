# A rigidity lemma for six almost full bases and two more unit-distance counts

**aperezlillo · 31 December 2026 · Partial result on [Erdős #1085](https://erdosproblemaday.com/problem/1085)**

Write $E_d(n)$ for the minimum number of unordered pairs at distance other than one among $n$ distinct points in $\mathbb R^d$. Thus the unit-distance maximum is $\binom n2-E_d(n)$.

**Theorem.** For odd $d\ge35$,
$$
 E_d(n)\ge23n-150d+80,\qquad
 E_d(12d-8)=126d-104,\qquad E_d(12d-7)=126d-80.
$$
The same results hold on the sphere of radius $1/\sqrt2$ for all odd $d\ge3$. The full problem remains open. This proof includes a small computer-assisted three-dimensional step in [the accompanying lemma](LEMMA.md).

We build on [P, the first note](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/080fa7f799b1175244035c5e0b420d3363dfcc2d/PROOF.md) and [Q, the gap closure](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/53e4931c7755e2304bf5337aa522d48296177271/PROOF.md), which use [Angaisb_, d665kx](https://github.com/Angais/erdos-lean/blob/f1356aa2a2509d75e9e70e586bbc0bf85c4fab8a/notes/1085/README.md). We use their notation. A graph on $b$ distinct lines through zero joins **nonorthogonal** pairs, of which there are $a$. A line sees its neighbors. The graph in the accompanying lemma uses the opposite convention.

## 1. The two configurations to classify

For odd $d\ge3$ write $b=6d-\delta$. From [P, (3)] and [Q, §§1–3,5],
$$
 a\ge 10b-30d+14,\qquad
 a\ge 10b-30d+15\quad(\delta=4),\qquad
 \delta\ge4\quad(\text{maximum degree at most ten}).
$$
We will show that if the maximum degree is at most ten and
$$
 (\delta,a)=(4,30d-25)\quad\text{or}\quad (5,30d-36), \tag{1}
$$
the set splits orthogonally into planes of twelve lines closed under taking perpendiculars within their planes, and one three-dimensional family of fourteen or thirteen lines, respectively.

Here are two useful estimates. In any dimension $h$, maximum degree ten implies $b\le6h$ by partitioning into six classes with minimum total internal edge count as in [Q, §1]. Each class has internal degrees at most one by moving a vertex, hence is linearly independent. Also by the parity-free part of [Angaisb_, Lemma 1], for every integer $j\ge0$, with no degree restriction,
$$
 a\ge 2jb-j(j+1)h .
$$
Induct from $j=0$. Choose $I$ maximizing $3|I|-2a(I)$ where $a(I)$ counts internal edges. Removing or adding a vertex shows that internal degrees in $I$ are at most one and every other vertex sees at least two in $I$. Thus $|I|\le h$. Apply the preceding induction bound at $j-1$ on the complement and add $2(b-|I|)$.

In a family of maximum degree ten a subfamily $Y$ in dimension $h$ with $u=6h-|Y|$ thus has capacity
$$
 C(Y)=10|Y|-2a(Y)\le10u
$$
by $j=5$. This bounds edges from $Y$ to its exterior. If $h$ is odd then $u\ge4$ and $C(Y)\le10u-28$ by the cited odd bounds, also true in dimension one by inspection. Each exterior line with nonzero projection to the given space sees at least $6-u$ members of $Y$, by the size bound in dimension $h-1$.

## 2. A plane with at least six members

Induct on odd $d$, the case $d=3$ being immediate for the splitting assertion. Suppose $d\ge5$ and a plane $P$ contains $k\ge6$ members, counting all of them. Let $X$ consist of the $q$ other lines not orthogonal to $P$. The rest form $Y\subset P^\perp$. As in [Q, §1],
$$
 t=k+q,\qquad q(k-1)\le k(12-k),\qquad
 t\le13,\qquad m=6(d-2)-|Y|=t+\delta-12\in[4,6].
$$
If $q=0$, then $k\ge11$. At $k=11$ we must have $\delta=5$ and $m=4$, so the plane contributes at least $50$ edges and $Y$ at least $30(d-2)-25$, one too many. Thus $k=12$ and all lines in $P$ have perpendicular partners by the degree bound. Remove this plane with its sixty edges and apply induction.

Suppose $q>0$. Let $U\subset P^\perp$ be spanned by the projections of $X$, of dimension $s\ge1$. Write $Y_1$ for the $l$ members of $Y$ seeing $X$ and $Y_0$ for the rest. Pick $s$ lines of $X$ giving a projection basis. They see all $Y_1$ between them and each sees at most five of them. Hence
$$
 l\le5s,\qquad u=6(d-2-s)-|Y_0|=m+l-6s\in[0,6-s].
$$
At least $2l-5s$ members of $Y_1$ see just one chosen basis line. At most $s$ of these lie in $U$, by uniqueness of the dual directions there. At least $2l-6s$ thus have nonzero projection to $(P+U)^\perp$.

For even $s$ we need $u\ge4$, forcing $s=2,u=4,m=6,l=10$. Eight such projections require at least sixteen edges to $Y_0$, exceeding its odd capacity of at most twelve. For odd $s\ge3$ we have $0\le u\le3$ and $2l-6s\ge6+2u$. The cost $(6+2u)(6-u)\ge36$ exceeds $10u$. If the complementary space has dimension zero even one nonzero projection is impossible.

Thus $s=1$. The members of $X$ live in a common three-space with $P$ and all see every member of $Y_1$. Each has at least $t+l-12$ perpendicular partners in $X$. Since $q\le7$, this minimum is at most two. Indeed any two lines in three-space have at most one common perpendicular. Minimum three would give $3q\le\binom q2$ by counting neighbor pairs, forcing $q=7$ and all degrees three, impossible by parity. Hence $t+l\le14$ and $u=t+l+\delta-18\in\{0,1\}$.

Let $B(q)$ bound the number of perpendicular pairs in $X$. For $q=1,\ldots,7$ we may take
$$
 B(q)=0,1,3,4,6,8,9.
$$
Up to six this follows from $\sum_i\binom{d_i}2\le\binom q2$ for the perpendicular degrees by balancing them, with the trivial complete graph bound at small $q$. For seven, the minimum degree is at most two, and it suffices to show that six vertices allow at most seven edges. If the minimum degree is at most one, deleting that vertex leaves at most six edges on five. Otherwise a degree-two vertex exists, since minimum three would require $18\le\binom62$. Choose one. To give eight edges its removal must leave six edges on five. On five the latter graph must have minimum degree at least two (four vertices allow at most four edges). Its degrees are either $4,2,2,2,2$ or $3,3,2,2,2$. In the latter case the two degree-three vertices must be adjacent and share one neighbor. Their two other neighbors must be joined for minimum degree two, giving a four-cycle. In the former case the graph is two triangles sharing a vertex, so every pair has a common neighbor. No degree-two vertex can be added. Thus seven vertices allow at most nine edges.

At most one member of $Y_1$ can lie in $U$. If $u=0$ all must, by zero capacity, so $l\le1$. If $u=1$, at least $l-1$ members each require five edges into $Y_0$. Consequently the edge count beyond $a(Y_0)$ is at least
$$
 J=\binom k2-\lfloor k/2\rfloor+q(k-1)+\binom q2-B(q)+ql+
 5\max(0,l-1).
$$
Here are the minimum values over $6\le k<t$, subject to $q(k-1)\le k(12-k)$ and $\binom q2\ge q(t+l-12)/2$. The budget from (1), subtracting the even-dimensional lower bound $30(d-3)-10u$ on $a(Y_0)$, is included.

| $\delta$ | $u$ | $t$ | $l$ | min $J$ | budget |
|---|---|---|---|---|---|
| 4 | 0 | 13 | 1 | 66 | 65 |
| 5 | 0 | 12 | 1 | 55 | 54 |
| 5 | 0 | 13 | 0 | 59 | 54 |
| 5 | 1 | 11 | 3 | 64 | 64 |
| 5 | 1 | 12 | 2 | 66 | 64 |
| 5 | 1 | 13 | 1 | 66 | 64 |

In the tied row, if none of $Y_1$ lies in $U$ there are five further edges into $Y_0$. Otherwise the one in $U$ sees the two others, also uncounted. This excludes $q>0$.

## 3. If all planes are small

We finish the induction by excluding the case that every plane contains at most five lines. Use the maximizing set $I$ in §1, and put $p=a(I)$. Apply [P, (2)] to its complement $W$ and let $X$ now denote the sum over $W$ of the number of neighbors in $I$ minus two per member. As in [Q, §2],
$$
 10(d-|I|)+X+p\le\delta' ,\qquad \delta'=10-\delta
$$
by substituting (1) into $a\ge 10(b-|I|)-20d+9+X+p$. Thus $I$ is a basis, with orthogonal blocks consisting of singletons and $p$ pairs. A line outside it is ordinary if it sees just two positions there, exceptional otherwise. Let $H$ count the incidences of exceptional lines with basis positions and $D_I$ be the sum of ten minus the degrees on $I$. Then
$$
 H\le3X,\qquad D_I=2\delta-2p-X.
$$

We recall the purely local counts of [Q, §2, Ordinary incidences]. For each block $i$ let $R_i$ count ordinary lines touching it. These are links between distinct blocks, with multiplicity $t_{ij}$, or $c_A$ internal ordinary lines in a paired block $A$. There are no links between two paired blocks. For singleton pairs $t_{ij}\le3$, and for mixed links $t_{Aj}\le8$. For every nonempty group,
$$
 R_i+R_j\le10+t_{ij}.
$$
For singleton pairs we can replace the right side by **twelve**. Only multiplicity three needs attention. In that case at least one of the three lines sees both others, since perpendicular partners form a matching in their plane. Counting its two basis neighbors, the two others, and all links sharing exactly one endpoint gives $2+2+R_i+R_j-6\le10$.

For a paired block $A$ put $c=c_A\le3$ and $x=R_A$. By the same local counts $x\le10$, or $x\le9$ if $c>0$. Also $D_A+H_A=18-x-c\ge6$ for the contributions of its two positions. Hence
$$
 6p\le D_I+H\le 2\delta-2p+2X\le20-4p.
$$
If $p=2$, equality holds throughout. Both pairs have $c=3,x=9$, and every singleton has $R_i=10$. Such a singleton cannot link to another singleton by the bound twelve or to a pair since $10+9>10+8$. At least one singleton exists by parity.

If $p=0$, let $T=\sum R_i$. Counting ordinary lines twice gives $T\ge10d-2\delta-2X\ge10d-20$. Summing the bound twelve over links with multiplicity yields
$$
 T^2/d\le\sum_i R_i^2\le6T.
$$
Thus $d=5$, $T=30$, all $R_i=6$, and the exceptional lines number $X=10-\delta$, all of support size three. The link graph on the five positions is connected, since every vertex needs at least two distinct neighbors. In each nonempty group some member already has ten neighbors among the ordinary and basis lines. Indeed the multiplicity must be two or three, and in the latter case use the member seeing both others. No exceptional line can see this member. It cannot touch just one endpoint of the link, as that gives a nonzero inner product. Thus its support is a union of components, impossible.

Suppose finally $p=1$. Write $T=x+\sum_i R_i$, summing over singletons. Then $T\ge10d-18-c$. Summing the bounds twelve and eighteen over the two types of links as in [Q, §3] gives
$$
 (T-x)^2/(d-2)+x(x-c)
 \le 6(T-2x+c)+18(x-c). \tag{2}
$$
The difference of left and right increases with $T$ in this range. At $T=10d-18-c$ its dependence on $d$ up to an additive constant is $40(d-2)+(2-c-x)^2/(d-2)$, increasing for $d\ge5$. Checking the integers $0\le c\le3$, $c\le x\le10-\mathbf1_{c>0}$ at $d=5,7$ leaves only $d=5,x=9,c\in\{2,3\},T=32-c$. Here equality in the lower bound on $T$ forces $X=9-\delta$. Each of the $c$ internal ordinary lines already sees the two basis members and eight other ordinary lines. Since two internal lines span the plane, $H_A=0$. Hence $D_A=9-c\ge6$ while $D_I=3\delta-11\le4$. This proves the splitting assertion.

## 4. A line inequality at slope eleven

For $0\le j\le3$ and $b=6d-j$ we claim
$$
 a\ge30d+20-11j. \tag{3}
$$
Delete lines of current degree at least eleven until the maximum degree is at most ten, leaving $6d-\delta$ lines. We have $\delta\ge4$. For $\delta\ge6$ restoring the deletions gives at least $30d-10\delta+14+11(\delta-j)$ edges, as required. For $\delta=4,5$ the bounds of §1 give at least $30d+19-11j$. The only obstruction is equality here. This requires (1) and a cost of exactly eleven at every restoration.

Such a restoration cannot project nontrivially onto a full plane. It would see at least eleven lines there and no others. The other blocks span the orthogonal complement of this plane (thirteen or fourteen lines of maximum degree ten cannot fit in a plane by the size bound), so it would lie in the plane. Then it sees all twelve by closure under perpendiculars and distinctness. Thus the restorations occur in three-space. At the stage when the three-dimensional block reaches fifteen lines, it has exactly $65+11=54+22=76$ nonorthogonal pairs, hence 29 perpendicular pairs. This contradicts the [finite lemma](LEMMA.md). The bound of 26 perpendicular pairs on fourteen lines used there follows from §1 at $d=3,\delta=4$, independently of (3).

Consequently for any $b$,
$$
 45b-4a\le150d-80, \tag{4}
$$
and equality requires $(b,a)=(6d-4,30d-25)$ or $(6d,30d+20)$. Indeed deleting a line of degree at least twelve strictly increases the score, after which the six-class argument still gives $b\le6d$ since internal degree is at most $\lfloor11/6\rfloor=1$. For $b=6d-j$, (3) gives a score at most $150d-80-j$ when $0\le j\le3$. At $j=4$ the bound of §1 gives (4), and at $j\ge5$ it gives $45b-4a\le150d-56-5j<150d-80$.

In the $b=6d$ equality case there cannot be seven mutually perpendicular lines of degree eleven. Deleting them would leave $30d-57$ edges, below the §1 lower bound $30d-56$.

## 5. Equality on the sphere

Translate and scale to unit vectors with exceptions corresponding to nonorthogonality. Write $e$ for the number of exceptions. For an unpaired vector, meaning one with its opposite missing, add its opposite if it sees at most 22 other vectors, and delete it otherwise. This does not decrease $23n-e$ and each operation removes one unpaired vector. The final score is $45b-4a$ on $b$ paired directions, proving the bound by (4).

Suppose now the original score equals $150d-80$. At every stage every unpaired vector has degree 22 or 23, since any other degree would allow a strict improvement. When two unpaired vectors are adjacent they have the same degree. Otherwise deleting the degree-23 vector would give a degree-21 unpaired vector, impossible. Take such an adjacent pair. If both have degree 23, delete one and insert the opposite of the other, whose degree has fallen to 22. If both have degree 22, insert one opposite and delete the other original vector, whose degree has risen to 23. Either way the size is unchanged and the number of unpaired vectors falls by two.

Repeat until the $h$ remaining unpaired vectors are mutually orthogonal. Their degrees are even and hence 22. Inserting all their opposites produces $h$ mutually perpendicular directions of line degree eleven. Thus a starting size of $12d-7$ cannot end at $12d$ by §4, and cannot end at $12d-8$ because the size never fell across a completed pair of operations. This proves strictness at $12d-7$.

At size $12d-8$ every unpaired vector in an equality case has degree 23, since inserting at degree 22 would give equality at $12d-7$. Each unpaired vector has at least one unpaired neighbor by parity. For any two adjacent unpaired vectors $v,w$, delete $v$ and insert the opposite of $w$. Every other unpaired vector must still have degree 23, so it was adjacent to both or neither of $v,w$. Hence the unpaired subgraph is a union of cliques, each of even size by parity. In a clique of size $2r$, the paired directions it sees number $(23-(2r-1))/2=12-r$. The pair operations leave $r$ paired directions from this clique, each of line degree $(12-r)+(r-1)=11$. This applies simultaneously to all cliques.

At the end we have $6d-4$ paired directions with $30d-25$ edges. Any two directions of degree eleven must see each other, since otherwise deleting both leaves $30d-47$ edges at $b=6d-6$, below the §1 lower bound. Thus there are at most twelve of degree eleven and originally at most 24 unpaired vectors.

## 6. Unrestricted configurations and attainment

For odd $d\ge35$ delete points of exceptional degree at least 23 until none remains. This cannot decrease the score. If the remainder lies on a sphere of radius $1/\sqrt2$ we have the stated upper bound on the score. Otherwise the nonspherical estimate of [P, §§9–10] applies with $L=23$. The basic bound $B_{23}=24\cdot505/86$ gives $B_{23}(d+2)<150d-80$ for $d\ge41$. In the smaller dimensions we exclude even equality. Use [P, §10] with $R=d+2$, $S_0=150d-80$, $H=\lfloor(24\cdot505R-86S_0)/20\rfloor$, $U=H-24z$, $V=\lfloor484U/43\rfloor$ and $N=\lceil(2S_0-V)/24\rceil$. For dimensions 37 and 39 and the allowed $z$ starting at zero, $F(23,z)>0$ and the margins $(N-R-z)F(23,z)-23(2+z)U$ are as follows.

| $d$ | $H$ | margins |
|---|---|---|
| 37 | 113 | 7178, 5484, 4800, 5160, 6564 |
| 39 | 35 | 12806, 12695 |

**Dimension 35.** In this case $H=191$ and $0\le z\le7$. We sharpen the upper side of [P, §10, (6)] before taking the minimum over support sizes. For a component of size $c$ of the basis matrix $K$ in that argument, let $w$ be the sum of its row weights. The corresponding rows have $23c-w$ nonzeros. At least $3c-2$ are internal, from the diagonal and a spanning tree counted in both directions. Thus at most $20c+2-w$ exterior columns touch the component.

Sum the weights of the sets $T_v$ over the exterior columns with support at most two on the basis, as in [P, §10]. Each such set lies in the union of the components touched by that column. The sum is therefore at most
$$
 \sum_C w(20c+2-w)\le42W+100z^2,
$$
since $20(c-2)w-w^2\le100(c-2)_+^2$ and $\sum_C(c-2)_+\le z$. The old upper bound $23(2+z)W$ is also available.

If every $T_v$ has size at most nine, its weight is at least $34-3z$, by minimizing $(u-1)(23-2u)-3z$ on $3\le u\le9$. With $U,V,N$ as above, the margins
$$
 (N-37-z)(34-3z)-\min\{42U+100z^2,23(2+z)U\}
$$
are $2348,2651,2694,2502,2022,1282,282,140$, all positive.

Otherwise some $T_v$ has size at least ten, requiring $z=6$ or $7$. This column touches two components, since one has size at most $2+z$. They have combined size between ten and $4+z$ and use at least six units of the component excess. Omit all exterior columns touching either component, at most $23(4+z)$ columns. The remaining components have size at most $z-4$, so each remaining $T_v$ has size at most six. Repeat the count with these columns only. Each remaining basis position is now charged at most $23(z-4)$ times. The margins
$$
 (N-37-z-23(4+z))(34-3z)-23(z-4)U
$$
are 14 and 25, again positive. This finishes the nonspherical estimate.

Consequently in any equality case the remainder is spherical. Suppose the initial size was $12d-7$. Restore the deleted points in reverse order, keeping this same sphere. Each restoration must cost exactly 23 exceptions. At any intermediate size $n$ we have $23n-e=150d-80$, so $n\ge(150d-80)/23$. While spherical, if a new point is not on the sphere it has unit distance to at most one member of each antipodal pair, by the parallelogram identity. We therefore need a bound on the number of pairs before a first off-sphere restoration.

In fact any spherical equality case of size $n\le12d-7$ has size $12d-8$ or $12d-9$. The size-preserving pair operations of §5 followed by the last $h$ insertions cannot reach $12d$ since that would require $h\ge7$. At $12d-8$ the degree-eleven directions form a clique, so $h\le1$. In the smaller case $n=12d-9$, the number of unpaired vectors is odd. They cannot all have degree 23, since then their induced graph would have all degrees odd. Inserting an opposite at degree 22 takes us to $12d-8$, so there were at most 25 unpaired vectors. It follows that even the smaller case has at least $(12d-9-25)/2>23$ antipodal pairs. No first off-sphere restoration can therefore occur. The final set would be spherical, contradicting §5.

For attainment start with the construction in [Q, §4] at $12d-10$, with $126d-149$ exceptions. In the cubic block add both orientations of $(2,1,1)$, normalized to radius $1/\sqrt2$. Each sees eleven of the thirteen cubic directions, so the costs are 22 and 23. Then add one normalized $(2,-1,1)$. It too sees eleven cubic directions and sees both preceding additions, costing 24. This attains the claimed values, the latter by integrality and the strict bound just proved. $\square$

The proof, code and tests were produced with OpenAI Codex under user direction. The finite lemma is computer-assisted. No human mathematical review, formal verification or priority is claimed.
