# Five supporting lines in the orchard problem

**aperezlillo · 31 December 2026 · Partial result on [Erdős #669](https://erdosproblemaday.com/problem/669)**

Take $n$ distinct points on five distinct parallel lines in the real plane. Let $T$ count the lines meeting every support at a selected point. Call the support positions *rational* if every four of their abscissae, after rotating the supports to be vertical, have rational cross ratio.

**Theorem.** For arbitrary positions and heights,
$$
 T\le n^2/48+132.
$$
For rational positions, $T\le n^2/48+6$.

Over configurations of $n$ points admitting a cover by **five arbitrary lines**, the maximum number of lines containing exactly five of them, or at least five, is between $n^2/56-O(1)$ and $n^2/48+O(1)$. The upper coefficient improves the $4/175$ obtained by dropping a largest class and applying the four-support bound. The lower coefficient is from the earlier arithmetic construction. The [addendum](GAP.md) further gives a strict asymptotic improvement over $1/48$ without an explicit gap size. Neither the sharp constant on five supports nor the unrestricted limits in Erdős's question are determined here.

We use two preceding results for four parallel supports.

* [The chain and splitting note, §§1–3](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/f8af7fd65f8b109a41343999d317d6cf7539286d/PROOF.md) gives the obstruction to two connected crossing pairs, and the bound $(2-\sqrt2)st+3$ for an array indexed by an opposite pair of classes of mean size $s$, with the other opposite pair of mean size $t$. Both arguments apply when counting only a subset of the fourfold transversals. Paths in the first argument use only the selected edges, and omitting cells preserves both chain bounds in the second.
* [The four-support theorem](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/0676f37352fb14fe9dc12c66b78c012c2e4693d8/PROOF.md) bounds all fourfold transversals by $N^2/28+6$ for $N$ points. We adapt its [two-embedding method](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/0676f37352fb14fe9dc12c66b78c012c2e4693d8/LOWER.md) in §§3–5 below.

The classes of selected points are labelled in cyclic order of the abscissae on the real projective line. Two levels in distinct classes determine at most one transversal. A pair graph has these two classes as vertices and one edge for each fivefold transversal. Two pairs cross when their endpoints alternate in cyclic order, making them opposite pairs of the four corresponding classes.

## 1. Two disconnected crossing pairs

Suppose the rational assertion fails for the smallest $n$. There are at least two transversals and no isolated levels, since deleting one would contradict minimality. Consider the five diagonals of the pentagon on the classes. The crossing graph on these diagonals is a cycle of length five. Two crossing diagonals cannot both have connected pair graphs. Indeed, for the four corresponding abscissae $u_1<u_2<u_3<u_4$, the obstruction cited above would make
$$
 \frac{(u_3-u_2)(u_4-u_1)}{(u_3-u_1)(u_4-u_2)}
$$
an algebraic integer, impossible for a rational strictly between zero and one. At most two diagonals therefore have connected pair graphs. At least two of the disconnected diagonals cross, as a five-cycle has independence number two.

Call the five classes $A,B,C,D,E$ in cyclic order so that $BD,CE$ are disconnected. Write $a,b,c,d,e$ for their sizes divided by $n$. By reversing the order if necessary,
$$
 s=(b+d)/2\le(c+e)/2,\qquad s\le(1-a)/4.
$$
Partition the connected components of $BD$ into two nonempty groups. Write $x\le y$ for the mean sizes of the two parts within each group, again divided by $n$. Thus $x+y=s$. The smaller group gives at most $x^2n^2$ transversals by the pair bound. Deleting its $2xn$ levels loses exactly its transversals, so minimality implies
$$
 x^2>\frac{1-(1-2x)^2}{48},\qquad x>1/13.
 \tag{1}
$$

For a group of mean size $vn$ use just the condition supplied by $A$. Its number of transversals is at most
$$
 n^2 g(v,a)+1/4,\qquad
 g(v,a)=v^2-\tfrac14(2v-a)_+^2 .
 \tag{2}
$$
In fact let the array on $B,D$ have dimensions $P,Q$, and put $r=an$. Orient its two axes so the interpolated height on $A$ increases along both. Peel off the bottom row and then the rightmost column of the remaining rectangle, and repeat. These disjoint chains have lengths $P+Q-2i+1$ for $1\le i\le\min(P,Q)$, each with at most $r$ occupied cells. When $0<P+Q-r\le2\min(P,Q)$ the total deficit is at least $\lfloor(P+Q-r)^2/4\rfloor$. Use $PQ\le v^2n^2$ and the fact that squares modulo four are zero or one. If $r<|P-Q|$, the row or column bound $r\min(P,Q)\le r(vn-r/2)$ suffices. For $r\ge P+Q$ the product bound proves (2).

## 2. The exceptional small group

If $y<a/2$, then $4x+6y<1$, hence $x<1/10$ and
$$
 T/n^2\le x^2+y^2\le x^2+(1-4x)^2/36\le1/50
$$
by checking the endpoints $1/13,1/10$ of this convex quadratic. Otherwise (2) gives
$$
 \begin{aligned}
 (T-1/2)/n^2&\le g(x,a)+g(y,a)\\
 &=as-a^2/2+(a/2-x)_+^2\\
 &\le 1/48-\tfrac34(a-1/6)^2+(a/2-x)_+^2.
 \end{aligned}
$$
A violation requires $x<a/2-(\sqrt3/2)|a-1/6|$. Together with (1), this implies
$$
 1/13<x<1/12,\qquad 2/13<a<0.185,
 \tag{3}
$$
using $\sqrt3/2>0.86$. Indeed the upper bound on $x$ peaks at $a=1/6$ and falls on the right with slope less than $-0.36$. At $a=0.185$ it is already below $1/13$. When $x\ge 2/25$ we get the sharper $a<0.176$ in the same way. All terminating decimals denote exact rationals.

Delete the smaller group, then drop $C$ and apply the four-support bound to the remainder. This gives
$$
 (T-6)/n^2\le x^2+(1-2x-c)^2/28 .
$$
For $c\ge0.21$ the right side is below $1/48$ by convexity in $x$ and the two endpoint checks in (3) at $c=0.21$. Consequently $c<0.21$.

Finally use the two-chain bound on the larger group indexed by $B,D$ with opposite classes $A,C$. It gives
$$
 (T-3)/n^2\le x^2+(2-\sqrt2)y(a+c)/2
 \le x^2+0.586\left((1-a)/4-x\right)(a+0.21)/2<1/48 .
$$
The last expression is increasing in $a$ on (3), since $1-2a-4x-0.21>0$, and convex in $x$. For $x\in[1/13,2/25]$ substitute $a=0.185$ and both endpoints of that interval. For $x\in[2/25,1/12]$ instead substitute $a=0.176$ and both endpoints. These four evaluations give the strict inequality. This proves the rational assertion.

## 3. Five lifted classes

Now suppose the general assertion fails for the smallest $n$. Some quadruple has irrational cross ratio by §§1–2. Dropping a largest class always gives the estimate
$$
 T\le 4n^2/175+6 .
 \tag{4}
$$
This suffices for $n\le249$, so $n\ge250$. The degree $d_v$ of a level is its number of incident transversals. Deleting it gives $d_v>(2n-1)/48$, so $d_v\ge n/24$ by integrality. Also $d_v\le(n-1)/4$. Every class has size $pn$ for some $0.09<p<0.24$. Indeed pairing with a smallest other class gives $p(1-p)/4>1/48$, and dropping that class of size $pn$ gives $(1-p)^2/28>1/48$.

Each transversal is a pair of line parameters, and each height is a linear form in them. Change parameter coordinates and rescale individual heights to make the five forms
$$
 x,\quad y,\quad x+y,\quad x+r y,\quad x+s y .
$$
This is possible by taking two independent forms as coordinates and normalizing the third. The scalars $r,s$ are distinct and outside $\{0,1\}$. They are the two remaining projective coordinates after taking the first three to $0,\infty,1$, so at least one is irrational. Reorder to make $r$ irrational.

Put $K=\mathbb Q(r,s)$. Choose an embedding $\sigma:K\to\mathbb C$ with $\sigma(r)\ne r$. For algebraic $r$ choose a different conjugate and for transcendental $r$ use $r+1$. Extend to $s$ by choosing a root of the transformed minimal polynomial if algebraic over $\mathbb Q(r)$, or a transcendental over the image field otherwise.

Call a quadruple separating if its cross ratio changes under $\sigma$. This is independent of the order, because a permutation acts on the cross ratio by an invertible rational transformation. **At most one quadruple fails to separate.** Otherwise normalize the three entries common to two such quadruples to $0,\infty,1$. Both remaining normalized coordinates would be fixed, hence all cross ratios, contradicting $\sigma(r)\ne r$.

For each chosen class $X$ select three others making a separating quadruple, with their total size at most $11n/16$. Indeed among the four others at most one choice of omitted class is forbidden. If one is forbidden, of size $pn$, omit a largest of the remaining three. The retained three have total fraction at most $2(1-0.09)/3+0.24/3<11/16$. If none is forbidden the same argument works by forbidding any one.

On the finite-dimensional $K$-space spanned by the rescaled levels take a $\sigma$-semilinear map $\phi$ to $\mathbb C$ injective on each class. In a basis this sends coordinates $(t_i)$ to $\sum_i c_i\sigma(t_i)$, and the forbidden $c$ lie on a finite union of proper complex hyperplanes. Lift each level to $(v,\phi(v))$.

We show that no lifted class lies on a nonzero polynomial of total degree at most three. For the separating quadruple of $X$, order the other three by increasing size as $Y,Z,W$. In each coordinate normalize the first three forms as above. These invertible diagonal rescalings preserve separate injectivity and the polynomial condition. The equations become
$$
 z=x+y,\qquad w=x+D y,
$$
where the vectors are lifted levels and $D$ is diagonal with distinct nonzero entries, since the fourth projective coordinate and its image differ. Set $M=11n/48$, so $|Y|+|Z|+|W|\le3M$.

An affine line $L$ containing some of the first levels accounts for at most $M^{3/2}$ solutions. If it is coordinate-parallel it contains at most one level. Otherwise the ordered pair $(L+y,L+Dy)$ determines $y$, since a difference in the direction of $L$ cannot map under $D$ into that direction unless zero. With
$$
 a_y=|Z\cap(L+y)|,\qquad b_y=|W\cap(L+Dy)|,
$$
we have $\sum_y a_y b_y\le |Z||W|$, because each pair of points determines its two parallel lines. For fixed $y$ the solutions contribute at most $\min(a_y,b_y)$. Summing gives at most $\sqrt{|Y||Z||W|}\le M^{3/2}$.

For an irreducible curve of degree $d=2$ or $3$, its distinct translates by $y\in Y$ have pairwise intersection size at most $d(d-1)$. Subtracting their equations leaves a polynomial of degree at most $d-1$. It is nonzero, since invariance under a nonzero translation implies invariance along the entire complex line of translations by polynomial identity. Then the original polynomial would depend on just one linear coordinate and factor. The intersection estimate follows from Bézout's theorem, as there is no common component.

If $N$ solutions have $x$ on this curve, pairs of them with the same $z$ use distinct $y$ and are bounded in number by $d(d-1)\binom{|Y|}2$. Cauchy–Schwarz gives
$$
 N^2\le |Z|(N+d(d-1)|Y|^2),\qquad
 N\le |Z|+\sqrt{d(d-1)|Z|}\,|Y|\le dM^{3/2}.
$$
Indeed $|Z|\le3M/2$, $|Y|^2|Z|\le M^3$ since $2|Y|+|Z|\le 3M$, and $3/(2\sqrt M)+\sqrt{d(d-1)}<d$ at $n\ge250$. Factoring the alleged polynomial thus gives $T\le3M^{3/2}<n^2/48$, as $768(11/16)^3<250$. This proves the exclusion.

## 4. A trace bound for reciprocal degrees

On the set of solutions with counting measure consider the five spaces of functions depending on just one class. For each such space the indicators of its levels divided by $\sqrt{d_v}$ form an orthonormal basis. Summing squared absolute inner products between bases over pairs of classes gives
$$
 R=\sum_{e}\sum_{\{u,v\}\subset e}\frac1{d_u d_v}
$$
by uniqueness for any pair of levels. The sum is invariant under unitary changes of basis. Choosing the unit constant first in every space accounts for ten, leaving $R-10$ on the centered spaces.

In each class center and orthonormalize the following seven functions in the indicated order, writing $v'=\phi(v)$,
$$
 v,\quad v',\quad v^2,\quad (v')^2,\quad vv',\quad v^3,\quad (v')^3.
$$
The polynomial exclusion proves their independence after centering. Order the resulting 35 vectors by function first, then by class. Their combined Gram matrix $G$ has trace 35 and $\operatorname{tr}(G^2)\le35+2(R-10)$ by extending these lists to full bases. The ten linear vectors span at most four dimensions. Adding the pure squares brings the bound to ten, since each embedding contributes at most three new quadratic monomials in two parameters. Adding mixed products and pure cubes brings the total rank to at most $10+4+4+4=22$. Centering and the ordered orthonormalizations preserve these bounds.

For the decreasing eigenvalues padded with zeros, the sums of the largest four and ten are therefore at least 10 and 20 respectively. Indeed project onto the range of the respective principal submatrix of the first ten or twenty vectors and extend that projection by zero. Its trace pairing with $G$ is the trace of that submatrix and is bounded by the corresponding largest eigenvalue sum by diagonalization. Thus the spectrum majorizes the decreasing vector with four entries $10/4$, six entries $10/6$, twelve entries $15/12$ and zeros, by concavity of the partial sums between the breakpoints. Convexity of the square gives
$$
 35+2(R-10)\ge\operatorname{tr}(G^2)
 \ge 100/4+100/6+225/12,
 \qquad R\ge545/24 .
 \tag{5}
$$

## 5. A finite contradiction

Give each solution mass $48/n^2$ and label each of its five vertices by $x_v=n/(24d_v)\in[0.16,1]$. Write $S$ for the sum and $H$ for the sum of the ten pairwise products on a tuple. Independently for each vertex round its label to one of the neighboring
$$
 y_i=(8+7i)/50,\qquad 0\le i\le6,
$$
preserving expectation and leaving grid values fixed. Let $\nu$ be the expected measure of sorted rounded tuples. Counting each vertex $d_v$ times and using independence and (5) gives
$$
 \int 1\,d\nu\ge1,\qquad \int S\,d\nu=2,\qquad \int H\,d\nu=R/12\ge545/288.
 \tag{6}
$$

For $0\le j<6$ retain all vertices rounded to at most $y_j$ and write $p_j$ for the expected retained fraction. On a type $Y$ with $r_j$ entries retained set
$$
 P_j=\tfrac12\sum_{y\le y_j}y+\tfrac7{400}\#\{y=y_j\text{ or }y=y_{j+1}\},
 \quad F_j=\tfrac{175}{192}\mathbf1_{r_j=5},
 \quad B_j=\tfrac5{96}\binom{r_j}{2},
$$
using multiplicities. With $\varepsilon=3/500$ we have
$$
 p_j\le\int P_j\,d\nu,\qquad
 \int F_j\,d\nu\le p_j^2+\varepsilon,\qquad
 \int B_j\,d\nu\le p_j^2.
 \tag{7}
$$

Indeed $p_j$ is the expected integral of half the sum of the original labels retained. Replacing an original label by its rounded value here loses nothing in expectation unless it straddles the threshold, when the loss after halving is $(7/100)q(1-q)\le7/400$ for retention probability $q$. Both rounded endpoints are counted by the correction. If $N$ is the random number retained then $\mathbb E N^2\le n^2p_j^2+n/4$ by independence. Apply (4) to the retained configuration, with the trivial zero count if any class empties. After accounting for the mass and the factor $175/192$, the error is at most $1/(4n)+6\cdot175/(4n^2)<\varepsilon$. Finally the number of retained pairs from distinct classes has expectation at most $2(np_j)^2/5$, by independence and the sum of products of the five expected class sizes. Each counted pair occurs at most once, proving the last inequality.

The [certificate](certificate.json) and [verifier](verify.py) prove (6) and (7) incompatible. The procedure is as follows. On a box $L_j\le p_j\le U_j$ use $p_j^2\le (L_j+U_j)p_j-L_jU_j$ and $p_j^2\le U_j^2$. The following functions have integrals at most the indicated bounds.

| Index | Function | Bound |
|---|---|---|
| $j$ | $-P_j$ | $-L_j$ |
| $6+j$ | $F_j-(L_j+U_j)P_j$ | $\varepsilon-L_jU_j$ |
| $12+j$ | $B_j-(L_j+U_j)P_j$ | $-L_jU_j$ |
| $18+j$ | $F_j$ | $\varepsilon+U_j^2$ |
| $24+j$ | $B_j$ | $U_j^2$ |
| 30 | $-1$ | $-1$ |
| 31 | $S$ | $2$ (equality) |

Read the certificate in preorder starting with $[0,1]^6$. An integer $j$ splits the interval for $p_j$ at its midpoint. Visit the upper half first, raising every lower endpoint from $j$ onwards to at least that midpoint. Next visit the lower half, reducing every upper endpoint through $j$ to at most that midpoint. This covers all ordered vectors since $p_j$ is nondecreasing. At a leaf the object specifies multipliers by index, defaulting to zero. Divide by $10^8$ and add $10^{-6}$ to multiplier 31 to account for rounding in the search.

The verifier checks nonnegativity except for the free multiplier 31, that the weighted functions dominate $H$ pointwise on the 462 types, and that the weighted bounds sum to strictly less than $545/288$. There are 15 leaves and 6,930 pointwise comparisons. The largest upper bound is $23650103653/12500000000$. All checks use integer or rational arithmetic. Integrating contradicts (6), proving the theorem.

## 6. Five arbitrary supports

If five distinct supporting lines are concurrent in the projective plane, discard their common point if selected and choose a new line at infinity through it, avoiding all remaining selected points and distinct from the supports. The supports become parallel. Any counted line other than a support uses a distinct selected point on each, hence is covered by the theorem. There are at most five further lines.

Otherwise choose four supports which are not concurrent. A counted nonsupport line meets each of these in a distinct selected point lying on just one support. Dualize these points to four pencils of lines whose centers are not all collinear. Choose an affine chart retaining all dual centers and all relevant dual points. Pad each pencil to $n$ lines if necessary, avoiding other centers. The number of such transversals is $O(n^{11/6})$ by [Roche-Newton and Warren, Theorem 1](https://arxiv.org/abs/1805.09188), uniformly in the supports. The lower bound for all large $n$ follows from the [arithmetic construction, Theorem 1 and §6](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/2ac4cfaf08f3590d2b0a49de7214a24101c850cb/PROOF.md), using primitive directions $(1,0)$ and $(j,1)$ for $0\le j\le3$ of determinant sum 14.

This argument and its checks were developed using OpenAI Codex under user direction. No formal certification, human verification or priority is claimed.
