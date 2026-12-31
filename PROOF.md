# Rich lines from parallel arithmetic progressions

**aperezlillo · 31 December 2026 · Partial result on [Erdős #669](https://erdosproblemaday.com/problem/669)**

For $n$ distinct points in the real plane, write $f_k(n)$ and $F_k(n)$ for the maximum number of lines containing exactly $k$ points and at least $k$ points, respectively. Throughout, $k\ge4$. Neither unrestricted limit is determined here.

## Results

A *column* consists of the points $(x,y+jd)$ for $0\le j<m$, with $m$ a positive integer and $d\ne0$. All parameters other than $m$ and the index $j$ can be real. Take $k$ columns at distinct abscissae, with $n$ points in total. The lengths, steps and offsets may differ. Write $T_k(n)$ for the maximum number of nonvertical lines meeting all $k$ columns, and write $f_k^{\rm col},F_k^{\rm col}$ for the two maxima in this class, including the vertical lines.

Let $A_k$ be the minimum area of a convex lattice polygon with exactly $2k$ vertices. Equivalently, by Bárány and Tokushige [1, §2, Claim 1 and the following formula],

$$
 A_k=\min_U A(U),\qquad
 A(U)=\sum_{0\le i<j<k}|\det(u_i,u_j)|,
$$

where the $u_i$ are pairwise nonparallel primitive integer vectors. The determinant definition suffices in the proof below.

**Theorem 1.** Put $A=A_k$. For $n\ge 2A(k+1)$,

$$
 f_k^{\rm col}(n)=T_k(n)=F_k^{\rm col}(n)-k
 =\frac{n^2}{4A}+\frac{k-2}{4}-\delta_k(n).
 \tag{1}
$$

The correction $0\le\delta_k(n)\le k-3/2$ is periodic with least positive integer period $2A$ and computable by the finite minimization in §4. In particular, both restricted limits equal $1/(4A)$. All lower bounds in (1) can be realized by lattice points after rescaling.

**Theorem 2.** For $k=4$ and $n\ge42$,

$$
 f_4^{\rm col}(n)=T_4(n)=F_4^{\rm col}(n)-4
 =\left\lfloor\frac{n^2}{28}+\frac12\right\rfloor.
 \tag{2}
$$

**Consequences for arbitrary point sets.** For every fixed $k\ge4$,

$$
 \frac{3}{2(k-1)(k^2-2k+6)}
 \le \frac1{4A_k}
 \le \liminf_{n\to\infty}\frac{f_k(n)}{n^2}
 \le \limsup_{n\to\infty}\frac{F_k(n)}{n^2}
 \le \frac1{k(k-1)+2g_k}.
 \tag{3}
$$

Here $g_4=1$, $g_5=10/3$, $g_6=67/9$, $g_7=1500\cdot7^3/41209$, and $g_k=648k^3/17689$ for $k\ge8$. If using the additional crossing inequality in Hungerländer's December 2026 preprint [3], one may also take $g_k=\binom r2(k-r-1)$ for $r=\lfloor 2k/3\rfloor$. This improves (3) for $k\ge8$ and gives an upper bound asymptotic to $27/(4k^3)$ as $k$ grows. The lower bounds are independent of all crossing inequalities.

For example, the intervals for the normalized counts at $k=4,5,6$ are $[1/28,1/14]$, $[1/56,3/80]$ and $[1/96,9/404]$. The [earlier tracker report](https://erdosproblemaday.com/report/669) gives $[1/48,1/14]$, $[1/100,1/24]$ and $[1/180,1/36]$. Its $k$ equally spaced columns of equal length are a special case of the class in Theorem 1. The lower bound in (3) improves its $1/[k^2(k-1)]$ for every $k\ge4$.

**Theorem 3.** For all $n\ge k\ge4$,

$$
 f_k(n)\ge f_k^{\rm col}(n)\ge T_k(n)\ge
 \left\lceil\frac{(n-k)^2}{4A_k}\right\rceil .
$$

When $k\to\infty$ with $k=o(\sqrt n)$, the two restricted maxima and $T_k(n)$ are all asymptotic to $n^2/(4A_k)$. In the same range the unrestricted counts satisfy

$$
 (27/16-o(1))\,\frac{n^2}{k^3}
 \le f_k(n)\le F_k(n)\le
 (17689/1296+o(1))\,\frac{n^2}{k^3}.
$$

The upper coefficient becomes $27/4$ with the additional input [3].

## 1. From transversals to a lattice polygon

A nonvertical transversal $y=sx+t$ is parametrized by $p=(s,t)$. With column data $x_i,y_i,d_i,m_i$ its conditions are

$$
 L_i(p)-y_i/d_i\in\{0,\ldots,m_i-1\},\qquad
 L_i(s,t)=(x_i s+t)/d_i .
$$

Write $S$ for the finite set of such parameters. If $S$ lies on a line, all but at most one $L_i$ are injective on that line, so $|S|\le(n-1)/(k-1)$, also valid when $S$ is empty.

Otherwise choose $p_0\in S$. The subgroup $\Lambda=\{v:L_i(v)\in\mathbb Z\ \forall i\}$ is discrete since any two forms are independent. It contains two independent differences of points of $S$. Thus it is a rank-two lattice. In a lattice basis and with origin $p_0$, the parameters become a set $X\subset\mathbb Z^2$ of the same size, and the linear forms have integer coefficients. Dividing each coefficient vector by its positive gcd gives primitive directions $u_i$. For a vector $u$, put

$$
 w_X(u)=\max_{x\in X}u\cdot x-\min_{x\in X}u\cdot x.
$$

We have $\sum_{i<k} w_X(u_i)\le n-k$.

Conversely, take $k$ pairwise nonparallel integer forms $u_i=(a_i,b_i)$, two of which form a unimodular basis. Impose $u_i\cdot x\in\{l_i,\ldots,h_i\}$ with integer endpoints $l_i\le h_i$. The two basis forms force all solutions to be integral. A common substitution $x=(s+ct,t)$ with integer $c$ avoiding the finitely many forbidden values makes every $b'_i=b_i+ca_i$ nonzero. The columns

$$
 \{(a_i/b'_i,j/b'_i):l_i\le j\le h_i,\ j\in\mathbb Z\}
$$

are at distinct abscissae and give precisely these transversals. Clearing denominators by a common dilation preserves incidences.

## 2. Reducing the directions

Include both signs of the $k$ normals and order them counterclockwise as $U=(u_0,\ldots,u_{2k-1})$, so $u_{i+k}=-u_i$. Indices are cyclic. Call the list *smooth* if every consecutive determinant is one.

For fixed noncollinear $X$, choose among **all** lists of $k$ pairwise nonparallel primitive directions a list minimizing first the sum of widths and then $A(U)$. Both are nonnegative integers. This new list still has total width at most $n-k$. It is smooth. Indeed, if consecutive $u,v$ have determinant greater than one, the triangle $0,u,v$ contains a lattice point other than its vertices, by Pick's theorem. After division by the gcd there is a primitive $w=\alpha u+\beta v$, with $\alpha,\beta>0$ and $\alpha+\beta\le1$. This direction is new. Since $w_X$ is subadditive and positively homogeneous, replacing the wider of $u,v$ by $w$ cannot increase the sum of widths. If the widths differ it strictly decreases it. The following tie-breaker adapts the determinant exchange of [1, Claim 2′]. In case of a tie replace the endpoint $u$ with larger or equal

$$
 D(u)=\sum_{j<k}|\det(u,u_j)|.
$$

Then $D(w)\le D(u)$, and the change in area sum is $D(w)-|\det(w,u)|-D(u)<0$. This proves the claim. The same argument using just $D$ proves that every minimizer of $A(U)$ is smooth.

Up to integral changes of basis there are finitely many smooth lists for fixed $k$. Map a consecutive pair to $(1,0),(0,1)$. The rest of the half-turn lies in the cone from $(0,1)$ to $(-1,0)$. Every smooth subdivision of this cone results from inserting sums of neighbors. To see this, write rays in the basis of the cone and take an interior ray maximizing the sum of its two coordinates. This sum is at least two. The neighboring rays have strictly smaller sums, since two vectors with the same coordinate sum greater than one cannot have determinant one. The neighbors add to a positive integral multiple of the chosen ray by unimodularity. The sums force the multiple to be one. Delete this ray and iterate. In the full list the opposite ray is deleted simultaneously.

## 3. Counting points by support numbers

For a smooth list define $a_i$ by $u_{i-1}+u_{i+1}=a_i u_i$. For a real vector $h$ indexed by the list put

$$
 (Mh)_i=h_{i-1}+h_{i+1}-a_i h_i,\qquad
 Q(h)=\tfrac12 h^T M h.
$$

Here $a_i\ge0$, as also follows from the insertion description. Write $\mathbf1$ for the all-ones vector.

For $h_i=\max_{x\in X}u_i\cdot x$, consider $P(h)=\{x:u_i\cdot x\le h_i\ \forall i\}$. This bounded polygon contains $X$, all supports are attained, and a support may touch at a single vertex. Consecutive supporting lines intersect at its successive vertices, allowing repetitions. Each vertex is integral by unimodularity. With $J(x,y)=(-y,x)$, the edge on support $i$ has vector $(Mh)_i J u_i$. Indeed, taking the scalar product with $u_{i+1}$ gives the stated length factor by the relation defining $a_i$ and $u_{i+1}\cdot Ju_i=1$.

Conversely, for any real $h$ with $Mh>0$ coordinatewise, consecutive intersections trace the polygon with those supports. The edges close, point along $Ju_i$ in cyclic order and have positive lengths. More explicitly, on traversing from edge $i$, the scalar product with $u_i$ first decreases and then increases back to its starting value, by the signs of $u_i\cdot J u_j$. Hence every edge supports the convex hull.

The signed area formula gives area $Q(h)$, and for integer $h$ the number of boundary lattice points is $\mathbf1^T Mh$. We record two identities. Inserting a ray $u+v$ between consecutive $u,v$ changes $Q$ by

$$
 -\tfrac12(h_{u+v}-h_u-h_v)^2,
$$

since the new diagonal coefficient $a$ is one and both neighboring coefficients increase by one. Initially, on the four signed coordinate rays, $Q=(h_0+h_2)(h_1+h_3)$. Therefore

* $Q(\mathbf1)=6-k$, from $2(k-2)$ insertions, and $\sum_i a_i=6k-12$.
* $Q$ has one positive, $2k-3$ negative and two zero directions. Its kernel is precisely the translations $h_i=u_i\cdot t$ for $t\in\mathbb R^2$, which visibly lie in the kernel of $M$.

With $b=h+\mathbf1/2$, Pick's theorem now gives

$$
 |P(h)\cap\mathbb Z^2|=Q(h)+\tfrac12\mathbf1^TMh+1
 =Q(b)+\frac{k-2}{4}.
 \tag{4}
$$

Let $z$ be the support vector of the polygon $Z=\sum_{j<k}[0,Ju_j]$, the Minkowski sum of the indicated segments. Its face in direction $u_i$ is a translate of one generating segment, since every other summand contributes an endpoint. Thus $z$ is integral and $Mz=\mathbf1$. Opposite supports add to $\sum_{j<k}|\det(u_i,u_j)|$, so $\sum_i z_i=2A(U)$ and $Q(z)=A(U)$.

Write $N=\sum_i b_i$, equal in the tight-support construction to $k+\sum_{i<k}w_X(u_i)\le n$. For $B=A(U)$,

$$
 Q(b)=\frac{N^2}{4B}+Q\left(b-\frac{N}{2B}z\right).
 \tag{5}
$$

The last term is nonpositive. Its argument has coordinate sum zero, hence is $M$-orthogonal to $z$, which has positive square. The signature just proved gives negative definiteness on this hyperplane modulo translations. In particular every noncollinear parameter set satisfies

$$
 |S|\le \frac{n^2}{4A_k}+\frac{k-2}{4}.
 \tag{6}
$$

## 4. The correction and exact attainment

For every smooth list with $A(U)=A_k=A$ minimize

$$
 -Q\left(b-\frac{n}{2A}z\right)
 \quad\text{over}\quad
 b\in(\mathbb Z+\tfrac12)^{2k},\qquad \sum_i b_i=n.
 \tag{7}
$$

Take the least value over these lists as $\delta_k(n)$. We can translate by an integral vector to put the first two consecutive coordinates of $b$ at $1/2$, since the corresponding normals form a unimodular basis. The objective is then a positive definite quadratic in the remaining free variables after using the sum constraint, up to a shift of the center. Any trial value bounds a finite search. The list enumeration in §2 is finite. Replacing $n$ by $n+2A$ and $b$ by $b+z$ proves periodicity. To see minimality once (1) is established, any positive integer period $d$ makes $d(2n+d)/(4A)$ integral for all large $n$, by differencing (1) at $n+d$ and $n$. Consecutive values of this expression differ by $d/(2A)$, forcing $2A\mid d$.

We need a uniform estimate on (7). Round $nz/(2A)-\mathbf1/2$ to integers, preserving its integral sum, and add $\mathbf1/2$ back. This can be done randomly with mean-zero errors $e_i$, variances at most $1/4$ and $\mathbb E[e_i e_j]\le0$ for distinct indices. Indeed, take two nonintegral entries and vary them by opposite amounts until one hits a neighboring integer in either direction. Choose between the two stopping points with weights preserving the conditional mean. Each coordinate stays between its original floor and ceiling. The conditional mean of a pair product is unchanged unless both entries move, when it decreases by the variance of the increment. Iterate until all entries are integral. The sum constraint excludes a lone fractional entry.

As $\sum e_i=0$, the sum of all unordered off-diagonal covariances equals $-\tfrac12\sum_i\mathbb E[e_i^2]$. Thus

$$
 \mathbb E[-Q(e)]\le \frac18\sum_i a_i+\frac{2k}{8}=k-\frac32.
$$

This proves the asserted bound on $\delta_k(n)$.

Take a minimizing pair $U,b$, set $e=b-nz/(2A)$ and $h=b-\mathbf1/2$. Apply Cauchy–Schwarz for $-M$ on the sum-zero hyperplane to $e$ and the vector $E_i-z/(2A)$, where $E_i$ is a coordinate vector. It gives

$$
 |(Me)_i|\le\sqrt{2\delta_k(n)(a_i+1/(2A))}
 \le\delta_k(n)+a_i/2+1/(4A).
$$

Consequently $(Mh)_i\ge n/(2A)-1-\delta_k(n)-1/(4A)>0$ at the threshold in (1). The integer supports $h$ give genuine strips with a total of $n$ allowed integer levels. By §1 they give an arithmetic-column construction. Equations (4) and (5) give exactly the right side of (1). Call this count $L$.

To check optimality, first $L>2n$, since $n/(4A)\ge(k+1)/2$ and $A\ge\binom k2$. This excludes collinear parameter sets. In §§1–3, if $N<n$, the lost main term is at least $(2n-1)/(4A)> k-3/2$. If $B>A$, it is at least $n^2/(4A(A+1))\ge A(k+1)^2/(A+1)> k-3/2$. In either case (4)–(5) give fewer than $L$ transversals. Otherwise (7) gives at most $L$.

Finally if some column has size $m\le k$, pairing it with a smallest other column gives at most $m(n-m)/(k-1)\le kn/(k-1)$ transversals. Even adding $k$ vertical lines gives less than $2n$ at the threshold. In every extremizer all columns therefore have size greater than $k$. This proves (1).

## 5. Four columns explicitly

The fixed coordinate and diagonal directions have an earlier isoperimetric interpretation. Barber and Erde [5, p. 4] credit Brass [6, Theorem 3] with the optimal nested grid construction. Their Theorem 1 treats the leading edge isoperimetric asymptotic for general fixed generating sets, using zonotopes. For related eventual formulas in a fixed toric setting see also Wormleighton [7, §§4.4–4.5]. In (1) the directions themselves vary, and we give an explicit threshold, correction and least period. Vince [4, Theorem 18], proving a conjecture of Taliceo and Fleron, found that $m$ lattice points induce at most $4m-\lceil\sqrt{28m-12}\rceil$ edges joining horizontal, vertical or diagonal grid neighbors. In a convex intersection of four strips for $x,y,x+y,y-x$, each occupied grid line in these directions contains a consecutive run. If there are $m>0$ lattice points and $n$ allowed levels in total, the induced graph has at least $4m-n$ edges. Hence $m\le\lfloor(n^2+12)/28\rfloor=\lfloor(n^2+14)/28\rfloor$, since no square is $14$ or $15$ modulo $28$. Vince's proof also uses octagons with balanced corner cuts. We claim no novelty for this fixed-direction bound or shape. Here the upper bound must cover arbitrary abscissae and steps, and the construction must realize exactly $n$ column points.

$A_4=7$. Four distinct primitive directions have all six absolute determinants at least one. Two coincide modulo two since only three nonzero residues are available, so some determinant is at least two. The coordinate and diagonal directions attain seven. Thus (6) gives the upper bound in (2), and $(n-1)/3$ is smaller for $n\ge42$.

Choose $t$ nearest to $3n/7$ and split $t=p+q$ as evenly as possible. On the rectangle of integer coordinates $0\le x<p,\ 0\le y<q$, cut off the four corners to depths $c_i$ obtained by splitting $s=3t-n-2$ as evenly as possible into four nonnegative integers. A cut at the lower left keeps $x+y\ge c_i$ and the other cuts are its reflections. The four forms $x,y,x+y,y-x$ now use intervals of total length in integer levels $t+2(t-1)-s=n$.

These cuts are disjoint. Indeed, $s\ge0$ and

$$
 2\lceil s/4\rceil \le n/7+5/4\le 3n/14-7/4\le \min(p,q)-1
$$

for $n\ge42$. Each cut removes $c_i(c_i+1)/2$ lattice points. The resulting number of transversals is

$$
 pq-\sum_{i=1}^{4}\frac{c_i(c_i+1)}2
 = \frac{n^2}{28}+\frac12
 -\frac78(t-3n/7)^2-\frac{(p-q)^2}4
 -\frac12\sum_{i=1}^4(c_i-s/4)^2.
$$

The three subtractions sum to at most $7/32+1/4+1/2=31/32$, because the sum of the squared deviations of four balanced integers is at most one. Integrality proves the floor formula. If a column has at most four points, even adding four vertical lines gives at most $4n/3+4<n^2/28-1/2$ for $n\ge42$. This proves (2).

## 6. The unrestricted bounds

The column constructions work for every sufficiently large $n$. The directions from [1, Remark 2], namely $(1,0)$ and $(j,1)$ for $0\le j\le k-2$ have determinant sum

$$
 (k-1)+\sum_{0\le i<j\le k-2}(j-i)
 =\frac{(k-1)(k^2-2k+6)}6.
$$

This gives the first two inequalities in (3). For $k=5,6$ the displayed directions give $A(U)=14,25$ respectively. Replacing the list for $k=6$ by $(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2)$ gives $24$. These witnesses suffice for the lower endpoints quoted above. Further, [1, Theorem 1 and Remark 2] gives $\lim_{k\to\infty}A_k/(2k)^3\le1/54$, so

$$
 \liminf_{k\to\infty} k^3\liminf_{n\to\infty}f_k(n)/n^2\ge27/16.
$$

For the upper bounds use the standard crossing-graph proof of the incidence theorem, keeping track of pairs already spent at selected vertices. Rotate the original points to have distinct first coordinates. Dualizing $(a,b)$ to $y=ax-b$ gives $n$ lines. The $m=F_k(n)$ rich lines of an extremizer become $m$ distinct points on at least $k$ dual lines each. Join successive selected points along each dual line. The graph $G$ is simple, with $e\ge km-n$ edges. Each pair of dual lines through a selected point is unavailable for any interior crossing. Distinct selected points spend disjoint pairs, hence

$$
 \operatorname{cr}(G)\le\binom n2-\binom k2 m .
 \tag{8}
$$

If several edges cross at a nonvertex, replace their pieces in a small disk by chords with slightly perturbed endpoints in the same cyclic order and connect to the unchanged pieces in an annulus without extra crossings. Generic choices separate the crossings and each pair still crosses once.

For fixed $k$ the lower construction gives $m=\Omega_k(n^2)$, so $e/m\ge k-o(1)$. Planarity after deleting an edge per crossing gives $\operatorname{cr}(G)\ge e-3m$ for $k=4$. For $k=5,6$ use respectively the two bounds of Büngener and Kaufmann [2, Theorem 4, arXiv Theorem 6],

$$
 \operatorname{cr}(G)\ge\frac{37e-155(m-2)}9,\qquad
 \operatorname{cr}(G)\ge5e-\frac{203}9(m-2).
$$

For $k=7$ we eventually have $e\ge6.77m$, so [2, Theorem 1, arXiv Theorem 7] gives $\operatorname{cr}(G)\ge1500e^3/(41209m^2)$. For $k\ge8$ we eventually have $e\ge7.39m$, so [8, Theorem 17 and its proof] gives $\operatorname{cr}(G)\ge648e^3/(17689m^2)$. In each case this gives $\operatorname{cr}(G)\ge(g_k-o(1))m$ and (8) proves (3).

Separately, [3, Theorem 1] asserts for each integer $1\le r<m$ that

$$
 \operatorname{cr}(G)\ge\binom r2\left(e-(r+1)m+\binom{r+2}2\right).
$$

Taking $r=\lfloor 2k/3\rfloor$ gives the stated additional bound. This choice maximizes $\binom r2(k-r-1)$ by consecutive differences. At $k=8$ its value is $20$, greater than $648\cdot8^3/17689$. For $k\ge9$, writing $r=2k/3-\theta$ with $0\le\theta\le2/3$, one may also use the bound $\binom r2(k-r-1)\ge k(k-3)(2k-3)/27$ by direct substitution of the three possible residues. Dividing this last expression by $k^3$ gives an increasing function for $k\ge9$ whose value at nine exceeds $648/17689$.

## 7. A finite construction and growing $k$

Take the polygon $Z$ from §3 for a minimizing list and put $\lambda=(n-k)/(2A_k)$. For $n>k$, a uniformly random translate of $\lambda Z$ modulo $\mathbb Z^2$ contains on average $\lambda^2 A_k$ lattice points, by integrating the sum of their indicators over a fundamental square. Choose a translate with at least the ceiling of this number. For each of the $k$ unsigned directions take all integer levels between its minimum and maximum on that translate. Each resulting interval is nonempty and contains at most one plus the corresponding width in integer levels. Thus the sum of the cardinalities is at most $k+2\lambda A_k=n$. Extend one interval if needed to spend the remaining levels. The conversion in §1 realizes at least the stated number of transversals, each containing exactly $k$ points. At $n=k$ the claimed lower bound is zero.

By [1], $A_k=\Theta(k^3)$. For $k=o(\sqrt n)$ the collinear bound $(n-1)/(k-1)$ and the $O(k)$ error in (6), including the possible vertical lines, are both $o(n^2/k^3)$. This proves the claimed common asymptotic in the column class. The unrestricted lower bound follows from the estimate on $A_k$ in §6.

For the unrestricted upper bound, the preceding finite construction gives $m=\Omega(n^2/k^3)$, so $n/(km)=O(k^2/n)=o(1)$ and $m/k\to\infty$. Thus $e\ge (1-o(1))km$ and the cubic crossing bound [8] in (8) gives the coefficient $17689/1296$. With [3], $r=\lfloor2k/3\rfloor<m$ eventually, and the crossing lower bound is at least $(2/27-o(1))k^3m$. This yields the other coefficient.

The reduction to lattice widths in §1 uses **consecutive arithmetic levels on every column**. It supplies no upper bound for arbitrary point sets, even if they lie on $k$ parallel lines with arbitrary gaps. In particular, these results leave both unrestricted limit questions open.

## References

1. I. Bárány and N. Tokushige, [The minimum area of convex lattice $n$-gons](https://doi.org/10.1007/s00493-004-0012-0), *Combinatorica* 24 (2004), 171–185.
2. A. Büngener and M. Kaufmann, [Improving the Crossing Lemma by Characterizing Dense 2-Planar and 3-Planar Graphs](https://doi.org/10.7155/jgaa.v29i3.3000), *JGAA* 29(3), 143–174. [Full text, Theorems 6–7](https://arxiv.org/pdf/2409.01733v2). The short GD 2024 version has different coefficients.
3. P. Hungerländer, [A crossing lemma with constant 2/27](https://arxiv.org/abs/2612.44886v1), preprint, 28 December 2026. Its application to point-line incidences uses the consecutive-edge construction of Székely. We additionally subtract the pairs at the selected vertices in (8).
4. A. Vince, [An Extremal Graph Problem on a Grid and an Isoperimetric Problem for Polyominoes](https://doi.org/10.37236/12133), *Electronic Journal of Combinatorics* 31(2) (2024), P2.5. [Author's PDF, Theorem 18](https://people.clas.ufl.edu/avince/files/GridEJC.pdf).
5. B. Barber and J. Erde, [Isoperimetry in integer lattices](https://arxiv.org/pdf/1707.04411), *Discrete Analysis* 2018:7, Theorem 1 and p. 4.
6. P. Brass, [Erdős distance problems in normed spaces](https://doi.org/10.1016/0925-7721(95)00019-4), *Computational Geometry* 6 (1996), 195–214, as cited in [5].
7. B. Wormleighton, [Algebraic capacities](https://arxiv.org/pdf/2006.13296), Propositions 4.21–4.22.
8. A. Büngener, J. Franz, M. Kaufmann and M. Pfister, [A First View on the Density of 5-Planar Graphs](https://doi.org/10.4230/LIPIcs.GD.2026.33), GD 2026, Theorem 17, pp. 33:13–14.
