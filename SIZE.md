# A size bound for maximum degree eleven

**Proposition.** A family of distinct lines through zero in real Euclidean space of odd dimension $d\ge1$, with at most eleven nonorthogonal neighbors per line, has at most $6d-3$ members.

Throughout, adjacency and seeing mean nonorthogonality. It suffices to treat finite subfamilies. In *any* dimension $h$, such a family has size at most $6h$. Indeed, partition it into six classes minimizing internal edges. Each vertex sees at least as many in each other class as in its own, so internal degrees are at most one. Each class consists of mutually orthogonal blocks of one or two distinct lines, and hence is linearly independent.

It suffices to exclude exactly $6d-2$ members, by taking a subset. Use induction on odd $d$. Dimension one is immediate. In dimension three the sixteen lines would each have at least four perpendicular partners. The sixteen distinct polar lines in the real projective plane therefore give
$$
120\ge 3+\sum_{i=1}^{16}\left(\binom{h_i}2+h_i-3\right)
$$
by Melchior's inequality and counting pairs as in [Q, §1], for perpendicular degrees $h_i$. At four throughout the right side is 115, and each extra degree costs at least five. Since the degree sum is even, all degrees must be four. The accompanying [ortho16.py](ortho16.py) checks this one degree list by the same four-cycle and triangle sign tests as [R, finite lemma]. There are 0, 288, 384 completed graphs, counting possible isomorphic repetitions, according as the chosen vertex belongs to zero, one or two triangles. None survives. Details are given below.

Assume $d\ge5$ and consider a putative family of $6d-2$ members.

## 1. Large planes

Suppose a plane $P$ contains $k\ge6$ members, counting all of them. Let $X$ contain the $q$ other lines not orthogonal to $P$, and let $Y$ be the rest. Set $t=k+q$. By induction in dimension $d-2$ and the degree budget on the $k$ lines,
$$
 13\le t,\qquad q(k-1)\le k(13-k),\qquad 6\le k\le12,\qquad t\le14.
$$
Here $k\le12$ is the general size bound. Indeed each line of $X$ sees at least $k-1$ on $P$ and each line on $P$ sees at least $k-2$ others there.

Each $x\in X$ sees at least $16-t$ members of $Y$, since the members of $Y$ perpendicular to $x$ lie in dimension $d-3$. Hence $x$ sees at most $q-4$ others in $X$, and has at least three perpendicular partners in $X$. Since $q\le8$, the projections of $X$ to $P^\perp$ have rank at least two. Otherwise the orthogonality graph of $X$ is a graph in three-space and has no four-cycle, since two lines have at most one common perpendicular. A triangle-free such graph of minimum degree three has at least ten vertices by looking two steps from a vertex. In the presence of a triangle its three vertices have distinct additional neighbors, each perpendicular to just its own triangle vertex among the three. These three additional vertices are pairwise nonadjacent in that graph by the four-cycle condition. They would all need both remaining vertices as neighbors, again giving a four-cycle.

Choose $x,x'\in X$ with independent projections. The members of $Y$ perpendicular to both lie in odd dimension $d-4$, so induction gives
$$
 |N_Y(x)\cup N_Y(x')|\ge 25-t\ge11.
$$
Each term has size at most $12-k$. This forces $k=6$. At $t=13$ both sizes are six, so $X$ consists of seven mutually perpendicular lines, since every member can be in a chosen pair. At $t=14$ each size is at least five, so the eight members of $X$ have internal degrees at most one and are linearly independent. Both possibilities require $d\ge9$. Indeed in dimension seven the first case would make $X$ an orthogonal basis, so $|Y|=27$ lines would need at least two neighbors each in $X$, exceeding $7\cdot6$.

We record one further observation for $t=14$. Of the eight members of $X$, at most four can have their projections on $P$ along either of two prescribed perpendicular lines of the family in $P$. Indeed each of the four other lines on $P$ must miss at least one of the eight members of $X$, since it already sees at least four lines on $P$. The four missed members are distinct and none projects onto the two prescribed lines.

## 2. Ordinary lines in a basis

At least four of the six partition classes are full bases. Among **all** bases from the family with internal degrees at most one, choose $I$ minimizing its number $p$ of pairs (two-member blocks). Its other $n=d-2p$ members are singletons. Every line outside $I$ sees at least two basis positions. With just one it would be a repeated singleton or could replace the one neighbor in a pair by a singleton, reducing $p$.

The support of an exterior line is the set of its neighbors in $I$. Call it ordinary at support size two and exceptional otherwise. Let $Z$ be the sum of support sizes minus $2(5d-2)$ over the exterior lines, so there are at most $Z$ exceptional lines. Let $D_i=11-\deg i$ for a basis position, and $D$ be their sum. Then
$$
 D=d+4-2p-Z.
$$

For a singleton $i$ let $R_i$ count ordinary lines touching it. For each pair $A$ let $x_A$ count ordinary lines touching it, counting each once, and $c_A$ count those supported within that pair. The internal ordinary lines in $A$ are pairwise nonorthogonal, since a perpendicular pair would improve $I$. Thus $c_A\le4$, and $c_A\le3$ for $d\le7$, by §1.

An ordinary line touching different blocks is a link. Its projection to a paired block is perpendicular to the unused basis position in the block. The two possible projected directions are nonorthogonal. In particular two links with just one common block see each other. Every internal ordinary line in a paired block also sees every link at that block by distinctness from the basis positions. Hence $x_A\le10$ if $c_A>0$, by the degree of an internal ordinary line.

Consider all $r$ links between two specified blocks, where $r>0$.

* On two singleton positions $i,j$, $r\le4$. Each link sees two basis members, $R_i+R_j-2r$ links touching just one endpoint and at least $r-2$ other links of the group. For odd $r$ some link sees all $r-1$ others in the group. Thus $R_i+R_j\le13$ for $r\le3$. For $r=4$ the plane contains six members. At most four other ordinary links use one of $i,j$. For $t=14$ this is the last observation of §1. For $t=13$ these other links are mutually perpendicular. All such links from $i$ must go to the same other block, since otherwise two links sharing only $i$ would see each other. There are at most two possible projected directions in that block. If three links occurred, two would use the same direction and span a plane containing $i$. The third, perpendicular to both, could not touch $i$. Thus at most two can use $i$ and similarly at most two can use $j$, giving $R_i+R_j\le12$.
* Between $A$ and singleton $j$ the links have two possible supports. Within each support they see each other. Otherwise a perpendicular pair could replace the two support positions, reducing $p$. At most one member of the other support is perpendicular to a fixed member, since it has nonzero projection onto the other support's plane of possible lines. Hence $x_A+R_j\le11+r$ by the same count, so $x_A\le11$. For $d\le7$ also $r\le8$ since each support lies in a plane with $j$.
* Between two paired blocks $A,B$ there are four possible supports. Again no perpendicular pair has the same support, by replacement. Each line is perpendicular to at most one of each other support, since it projects nontrivially onto each possible plane. Thus $2+x_A+x_B-2r+(r-4)\le11$, yielding $x_A\le13$.

For a paired block abbreviate $x=x_A,c=c_A$, and write $m=m_A$ for its number of links to singletons. The bounds just proved give
$$
 x\le13,\qquad c>0\implies x\le10,\qquad
 m\le x-c,\qquad x>11\implies m=0.
$$
If $c\ge2$ then also
$$
 (20-x-c-D)(c-1)\le 2c(10-x). \tag{1}
$$
Indeed exceptional lines contribute at least $20-x-c-D$ incidences at the two basis positions of $A$, so at least half that many lines touch $A$. Each sees at least $c-1$ of its internal ordinary lines. Each internal ordinary line has at most $10-x$ neighbors to spare.

## 3. Counting singleton incidences

Set $S=\sum R_i$ over the $n$ singletons and $M=\sum_A m_A$. Counting the ordinary lines twice, except for those internal to a pair, gives
$$
 S\ge8n-12+2D+\sum_A a_A,\qquad a_A=20-x_A-c_A\ge6. \tag{2}
$$
Indeed $S+\sum_A x_A\ge 2(5d-2-Z)-\sum_A c_A$. Summing the bound thirteen on singleton links with multiplicity and using $R_i\le11$ on mixed links gives
$$
 S^2/n\le\sum R_i^2\le 13(S-M)/2+11M.
$$
Expanding $S^2/n=16S-64n+(S-8n)^2/n$ and substituting (2) yields
$$
 12n-114+19D+\sum_A B_A+(S-8n)^2/n\le0,\qquad
 B_A=(19a_A-9m_A)/2. \tag{3}
$$
Each $B_A\ge30$, or $B_A\ge35$ if $d\le7$. Indeed for $x\le11$ we have $B_A\ge190-14x-5c$, and for $x>11$ we have $B_A\ge 19\cdot7/2$.

One more bound is useful. If a singleton $i$ has a link to another singleton $j$, let $r$ be their multiplicity and $u$ the number of exceptional lines touching both. Then
$$
 (r+1)(11-R_i-D_i)\ge (r+1)u
 \ge r(12-r-D_i-D_j)-2\lfloor r/2\rfloor . \tag{4}
$$
Each of the $r$ links sees its two basis positions, all lines outside the basis touching just one of $i,j$, and all the other links of the group except a possible perpendicular partner. Every exceptional line touching both sees at least $r-1$ links. Summing these contributions gives the second inequality by the degree bound. The first uses the exceptional incidences at $i$. For $D=0$ this gives $R_i\le5$ for $1\le r\le4$. For $D=1,2$ and $1\le r\le3$ it gives $R_i\le6$, or at most five if $D=1$ and $D_i=1$.

## 4. Finishing the count

If $p\ge4$, (3) fails since $n\ge1$. For $p=3$, either $n\ge3$ or $d=7$, and (3) fails in both cases. For $p=2$ it fails at $n\ge5$. At $p=1,n\ge7$, (3) could only hold with $n=7,D=0,B_A=30,S=8n$ and equality in (2). But $B_A=30$ requires $x=10,c=4$, so $a_A=6$, contradicting equality in (2).

If $p=2,n=1$, (2) and $S\le11$ force $a_1+a_2\le15-2D$. Each $a_A\ge7$, so $D=0$, $S\ge10$ and some $a_A=7$. The square term in (3) is at least four, so each $B_A\le114-12-4-35=63$, forcing $x\le11$. Thus $a_A=7$ requires $x=10,c=3$, contradicting (1).

If $p=2,n=3$, (3) gives $D=0$, $B_A\le43$ for each block. Hence $x\le11$. If $c=2,3$ then (1) gives $x\le7$ and thus $B_A>43$. So $c\le1$ and $a_A\ge9$ for both blocks. Consequently $S-8n\ge6$ by (2), and the square term in (3) gives the contradiction $36-114+70+12>0$.

For $p=1,n=3,5$, (3) gives $D\le2$. A singleton using only links to the unique pair has $R_i\le8$, and at most one such singleton can have $R_i\ge6$ as $M\le11$. Thus (4) gives $S\le5n+3$ if $D=0$, or $S\le6n+2$ otherwise. Both contradict $S\ge8n-5+2D$ from (2).

Finally let $p=0$. Then $d=n\le9$ by (3). At $d=9$ we have $D=0$, and at $d=7$ we have $D\le1$. In each case (4) contradicts $S\ge8d-12+2D$. At $d=5$ we have $S\le 13d/2$ and hence $D\le2$. Again (4) gives the contradiction, noting that at $D=1$ some $D_i=1$ so $S\le29<30$. This proves the proposition. $\square$

## The finite check

As in [R, finite lemma], label a vertex by 0 and its four neighbors by 1 through 4 in the graph of perpendicular pairs. The neighbors induce a matching of size 0, 1 or 2, put in consecutive pairs. No further vertex meets two of them, so attach disjoint consecutive groups of new vertices making up their degrees to four. Recursively fill the remaining degree requirements one vertex at a time, trying every subset of available neighbors of the required size, discarding any choice making a four-cycle. For each triangle of a completed graph, regard the triangle as coordinate axes and enumerate all sign vectors of the remaining vertices, with zeros precisely at perpendicular axes and first nonzero coordinate positive. Each perpendicular pair outside the triangle must have coordinatewise products of both signs or all zero. Failure at any triangle rules out the graph. The script uses only exact finite checks.

References [Q] and [R] are listed in the [main proof](PROOF.md).
