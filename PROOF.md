# Unit distances beyond six times an odd dimension

**aperezlillo · 31 December 2026 · partial result on [Erdős #1085](https://erdosproblemaday.com/problem/1085)**

For $n$ distinct points in $\mathbb R^d$, let $E_d(n)$ be the minimum number of unordered pairs at distance different from one. The unit-distance maximum is $\binom n2-E_d(n)$. Short distances are allowed.

**Theorem.** For every odd $d\ge21$,
$$
E_d(6d-3)=27d-16,\qquad
E_d(n)=12n-45d+19 \quad(6d-2\le n\le7d-3).
$$
For every odd $d\ge23$ we also have
$$
E_d(n)=13n-52d+22 \quad(7d-3\le n\le8d-4).
$$
The next two intervals hold in the following odd dimensions
$$
\begin{aligned} d\ge27 &\quad E_d(n)=16n-76d+34 \quad(8d-4\le n\le9d-5),\\
d\ge29 &\quad E_d(n)=17n-85d+39 \quad(9d-5\le n\le10d-6).\end{aligned}
$$
Finally, for odd dimensions with the indicated thresholds,
$$
\begin{aligned}
E_d(10d-5)&=85d-45 &&(d\ge29),\\
E_d(10d-4)&=85d-26 &&(d\ge31),\\
E_d(n)&=20n-115d+54 &&(d\ge33,\quad 10d-4\le n\le11d-7).
\end{aligned}
$$
For points constrained to a sphere of radius $1/\sqrt2$, all eight formulas hold in every odd dimension $d\ge3$.

[Angaisb_, Theorem 4](https://github.com/Angais/erdos-lean/blob/f1356aa2a2509d75e9e70e586bbc0bf85c4fab8a/notes/1085/README.md) reaches $6d-4$ for large odd $d$. We use that work extensively and cite it below as [A]. The additional ingredients are a parity argument for three to five bases, a restriction on cliques of maximum-degree lines, a construction starting with eight directions in dimension three, and a one-point boundary check. At $n=6d-2$, for example, adjoining the two orientations of a spare axis to the even-dimensional spherical optimum in dimension $d-1$ gives three more exceptions than necessary. Neither the general odd-dimensional problem nor the planar case is solved here.

Section 11 also determines the answer to within two pairs on the following interval. Sections 1–9 first prove the spherical results and the unrestricted results above slightly larger dimension thresholds. Section 10 sharpens the matrix argument for the remaining dimensions.

## 1. Three bases

For distinct lines through zero, join nonorthogonal pairs, and write $b$ for the number of lines and $a$ for the number of edges. All degrees in this section refer to this graph.

**Lemma.** In odd dimension $d$, if $b=3d$ and the maximum degree is at most five, then $a\ge 6d+5$. Under the same degree bound one always has $b\le3d$.

*Proof.* Partition the vertices into three classes minimizing the total number of edges inside the classes. The internal degree of each vertex is at most its number of neighbors in each other class, by moving that vertex. Thus every internal degree is at most one. A class consists of orthogonal blocks, each a singleton or two distinct lines. Since each block is independent in the linear algebra sense, the class has at most $d$ members. This proves the size bound. At equality the three classes are bases.

Each vector has at least two neighbors in each other basis. Indeed a vector with internal degree one has exactly two in each by minimality and the degree bound. To check this, if it had only one in a second class, moving it there would preserve minimality but make that class too large. For a singleton $x$ of class $A$, suppose its only neighbor in class $B$ is $y$. It cannot have zero neighbors since $B$ spans. If $y$ is a singleton of $B$ then $x$ equals $y$ as a line. Otherwise $y$ is paired with $z$ in $B$. The line $x$ lies in their plane by orthogonality to the remaining basis vectors, and $x\perp z$. With nonzero representatives we have $y=\alpha x+\beta z$ with both coefficients nonzero by distinctness. On the other vectors of $A$ the nonorthogonal neighbors of $y$ and $z$ coincide, since $x$ is a singleton there. Yet $y$ also sees $x$ and $z$ does not. This contradicts the equal count of two for both paired vectors.

For two classes $A,B$ write their cross count as $2d+t_{AB}$. We claim that $t_{AB}\ge1$, and that $t_{AB}\ge2$ if both are orthogonal bases.

Suppose first $t_{AB}=0$. Take unit representatives and let $M$ be the matrix of inner products between the two bases, with rows in $A$. Its support graph is bipartite and 2-regular. In a cycle with $r$ rows and $r$ columns label the columns cyclically $1,\ldots,r$ and the rows by their supports $\{i,i+1\}$. There is an odd $r$, necessarily at least three, since $d$ is odd.

No two consecutive columns in this cycle can be paired inside $B$. Otherwise the row vector of $A$ supported on those columns lies in their plane, with both basis coefficients nonzero. Its two adjacent rows each have nonzero inner product with exactly one of those two columns. Thus both adjacent rows are nonorthogonal to this row, impossible inside $A$.

Let $G$ be the Gram matrix of $B$. It consists of positive definite singleton and two-by-two blocks, so $G^{-1}$ has positive diagonal and off-diagonal entries only at paired positions. The Gram matrix of $A$ is $MG^{-1}M^t$. For adjacent supports $\{i,i+1\}$ and $\{i+1,i+2\}$, the shared diagonal contribution is nonzero. Cancellation requires that $i$ and $i+2$ be paired in $B$, since consecutive columns cannot be paired. For $r=3$ this is impossible. For odd $r\ge5$ each such unordered pair of columns can account for just one adjacency along the cycle. At most $\lfloor r/2\rfloor$ of the $r$ adjacencies can therefore be orthogonal. The remaining at least $\lceil r/2\rceil$ adjacencies cannot be a matching in $A$. This proves the first claim.

If both bases are orthogonal and $t_{AB}=1$, then exactly one row of $M$ has three nonzero coordinates and every other row has two. Call the three-element support $S$. Any other row touching $S$ must use two coordinates of $S$, since a single intersection precludes orthogonality. There must be two such other rows by the rank on those three columns. Their supports must coincide, since they are disjoint or equal within a set of size three. They span a coordinate plane and cannot both be perpendicular to the row with support $S$. This proves the stronger claim.

Finally, with at least two internal edges in total we have $a\ge6d+3+2$. With just one internal edge, two classes are orthogonal bases, giving $a\ge6d+(2+1+1)+1$. With none we have $a\ge6d+6$. This proves the lemma. $\square$

## 2. A new support inequality

Write $e$ for the exceptional pair count. We claim that for every $n$ and odd $d\ge3$, on the specified sphere,
$$
e\ge12n-45d+19. \tag{1}
$$

Translate and rescale to unit vectors, so that exceptions are nonorthogonal pairs. Use the antipodal completion of [A, Lemma 2] at slope 12. For a vector with missing opposite and $k$ nonorthogonal neighbors, add its opposite if $k\le11$ and delete the vector otherwise. This never decreases $12n-e$, and each step removes one unpaired vector. With all remaining vectors paired, $n'=2b$ and $e'=b+4a$ for the graph of directions. We must bound $23b-4a$ by $45d-19$.

Deleting a line with at least six neighbors strictly increases that score, so take maximum degree at most five. By the lemma $b\le3d$. At $b=3d$ it gives $23b-4a\le45d-20$. When $b\le3d-2$, [A, §10, (14)] gives $a\ge4b-6d+2$, hence $23b-4a\le7b+24d-8\le45d-22$. At $b=3d-1$, the second part of (14) gives $a\ge4b-6d+3=6d-1$, hence $23b-4a\le45d-19$. This proves (1).

For unrestricted odd $d\ge23$, (1) also holds. Repeatedly delete vertices of exceptional degree at least 12, which never decreases $12n-e$. If the remainder lies on a sphere of radius $1/\sqrt2$, apply (1). Otherwise [A, §§3–4, Lemma 4] applies at $L=12$ to the remaining distinct points, since every row of the matrix of one minus squared distance has at most twelve nonzeros. It gives
$$
12n-e\le\frac{1703}{42}(d+2)<45d-19 \qquad(d\ge23).
$$
Here $n,e$ refer to the remainder. This argument uses the weighted-basis lemma only, without invoking the large-slope theorem of [A].

## 3. The odd boundary

At $n=6d-3$, (1) gives $e\ge27d-17$. Suppose equality holds. At $n-1=6d-4$, [A, Theorem 4] gives $e\ge27d-26$ in the unrestricted range, and also in the spherical range under the sphere constraint. Hence every point has exceptional degree at most nine. In the unrestricted case, the strict bound of §2 now forces the points to be on the specified sphere. Their odd number guarantees a missing antipode. Adding that antipode costs at most ten exceptions, contradicting (1) at $n+1$. Thus $e\ge27d-16$.

## 4. The next slope

For odd $d\ge3$ and arbitrary sets of lines we have
$$
 a\ge6b-12d+5.
$$
Indeed, successively remove all lines of current degree at least six. For the remainder $b\le3d$ by §1. At $b=3d$ the lemma gives precisely the desired inequality. At $b=3d-1$ it follows from the second part of [A, (14)], while at $b\le3d-2$ even the first part suffices. Each restored line adds at least six edges.

On the specified sphere apply the antipodal completion of §2 with slope 13, adding an opposite at $k\le12$ and deleting the unpaired vector otherwise. To bound $13n-e$ it suffices to bound $25b-4a$. Deleting a line with at least seven neighbors increases this expression, so again we may impose a degree bound, now six. Hence $3b\ge a\ge6b-12d+5$, forcing $b\le4d-2$. Therefore
$$
25b-4a\le b+48d-20\le52d-22.
$$
For odd $d\ge25$ the same conclusion $e\ge13n-52d+22$ follows without a sphere constraint. As in §2 delete vertices of exceptional degree at least 13, applying the spherical bound if possible and otherwise [A, Lemma 4] with $L=13$. In the latter case
$$
13n-e \le\frac{1085}{23}(d+2)<52d-22.
$$

## 5. Attainment

Use mutually orthogonal coordinate spaces of dimensions three and $2,\ldots,2$. Inside the three-dimensional block take both unit vectors on each of the following eight lines, specified by representatives:
$$
e_1,\ e_2,\ e_3,\ e_1+e_2,\ e_1-e_2,\ e_1+e_3,\ e_1-e_3,\ e_1+e_2+e_3 .
$$
There are eleven orthogonal pairs of lines. Three occur among axes, four between axes and two-coordinate lines, two within the signed pairs, and two between the last direction and signed differences. This contributes $8+4(28-11)=76$ exceptions.

In each two-dimensional block take three disjoint quarter-turn orbits of four unit vectors. Each orbit is perpendicular only to its own quarter-turn neighbors within the plane, so there are $\binom{12}{2}-12=54$ exceptions. Across distinct blocks all pairs are orthogonal. Scaling by $1/\sqrt2$ gives $6d-2$ points with $76+54(d-3)/2=27d-5$ exceptions. In any plane add up to two points from a new orbit, making the two perpendicular if both are used. Each costs twelve exceptions. In the three-dimensional block also add one normalized representative from each of
$$
 e_2-e_3,\qquad -e_1+e_2+e_3.
$$
These lines are perpendicular to each other. The first is perpendicular to just the first axis and the body diagonal among the eight original lines. The second is perpendicular to just $e_1+e_2$ and $e_1+e_3$ there. Thus each additional vector costs twelve exceptions. These $d-1$ additions cover the entire range up to $7d-3$. Then add the opposites of all $d-1$ additional vectors. Each costs thirteen exceptions, since the added vectors are pairwise orthogonal, each sees its own opposite, and each has twelve nonorthogonal neighbors in the initial configuration. This gives the next slope up to $8d-4$. All added directions are normalized and scaled as before.

To reach the boundary $6d-3$ instead, remove a single vector on the first axis from the initial configuration. Its line is nonorthogonal to five others in its block, so this saves eleven exceptions. This attains $27d-16$. $\square$

## 6. Four bases and a clique

We now prove that in odd dimension $d\ge3$ arbitrary distinct lines satisfy
$$
a\ge8b-20d+9. \tag{2}
$$
Remove lines of current degree at least eight, since each restoration preserves (2). The internal-edge minimization in §1 with **four** classes now gives $b\le4d$ as every internal degree is at most one. For $b\le4d-2$ the first bound of §4 suffices.

If $b=4d$ the four classes are bases. A paired member has at least two neighbors in each other class by the same moving argument, and thus exactly two by the degree bound seven. Consequently the singleton argument of §1 works verbatim, as does the two-basis support argument. Each of the six cross counts is at least $2d+1$, and at least $2d+2$ when both bases are orthogonal. If $j$ classes contain internal edges, then
$$
a\ge12d+6+j+\binom{4-j}{2}\ge12d+9.
$$

It remains to show $a\ge12d+1$ at $b=4d-1$. Suppose $a\le12d$. By §4, maximum degree six would force $b\le4d-2$. Deleting any vertex of degree seven leaves at least $6(4d-2)-12d+5=12d-7$ edges by §4, so $a=12d$ and each such deletion gives equality in that line bound. Equality in the line bound of §4 forces maximum degree at most six, by applying the same bound after a one-vertex deletion. Hence **all degree-seven vertices form a clique** $S$. Its size $p$ satisfies
$$
6=2a-6b\le p\le8.
$$
Every member of $S$ has $8-p$ neighbors outside $S$.

Write $r$ for the dimension of the span of $S$. For any $k$ independent members of $S$, at most $k(8-p)$ outside lines have a neighbor among these members. The remaining outside lines lie in dimension $d-k$ and number at most $4(d-k)$ by the four-class partition, which needs no parity. Thus
$$
4d-1-p-k(8-p)\le4(d-k),\qquad k(p-4)\le p+1 .
$$
Taking $k=r$ shows $2\le r\le3$, and $r=3$ requires $p=6$.

If $r=2$, every outside line meeting $S$ nonorthogonally has at least $p-1$ neighbors in $S$. The lines orthogonal to the plane have maximum degree at most six, and lie in odd dimension $d-2$. Their number is at most $4(d-2)-2$ by §4 (also true in dimension one, since there is at most one line). Hence at least $9-p$ outside lines meet $S$ nonorthogonally. This is impossible as $(9-p)(p-1)>p(8-p)$ for $p=6,7,8$.

If $r=3$, at least five outside lines have a neighbor in $S$, since there are at most $4(d-3)$ in its orthogonal complement. There are just twelve edges from $S$ to the outside, so some such outside line has at most two neighbors in $S$. Its perpendicular space cuts the span of $S$ in a plane containing $u\ge4$ members of $S$, with $u\le5$. Every outside line nonorthogonal to this plane has at least $u-1$ neighbors among those $u$, so there are at most $\lfloor2u/(u-1)\rfloor=2$ such lines. At least three of the five outside lines therefore meet $S$ nonorthogonally while being perpendicular to the plane. All three are nonorthogonal to **every** member of $S$ off the plane, since the space in the span perpendicular to the plane has dimension one. Each such member would have at least three outside neighbors instead of two. This finishes the proof of (2).

## 7. Two more exact intervals

On the specified sphere the antipodal completion of §2 works for any positive integer slope $L$, adding an opposite at exceptional degree at most $L-1$ and deleting the unpaired point otherwise. On paired lines the score is $(2L-1)b-4a$.

* For $L=16$, if $b\le4d-2$, §4 gives $31b-4a\le7b+48d-20\le76d-34$. For $b\ge4d-2$, (2) gives $31b-4a\le80d-b-36\le76d-34$.
* For $L=17$, deleting a line of degree at least nine strictly increases the score. At maximum degree eight, $4b\ge a\ge8b-20d+9$, so $b\le5d-3$. Hence $33b-4a\le b+80d-36\le85d-39$.

For unrestricted points use the deletion and nonspherical estimate of §2 at each of these slopes. In the nonspherical case after deleting all points of current exceptional degree at least $L$, [A, Lemma 4] gives the following bounds on the remaining scores for $d\ge31$:
$$
16n-e\le\frac{4063}{58}(d+2)<76d-34,\qquad
17n-e\le\frac{2439}{31}(d+2)<85d-39+1.
$$
The second bound uses integrality of the score.

For attainment start at $8d-4$ points from §5. In each plane add one perpendicular pair of points from a fresh quarter-turn orbit. In the three-dimensional block add the two directions
$$
-e_1+e_2-e_3,\qquad e_2+e_3
$$
with just these orientations, again normalized and scaled. The first is perpendicular to precisely $e_1+e_2$ and $e_1-e_3$ among the preceding ten lines. The second is perpendicular to precisely $e_1$ and $e_2-e_3$ there. They are perpendicular to one another. Thus each of the $d-1$ added points costs sixteen exceptions, and adding their opposites costs seventeen each. The two formulas coincide at $9d-5$, and the first also agrees with §4 at $8d-4$. This proves attainment throughout both intervals. $\square$

## 8. Five bases

We claim the further support inequality
$$
a\ge10b-30d+14 \qquad(d\ge3\text{ odd}). \tag{3}
$$
Remove lines of current degree at least ten, so $b\le5d$ by partitioning into five classes. At $b=5d$ the calculation of §6 applies with five full bases. Each paired member has at least two neighbors in each other basis and hence exactly two, since its total degree is at most nine. The singleton and cross-count arguments in §1 apply. With $j$ classes containing internal edges, we obtain
$$
a\ge20d+10+j+\binom{5-j}{2}\ge20d+14.
$$
For $b\le5d-3$ inequality (2) suffices. For $b=5d-2$ the first calculation in the following lemma supplies the required $20d-6$ edges.

### The case of five bases missing one line

**Lemma.** For odd $d\ge3$, any $5d-1$ distinct lines through the origin in $\mathbb R^d$ have at least $20d+4$ nonorthogonal pairs.

*Proof.* Join nonorthogonal pairs. We use two size bounds, both hereditary under taking subsets. In dimension $m$, maximum degree at most nine gives at most $5m$ lines by the minimum-internal-edge partition of §1 into five classes. In odd dimension $m$, maximum degree at most eight gives at most $5m-3$ lines by §7, since $4b\ge a\ge8b-20m+9$. The latter size bound also holds when $m=1$, since there is at most one line.

On $5d-2$ lines, (2) gives $a\ge20d-7$. Equality in (2) forces maximum degree at most eight by applying (2) after each single deletion. This contradicts the second size bound. Thus $5d-2$ lines have at least $20d-6$ edges.

Suppose now that $5d-1$ lines have $a\le20d+3$. Deleting one vertex shows that the maximum degree is at most nine, and the second size bound forces a vertex of degree nine. Hence $a=20d+3$. Write $S$ for the degree-nine vertices, $p=|S|$. Then
$$
p\ge 2a-8(5d-1)=14.
$$
No three members of $S$ are mutually orthogonal, since deleting them would leave $20d-24$ edges on $5d-4$ lines, one fewer than (2) permits.

**There is no clique of seven in $S$.** Suppose $C$ is such a clique and put $r=\dim\langle C\rangle$. Let $X$ consist of the lines outside $C$ with a neighbor in $C$, and put $q=|X|$. Each member of $C$ has just three neighbors outside $C$. A basis chosen from $C$ sees all of $X$ between its members, and the lines outside $C\cup X$ lie in dimension $d-r$. Hence
$$
5r-8\le q\le 3r,
$$
so $2\le r\le4$. Whenever a plane $P$ contains $u\ge4$ members of $C$, each member of $X$ not perpendicular to $P$ sees at least $u-1$ of those $u$. Thus at most $\lfloor 3u/(u-1)\rfloor\le4$ members of $X$ are not perpendicular to $P$.

If $r=4$, then $q\ge12$. There are only 21 edges from $C$ to $X$, so some member of $X$ sees just one member of $C$. The other six span a space $W$ of dimension three, as they lie in a proper hyperplane of $\langle C\rangle$ and deleting one line lowers rank by at most one. At least $q-3\ge9$ members of $X$ see one or more of these six. There are 18 edges to them from the six, so one sees at most two of the six. Its perpendicular plane in $W$ contains at least four of the six. At most four members of $X$ see this plane, so at least five see $W$ while perpendicular to the plane. Each of these five sees every one of the six off that plane, since its projection onto $W$ is a nonzero normal to the plane. This exceeds the budget of three for any such member.

If $r=3$, then $q\ge7$. Some member of $X$ sees at most three members of $C$. The perpendicular plane $P$ it cuts out in $\langle C\rangle$ contains $u\ge4$ members of $C$. At most four members of $X$ see $P$, and at most three are perpendicular to $P$, since each of the latter sees every member of $C$ off $P$. Thus $q=7$ and exactly four see $P$. The bound $4(u-1)\le3u$ forces $u=4$ and equality. Each of those four members of $X$ sees exactly three of the four members of $C$ in $P$, omitting a different one each time. None sees any of the three off $P$, whose budgets are exhausted. Those three off $P$ span at least two dimensions, so the four nonzero projections onto $\langle C\rangle$ must all be parallel. They cannot omit different members in $P$.

If $r=2$, then $P=\langle C\rangle$ and $3\le q\le\lfloor21/6\rfloor=3$. Each of the three members of $X$ sees all seven members of $C$. There are $5(d-2)-1$ lines outside $C\cup X$, all perpendicular to $P$. If some $x\in X$ were outside $P$, at most $5(d-3)$ of these lines would also be perpendicular to $x$ by the first size bound. This would give $x$ at least $7+4$ neighbors. Hence all ten lines of $C\cup X$ lie in $P$, with at least 44 edges among them, since only the three members of $X$ can have an orthogonal pair and they have at most one. For $d=3$ the remaining four lines cannot fit in dimension one. Otherwise (2) in dimension $d-2$ gives at least $20(d-2)+1$ edges among the remaining lines, for a total of at least $20d+5$. This proves the claim.

**The rank of $S$.** For $s\in S$ let $h_s$ count its orthogonal partners in $S$. They form a clique, so $p-10\le h_s\le6$ and $14\le p\le16$. Thus $s$ has $10-p+h_s\le16-p$ neighbors outside $S$.

Write $k=\dim\langle S\rangle$. If $k\le3$, any two members of $S$ have at most one common orthogonal partner in $S$. Also any two sharing an orthogonal partner are adjacent. Counting pairs sharing a partner gives the contradiction
$$
6p\le\sum_{s\in S}\binom{h_s}{2}
\le\binom p2-\tfrac12\sum_{s\in S}h_s
\le\binom p2-2p<6p.
$$

Let $Q$ be the set of lines outside $S$ with a neighbor in $S$. A basis chosen from $S$ sees all of $Q$, so $|Q|\le k(16-p)$. For $k\ge5$ the first size bound in dimension $d-k$ gives $|Q|\ge5k-p-1$. For $k=4$ the lines perpendicular to $S$ have maximum degree at most eight and lie in odd dimension $d-4$, so the second size bound gives $|Q|\ge22-p$. Comparing bounds, the only possibilities are $p=14$ and $k\in\{4,5\}$, with $|Q|=2k$.

Equality requires every member of every basis chosen from $S$ to have exactly two neighbors in $Q$, with these neighbor sets disjoint within each basis. Any pair of distinct lines of $S$ extends to such a basis. Consequently the whole of $S$ has $2p$ distinct neighbors in $Q$, contradicting $|Q|=2k$. $\square$

This proves (3), since restoring each removed line creates at least ten edges.

## 9. Two more points and a new interval

The spherical scores of §7 now give the following bounds on $Ln-e$.

* At $L=18$, delete lines of degree at least nine to increase $35b-4a$. Then $b\le5d-3$, so (2) gives $35b-4a\le3b+80d-36\le95d-45$.
* At $L=19$, for $b\le5d-3$ use (2) to get $37b-4a\le5b+80d-36\le105d-51$. Otherwise use (3) to get $37b-4a\le120d-3b-56\le105d-50$.
* At $L=20$, for $b\le5d-3$ use (2) to get $39b-4a\le7b+80d-36\le115d-57$. Otherwise (3) gives $39b-4a\le120d-b-56\le115d-54$.

For unrestricted points, again delete points of exceptional degree at least $L$. For $L=20$, [A, Lemma 4] gives the required bound in the nonspherical case. For clarity at the two intermediate slopes we use the same matrix estimate directly. Its proof in [A, §§3–4] uses the sparsity bound $L$ and the independence of every three columns, with no congruence condition on $L$. In detail, in the nonspherical case take the matrix of one minus squared distance. It has rank $r\le d+2$, at most $L$ nonzero entries per row and per column, and any three or fewer columns independent by [A, §3]. With $w_i=L-1-\deg(i)$ for exceptional degrees, let $D=\sum w_i$ and $W$ be the sum for a row basis chosen greedily in decreasing order of weight. For each integer threshold $t\ge1$, the rows of weight at least $t$ number $s$ and have rank $b'$ equal to the number selected there. Restrict to $b'$ spanning columns for these rows. There are at most $b'$ rows with only one nonzero entry, and each column has at most $L-1$ nonzeros on those rows (if indexed there use symmetry and the weight condition, otherwise its diagonal is missing).
Thus $2s-b'\le(L-1)b'$. Summing gives $2D\le LW$. On the full basis of rows put $Z=Lr-W$ and let $p'$ count columns of support one there. The entry reservation in [A, Lemma 4] bounds the number of columns of support two by $(L-1)(r-p')$. In particular $Z\ge 2n-p'$ and $Z\ge 3n+(L-3)p'-(L-1)r$. Adding $L-3$ times the first inequality to the second gives $(2L-3)n+(L-2)W\le(L^2-L-1)r$. Substituting into $2(Ln-e)=(L+1)n+D$ gives the bound $B_L(d+2)$ from [A] as before. In all three cases it suffices, since
$$
\begin{aligned}
B_{18}(d+2)&=\tfrac{5795}{66}(d+2)<95d-45 &&(d\ge31),\\
B_{19}(d+2)&=\tfrac{682}{7}(d+2)<105d-50 &&(d\ge33),\\
B_{20}(d+2)&=\tfrac{7959}{74}(d+2)<115d-54 &&(d\ge37).
\end{aligned}
$$

To realize the bounds start with the $10d-6$ points from §7. Add one normalized and scaled point along $e_1+e_2-e_3$. Among the twelve existing directions in the three-dimensional block this is perpendicular exactly to $e_1-e_2,e_1+e_3,e_2+e_3$. Thus it costs eighteen exceptions, and adding its opposite costs nineteen. The three-dimensional block now consists of the two orientations of each line generated by a nonzero vector in $\{-1,0,1\}^3$. These thirteen directions are the familiar [Yu–Oh rays](https://arxiv.org/abs/1109.4396) from quantum contextuality. We use them here in a unit-distance construction. Add up to two points in each remaining plane from a fresh quarter-turn orbit, perpendicular when both are used. Each of these $d-3$ available points costs twenty exceptions. This reaches $11d-7$ and gives the constructions at every stated size. $\square$

## 10. Lowering the dimension thresholds

For clarity §§2–9 proved the results first at simpler thresholds. We now obtain the remaining dimensions in the theorem, still by working in the nonspherical case after deleting all points of exceptional degree at least $L$. This section uses the matrix setup of [A, §§3–4] as in §9, and refines the weighted count there.

Write $S=Ln-e$, and let $B$ be the greedy row basis of the symmetric matrix $M$ of one minus squared distance. Retain the notation $D,W,r,Z$ of §9 and let $z$ be the sum over columns of the positive part of their support size on $B$ minus two. In particular at most $z$ columns have three or more entries there. We claim
$$
(4L-6)S\le (L+1)(L^2-L-1)r-(L-3)\big(W+(L+1)z\big). \tag{4}
$$
Indeed, the bound $Z\ge2n-p'$ in §9 improves to the identity $Z=2n-p'+z$, so
$$
(2L-3)n+(L-2)W+(L-3)z\le(L^2-L-1)r. \tag{5}
$$
At each weight threshold of §9 use the $s$ rows and $b'$ retained columns there. If $p_1,p_2$ count restricted rows of support one and two, then $p_2\le(L-1)(b'-p_1)$. The singleton positions are distinct and every support of size two uses a position without a singleton, by independence in triples, preserved by retaining spanning columns. Each column has at most $L-1$ nonzeros on those rows. Thus the entry count $Z'$ satisfies
$$
(L-1)b'\ge Z'\ge 2s-p_1,\qquad Z'\ge3s+(L-3)p_1-(L-1)b'.
$$
Eliminating $p_1$ gives $(2L-3)s\le(L-1)^2b'$. Summing over the positive integer thresholds yields $(2L-3)D\le(L-1)^2W$. Combine this with (5) and $2S=(L+1)n+D$ to obtain (4).

**The cost of small supports.** Let $K=M[B,B]$. It is invertible, since restricting columns to the row basis preserves all their linear relations, and the columns indexed by $B$ are independent by symmetry. On the index set $B$ join distinct positions of a nonzero entry of $K$. In a connected component of size $c\ge2$, summing the graph degrees minus one gives at least $c-2$. Since every diagonal entry is one, this is a contribution of at least $c-2$ to $z$. Consequently each component has size at most $2+z$ and the union of any two components has size at most $4+z$.

For each index $v$ outside $B$ with column support on $B$ of size at most two, let $T_v$ be the support of $K^{-1}M[B,v]$. By symmetry these coefficients express row $v$ in terms of rows of $B$. We have
$$
3\le u:=|T_v|\le4+z.
$$
The lower bound follows from independence in triples. For the upper bound $K^{-1}$ is block diagonal on the components, so only the at most two components touched by the column can participate. Similarly each $i\in B$ belongs to at most $L(2+z)$ sets $T_v$, since the column of any such $v$ must have an entry in the component of $i$, and each row has at most $L$ nonzero entries.

The rows indexed by $T_v$ have $Lu-\sum_{i\in T_v}w_i$ nonzero entries in total. Columns with just one entry there force nonzero entries of row $v$ by the row representation. These contribute at most $L$ entries. Among columns with support size two on $B$, those with both positions in $T_v$ contribute at most $4\binom u2$ entries, by independence in triples. All columns of larger support on $B$ contribute at most $3z$ entries in total, since $h\le3(h-2)$ for $h\ge3$. Consequently
$$
\sum_{i\in T_v}w_i\ge (u-1)(L-2u)-3z.
$$
There are at least $n-r-z$ such indices $v$. With $F(L,z)$ the minimum of the last right hand side at $u=3,4+z$ (the quadratic is concave), we get, whenever $F(L,z)>0$,
$$
(n-r-z)F(L,z)\le L(2+z)W. \tag{6}
$$

**Integer check.** For the target $S\le Cd-A$, suppose instead $S\ge S_0=Cd-A+1$. Put $R=d+2$ and
$$
H=\left\lfloor\frac{(L+1)(L^2-L-1)R-(4L-6)S_0}{L-3}\right\rfloor.
$$
By (4), for integers $0\le z\le\lfloor H/(L+1)\rfloor$ we have
$$
W\le U=H-(L+1)z,\quad
D\le V=\left\lfloor\frac{(L-1)^2U}{2L-3}\right\rfloor,\quad
n\ge N=\left\lceil\frac{2S_0-V}{L+1}\right\rceil .
$$
The table gives $(N-R-z)F(L,z)-L(2+z)U$ in increasing order of $z$, with all $F$ used positive. Each positive entry contradicts (6).

| L | C | A | d | H | Margins starting at z = 0 |
|---|---|---|---|---|---|
|12|45|19|21|26|684, 97, see below|
|13|52|22|23|20|1356, 1026|
|16|76|34|27|55|1920, 1423, 1414, 292|
|16|76|34|29|2|4416|
|17|85|39|29|53|2928, 2433, 2508|
|18|95|45|29|47|3900, 3549, 3834|
|19|105|50|31|40|5500, 5254, 5720|
|20|115|54|33|97|3876, 2590, 2068, 2357, 3432|
|20|115|54|35|32|7876, 7740|

For $L=12,d=21,z=2$, we have $W=D=0$ and $n\ge143$. This contradicts (5) since $21\cdot143+18>131\cdot23$.

For the boundary argument of §3 we also need to rule out nonspherical equality $S=45d-19$ for $L=12,d=21,n=6d-3=123$ with maximum exceptional degree at most nine. Here no deletion is required. Equation (4) gives $W\le30$, hence $D\le\lfloor121\cdot30/21\rfloor=172$, whereas $D=2\cdot926-13\cdot123=253$. This completes the proof at the advertised thresholds. $\square$

## 11. The next interval, to within two pairs

For $11d-7\le n\le12d-10$, in odd dimension $d\ge35$ (or $d\ge3$ on the specified sphere), we have
$$
21n-126d+59\le E_d(n)\le21n-126d+61.
$$
For the upper bound continue the construction by adding the opposites of the $d-3$ newest points in the planes, each at cost 21. For the lower bound on the sphere use §7 at slope 21. Delete lines of degree at least eleven, which increases $41b-4a$. Now $5b\ge a\ge10b-30d+14$ by (3), so $b\le6d-3$ and
$$
41b-4a\le b+120d-56\le126d-59.
$$
For unrestricted points use the same point deletion as in §9. In the nonspherical case $B_{21}=4609/39$ gives $B_{21}(d+2)<126d-59$ for $d\ge39$. For the two smaller odd dimensions use the calculation of §10 with the following rows.

| L | C | A | d | H | Margins starting at z = 0 |
|---|---|---|---|---|---|
|21|126|59|35|89|5802, 4608, 4284, 4830, 6264|
|21|126|59|37|21|10218|

This proves the two-sided estimate. To reach the upper construction by this support method it would suffice to exclude equality in (3) at $b=6d-4$ and $b=6d-3$ in the degree-ten reduction. We have not established those exclusions.

The external ingredients in this argument are the statements and supporting counts of (14), Lemmas 3–4 and Theorem 4 of [A]. The argument does not assert that the new range has been formalized. OpenAI Codex wrote the proof and accompanying checks under user direction.
