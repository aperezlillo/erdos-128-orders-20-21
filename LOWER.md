# Two embeddings force a Hilbert–Schmidt lower bound

**aperezlillo · 31 December 2026 · Supplement to Erdős #669**

Consider solutions
$$
 z=x+y,\qquad w=x-\lambda y
$$
in four sets $X,Y,Z,W$ of distinct real levels, with $\lambda>0$ irrational. Write $E$ for the set of solutions, $T=|E|$ and $n$ for the sum of the four set sizes. Regard levels of different sets as distinct vertices even if their numerical values agree. For a vertex $v$ let $d_v$ be its number of incident solutions. Define
$$
 h=\sum_{e\in E}\sum_{\{u,v\}\subset e}\frac{1}{d_u d_v}-6.
$$

**Lemma.** Put $b=499/500$ and $c=163/200$. If $n\ge64$, $T\ge b n^2/28$ and each class has size greater than $(1-c)n$, then $h\ge16/3$.

We use total class sizes before dropping any isolated levels.

## 1. Two simultaneous embeddings

Discard isolated levels, keeping the original $n$ in the estimates below. Write $K=\mathbb Q(\lambda)$. Choose an embedding $\sigma:K\to\mathbb C$ with $\sigma(\lambda)\ne\lambda$, possible in the algebraic case since the minimal polynomial has degree at least two and is separable. In the transcendental case substitute $\lambda+1$ for $\lambda$ in rational functions. On the finite-dimensional $K$-vector space spanned by all levels, choose a $\sigma$-semilinear map $\phi$ to $\mathbb C$ injective on each of the four level sets. In a $K$-basis, map a vector of coordinates $(a_j)$ to $\sum_j c_j \sigma(a_j)$. The forbidden choices of $c$ lie on a finite union of proper complex hyperplanes, one per nonzero within-class difference.

Lift a level $v$ to the point $\widehat v=(v,\phi(v))\in\mathbb C^2$. Both coordinates separately distinguish the elements of each set. The lifted equations are
$$
 \widehat z=\widehat x+\widehat y,\qquad
 \widehat w=\widehat x-D\widehat y,\qquad
 D=\operatorname{diag}(\lambda,\sigma(\lambda)).
$$

In the next step we may take the four classes in any order, with invertible diagonal rescalings within the classes. To verify this in either coordinate, the adjacent swaps of the ordered list $(x,y,z,w)$ send a parameter $r$ in the two displayed scalar equations respectively to
$$
 1/r,\qquad -r/(1+r),\qquad 1/r .
$$
For the first swap divide $w$ by $-r$. For the middle swap use $(x,-z,-y,w/(1+r))$. For the last swap use $(x,-r y,w,z)$. These transformations are invertible on the set of parameters outside $\{0,-1\}$, so the two parameters remain distinct in any order. Diagonal rescalings preserve separate injectivity and carry lines and conics to lines and conics.

## 2. No level set lies on a conic

Take any chosen class first, then the remaining three in order of increasing cardinality. Use the lifted notation $X,Y,Z,W$ for the rescaled point sets in this step. The original cardinality of the first class exceeds $(1-c)n$. Hence $|Y|+|Z|+|W|\le cn$ and in particular $|Y|\le cn/3$ and $|Z|\le cn/2$. We show $X$ is contained in the zero set of no nonzero polynomial of total degree at most two.

First let $L$ be an affine line in $\mathbb C^2$ of direction $U$. If $L$ has coordinate direction it contains at most one element of $X$, contributing at most $|Y|\le (cn/3)^{3/2}$ solutions. Otherwise, for each $y\in Y$ set
$$
 a_y=|Z\cap(L+y)|,\qquad b_y=|W\cap(L-Dy)|.
$$
The ordered pair of parallel lines $(L+y,L-Dy)$ determines $y$. Indeed equal pairs would give a difference in $U\cap D^{-1}U$, which is zero because $D$ has distinct diagonal entries and $U$ is not a coordinate direction. Consequently $\sum_y a_y b_y\le |Z||W|$, since every ordered pair of a $Z$ and a $W$ point fixes both of its lines parallel to $U$. For fixed $y$ the solutions with $x\in L$ require distinct $z$ and distinct $w$. Their total number is at most
$$
 \sum_y\min(a_y,b_y)\le \sqrt{|Y|\sum_y a_yb_y}
 \le \sqrt{|Y||Z||W|}\le (cn/3)^{3/2}.
$$
If $X$ were covered by two lines then $T\le2(cn/3)^{3/2}< b n^2/28$ since $n\ge64>(3136/27)c^3/b^2$. This rules out the linear and reducible cases.

Suppose now that $X$ lies on an irreducible complex affine conic with equation $P=0$. Its translates by distinct $y,y'$ have at most two points in common. Subtracting $P(v-y)$ and $P(v-y')$ gives a polynomial of degree at most one. This polynomial cannot vanish identically, since translation invariance by a nonzero vector would make $P$ constant along every line in that direction, by the univariate polynomial identity on all integer translates. Then $P$ would depend on just one linear coordinate and factor over $\mathbb C$. If the difference is a nonzero constant there is no intersection, and otherwise restricting either conic to the resulting line gives at most two roots by irreducibility.

Each $z$ in a solution with second coordinate $y$ belongs to the translate by $y$. Its distinct solutions have distinct $y$ values. Thus
$$
 \sum_{z\in Z}\binom{d_z}{2}\le 2\binom{|Y|}{2},
 \qquad
 T^2\le |Z|\sum_z d_z^2\le (cn/2)(T+2c^2n^2/9).
$$
Dividing by $T\ge b n^2/28$ gives $n\le14c/b+784c^3/(9b^2)<64$, a contradiction. This proves the assertion for every class.

## 3. The trace bound

In the complex Hilbert space of functions on $E$ with counting measure, let $H_i$ be the space of mean-zero functions of the level in class $i$. For a fixed class, the vectors $\mathbf1_{\{v\in e\}}/\sqrt{d_v}$ over its active vertices form an orthonormal basis of $H_i$ together with the constant direction, in the sense that their span is $H_i\oplus\mathbb C\mathbf1$. Any two levels from different classes determine at most one solution. Therefore the sum of squared absolute inner products between these bases, summed over all six pairs of classes, equals $h+6$. Choosing bases with a unit constant first instead, by unitary invariance, shows that $h$ is the corresponding sum over orthonormal bases of the four $H_i$.

In each class take the functions
$$
 v,\quad \phi(v),\quad v^2,\quad \phi(v)^2 .
$$
Center them and orthonormalize in that order. Section 2 gives linear independence after centering, since a dependence would put that lifted set on a polynomial of degree at most two. Let $G$ be the $16$-by-$16$ Gram matrix of the resulting unit vectors. Completing to orthonormal bases of the $H_i$ gives
$$
 \operatorname{tr}G=16,\qquad
 \operatorname{tr}(G^2)\le16+2h .
$$

The eight linear vectors span at most four dimensions, by the two equations in each embedding. For each of the two parameters $r$, the uncentered squares satisfy
$$
 w^2+r z^2=(1+r)x^2+r(1+r)y^2.
$$
This identity persists under centering. Hence all sixteen vectors span at most $4+3+3=10$ dimensions, as orthonormalization preserves the span and the initial linear spans in each class.

Let $\mu_1\ge\cdots\ge\mu_{16}\ge0$ be the eigenvalues of $G$. Then $\mu_{11}=\cdots=\mu_{16}=0$, and $s=\mu_1+\cdots+\mu_4\ge8$. Indeed the principal submatrix of the eight linear vectors has rank at most four and trace eight. Projecting onto its range in those eight coordinates and zero elsewhere gives a projection of rank at most four pairing with $G$ to trace eight, at most the sum of its four largest eigenvalues by diagonalization. Finally
$$
 16+2h\ \ge\ \sum_i\mu_i^2
 \ \ge\ \frac{s^2}{4}+\frac{(16-s)^2}{6}
 \ \ge\ \frac{80}{3},
$$
where the last expression before the lower bound is increasing on $8\le s\le16$. Thus $h\ge16/3$ as claimed.
