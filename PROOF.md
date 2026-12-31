# Contact numbers with a growing excess over twice the dimension

**aperezlillo · 31 December 2026**

For $n$ points in $\mathbb R^d$ at pairwise distances at least one, write $f_d(n)$ for the maximum possible number of pairs at distance one. Call these pairs contacts. The remaining pairs are noncontacts.

## Result

Let $j\ge4$ and $d$ be integers. Put $T=200(j+2)$ and assume

$$d\ge100 T^{5/2}.$$

Then

$$
f_d(2d+j)=2d^2+(j-2)d+\binom j2-\begin{cases}
0 & d=4m(m+1)\text{ for some integer }m,\\
j & \text{otherwise.}
\end{cases}
$$

Every maximizer contains a regular cross-polytope of edge one. More generally, the same structural conclusion holds whenever there are fewer than $(j+2)(d-1)$ noncontacts.

This is a partial result on [Erdős #1084](https://erdosproblemaday.com/problem/1084). [Bitmatico](https://erdosproblemaday.com/submission/ph3hus) proposed the same formula and structural conclusion for each fixed $j$ in sufficiently large dimension. The point here is an explicit uniform range allowing $j$ of order $d^{2/5}$. The proof uses the earlier noncontact matrix, the change to sums and differences of paired coordinates, the sphere argument, the loss calculation and the equidistant-word construction. The new steps are a local spectral dichotomy, a fifth-moment estimate exploiting the local row bounds, and a normalized rank estimate that forces a pair at squared distance two in the trimmed set. These replace the large-dimension stability argument. Sections 1–4 give the structural proof. Sections 5–6 include the remaining details for completeness, with a shorter arithmetic check and explicit room for the construction.

## 1. Trimming and a local dichotomy

Let $P$ have $2d+j$ points and fewer than $(j+2)(d-1)$ noncontacts. For a subset of $P$ let $N$ have diagonal zero and entries $N_{xy}=|x-y|^2-1$ off the diagonal. Its support is the graph of noncontacts. With $X$ the matrix of point coordinates in rows, $a_x=|x|^2$ and $\mathbf1$ the all-ones vector,

$$I-N=\mathbf1\mathbf1^t-a\mathbf1^t-\mathbf1a^t+2XX^t.$$

Consequently $\operatorname{rank}(I-N)\le d+2$, and $N$ has at most one eigenvalue greater than one since $I-N$ is positive semidefinite on $\mathbf1^\perp$.

Remove from $P$ all vertices of noncontact degree greater than $T$. Fewer than $2(j+2)d/T=d/100$ are removed. Write $V$ for the remaining set, $b=|V|\ge1.99d$, and use $N$ for its matrix. We will find $x,y\in V$ with $N_{xy}=1$.

First suppose some $S\subseteq V$ of size at most $4T+2$ satisfies $\lambda_{\max}(N[S])>1$. Remove $S$ and its neighbors from $V$, keeping $U$ with

$$u=|U|\ge b-(4T+2)(T+1)>1.9d.$$

Here $(4T+2)(T+1)\le6T^2\le0.06d$. There are no nonzero entries between $S$ and $U$, so $\lambda_{\max}(N[U])\le1$ by the one-eigenvalue bound applied to their union. The nullity of $I-N[U]$ is at least $u-d-2$. Each connected component contributes at most one to this nullity, by simplicity of the Perron eigenvalue of a connected nonnegative symmetric matrix. Singletons contribute zero. If all contributing components had at least three vertices, we would have $u\ge3(u-d-2)$, impossible. A contributing pair gives $N_{xy}=1$ as required.

Thus we can assume throughout Sections 2–3 that

$$I-N[S]\succeq 0\quad\text{for all } |S|\le 4T+2. \tag{1}$$

For any vertex $x$, take its star consisting of $x$ and its neighbors. The nonnegative matrix with only the star edges retained has largest eigenvalue $\sqrt{r_x}$, where $r_x=\sum_y N_{xy}^2$. Adding back nonnegative entries cannot decrease that eigenvalue. Hence (1) gives $r_x\le1$. By Cauchy–Schwarz each row sum is at most $\sqrt T$, so every eigenvalue has absolute value at most $\sqrt T$.

## 2. Finding many disjoint pairs

We use a moment estimate in the spirit of Bitmatico's first step. If $\mu$ is the multiplicity of the eigenvalue $1$, then $\mu\ge b-d-2$. Summing over the eigenvalues with multiplicity gives

$$0\le \sum_{\lambda\ne1}(1+\lambda)^2=b+\operatorname{tr}N^2-4\mu,$$

since $\operatorname{tr}N=0$. In particular

$$b-\operatorname{tr}N^2\le 2(2d+4-b)\le 2d/90.$$

Also $\operatorname{tr}N^2=\sum_x r_x\le b$. Thus $2\sum_{\lambda>0}\lambda=\sum|\lambda|\le b$. Since at most one eigenvalue exceeds one and $\operatorname{tr}N^5\ge0$ by nonnegativity of the entries,

$$\sum |\lambda|^5\le 2\sum_{\lambda>0}\lambda^5\le b+2T^{5/2}.$$

Hölder's inequality implies $\operatorname{tr}N^4\le b^{1/5}(b+2T^{5/2})^{4/5}\le b+2T^{5/2}$. Expanding the off-diagonal entries of $N^2$ and dropping nonnegative cross terms gives

$$\operatorname{tr}N^4=\sum_x r_x^2+\sum_{x\ne y}(N^2)_{xy}^2\ge 2\sum_x r_x^2-\sum_{x,y}N_{xy}^4.$$

As $r_x^2\ge 2r_x-1$, we obtain

$$\sum_x\left(1-\sum_y N_{xy}^4\right)\le 4(b-\operatorname{tr}N^2)+2T^{5/2}\le (8/90+2/100)d<7d/64.$$

Each summand is nonnegative. It is at least $7/16$ when every entry of the row is at most $3/4$, since $r_x\le1$. Thus fewer than $d/4$ vertices lack an incident entry greater than $3/4$. Such entries form disjoint pairs because $2(3/4)^2>1$. The number $Q$ of these pairs satisfies

$$Q\ge (1.99d-d/4)/2=0.87d. \tag{2}$$

## 3. A normalized rank estimate

Write the pairs as $(x_i,y_i)$, and $w_i=N_{x_i y_i}$. Suppose none is equal to one. Then $3/4<w_i<1$ by the row bound. Restrict $I-N$ to these $2Q$ vertices and use the orthonormal basis of differences $(e_{x_i}-e_{y_i})/\sqrt2$ followed by sums $(e_{x_i}+e_{y_i})/\sqrt2$. Write its matrix as

$$\begin{pmatrix}A&B\\B^t&C\end{pmatrix}.$$

The diagonals are $a_i=1+w_i$ in $A$, $c_i=1-w_i$ in $C$, and zero in $B$. For $i\ne k$ let $F_{ik}$ be half the sum of the four entries of $N$ between the pairs. The sum vectors give $C_{ik}=-F_{ik}$, and $|A_{ik}|,|B_{ik}|\le F_{ik}$ by nonnegativity.

Set $L_{ik}=F_{ik}/\sqrt{c_i c_k}$ off the diagonal and $L_{ii}=0$. Each row has at most $2T$ nonzero entries. We claim

$$\sum_k L_{ik}^2\le1\quad\text{for every }i. \tag{3}$$

Indeed, the pair $i$ and all its neighboring pairs use at most $2(1+2T)$ original vertices. By (1), restricting to their sum vectors and rescaling each by $1/\sqrt{c_k}$ gives a positive semidefinite principal block of $I-L$. In this block the nonnegative matrix $L$ dominates its star at $i$, proving (3) by the same star calculation as before.

Now rescale every difference vector by $1/\sqrt{a_i}$ and sum vector by $1/\sqrt{c_i}$. The resulting matrix $M$ has all diagonal entries one. Since $c_i/a_i<1/7$, the off-diagonal entries of its difference block have absolute value at most $L_{ik}/7$, those in the mixed block at most $L_{ik}/\sqrt7$, and those of the sum block equal $-L_{ik}$. In particular,

$$\operatorname{tr}M^2\le 2Q+(1+2/7+1/49)\sum_{i,k}L_{ik}^2\le(162/49)Q.$$

Cauchy–Schwarz on the nonzero eigenvalues now yields

$$d+2\ge \operatorname{rank}M\ge\frac{(2Q)^2}{(162/49)Q}=\frac{98}{81}Q>d+2$$

by (2), a contradiction. This proves that $N_{xy}=1$ for some pair in $V$ in both branches of the dichotomy.

## 4. From one pair to the cross-polytope

We apply the sphere argument of [backlands420](https://erdosproblemaday.com/submission/vxu4nb) as used by Bitmatico. Let $c=(x+y)/2$. Since $|x-y|^2=2$, the sphere $Z$ of squared radius $1/2$ about $c$, intersected with $P$, contains both points and every common contact. Write $i=|P\setminus Z|$. The trimming and the two degree bounds give $i\le d/100+2T<d/2$.

The matrix $I-N[Z]$ is the Gram matrix of $\sqrt2(p-c)$ for $p\in Z$, where we use the original noncontact matrix on $P$. It is positive semidefinite of rank at most $d$. As in Section 1, each component contributing to its nullity contributes one, and has at least two vertices. If $a$ counts these components, then

$$d+j-i\le a\le (2d+j-i)/2,$$

so $i\ge j$. Each contributing component has a positive vector in the kernel of its block, normalized to have sum one. The Gram identity makes these coefficients express $c$ as a weighted average of that component's points. If an outside point $z$ touched the entire component, the corresponding weighted average of $|z-p|^2$ would give $1=|z-c|^2+1/2$, a contradiction. Each contributing component thus has at least one internal noncontact and a noncontact to each outside point. Their count gives at least

$$(i+1)a\ge(i+1)(d+j-i)$$

noncontacts. The expression on the right is increasing up to $d/2$ for $j\ge4$. For $i\ge j+1$ it is at least $(j+2)(d-1)$, contrary to hypothesis. Therefore $i=j$, $|Z|=2d$ and $a=d$. The contributing components are pairs, each with $N_{xy}=1$. The Gram matrix describes precisely $d$ mutually orthogonal antipodal pairs. This proves the structural assertion.

## 5. Counting the contacts

Write $H=2d^2+(j-2)d+\binom j2$. Any set reaching $H-j$ contacts has at most $(j+1)d+j<(j+2)(d-1)$ noncontacts and therefore contains the cross-polytope. Translate its center to zero and multiply coordinates by $\sqrt2$. The polytope now consists of the $\pm e_i$ and squared contact distance is two.

For an extra point $z$, let $g=\max_i |z_i|$. Separation gives $|z|^2\ge 1+2g$, and there is a contact with the polytope precisely when equality holds. In that case the contacts correspond to the coordinates of magnitude $g$, one contact per such coordinate. In particular there are at most $d$ contacts per extra point. The polytope contributes $2d(d-1)$ contacts internally, so $H$ is an upper bound.

Call an extra point with $d$ polytope contacts full and one with $d-1$ contacts of type one. We use two facts of Bitmatico's calculation, the first also appearing in backlands420. Put $r=\sqrt{d+1}$.

* A full point has coordinates $\pm1/(r-1)$ by solving $dg^2=1+2g$. Two full points whose signs differ in $h$ places touch only if $2h=(r-1)^2$. This forces $r$ to be an odd integer, equivalently $d=4m(m+1)$.
* Outside these exceptional dimensions, two points of type one touching the same full point cannot touch each other.

Here is a short check of the second fact. By coordinate reflections the full point can be taken positive. Each type-one point has coordinates $\pm g$ except for one coordinate $vg$ with $|v|<1$. Set $q=\sqrt{d+v^2}$. The norm condition gives $g=1/(q-1)$. If $t$ of the ordinary signs are negative, contact with the full point gives

$$q-v+r=d+1-2t=:A.$$

Indeed their inner product must equal $1/(q-1)+1/(r-1)$. As $\sqrt{d+v^2}-v$ decreases strictly from $r+1$ to $r-1$ on $[-1,1]$, the integer $A$ lies strictly between $2r-1$ and $2r+1$ and has fixed parity. Hence all these points have the same $A,v,q$. Put $\alpha=A-r=q-v$, so $q+v=d/\alpha$.

If the exceptional coordinates of the two type-one points coincide, comparing the other signs gives $2h=(q-1)^2$ for an integer $h$. If those coordinates differ, let $\sigma\in\{-2,0,2\}$ be the sum of the two ordinary signs in those positions. Their inner product must be $2g$. Counting $h$ sign disagreements in the $d-2$ common ordinary positions gives

$$2q-\sigma v=d-2h.$$

For irrational $r$, both $\alpha$ and $d/\alpha$ are irrational. Also

$$q=\frac12\left(A+\frac{dA}{A^2-d-1}\right)+\frac12\left(\frac{d}{A^2-d-1}-1\right)r.$$

The rational part is greater than one, and the coefficient of $r$ is nonzero since $A>2r-1>\sqrt2 r$. Thus $2q$ and $(q-1)^2$ are irrational, excluding all cases. For integral $r$ outside the exceptional dimensions, $r$ is even and $d$ is odd. Then $A=2r$, $\alpha=r$ and $q=r-1/(2r)$. The rational noninteger $q-1$ cannot have integral square. Of $2q,2\alpha,2d/\alpha$ the only integer is $2\alpha$, which is even, whereas $d-2h$ is odd. This proves the second fact.

In nonexceptional dimension, if $s$ extra points are full, at least $j-s+\binom s2\ge j-1$ contacts are lost from $H$. Equality at $j-1$ requires $s=1$ or $2$, every other point of type one, and all extra pairs meeting except full-full pairs. Since $j\ge4$ there would be two type-one points touching each other and the same full point, which was just excluded. Thus at least $j$ contacts are lost.

## 6. Attainment throughout the stated range

The residual block of the earlier word construction can cost order $j^2$ coordinates, while only order $\sqrt d$ are readily available. We remove that cost by using two Hadamard orders.

**Word lemma.** For even $h\ge3j^2$ there are $j$ sign words of length $2h$ at pairwise Hamming distance $h$.

Let $t$ be the least power of two at least $j$, and $p$ the least odd power of three with $p+1\ge j$. Thus $t<2j$, $p+1<9j$, and $p\equiv3\pmod8$. We use Hadamard matrices of orders $t$ and $p+1$. The first is the Sylvester matrix $((-1)^{a\cdot b})$ on the vector space of size $t$ over the two-element field. The second is the classical [Paley construction](https://doi.org/10.1002/sapm1933121311). To recall the argument, let $\chi$ be the quadratic character of $\mathbb F_p$ with $\chi(0)=0$, for this prime power $p$. Set $K_{xy}=\chi(x-y)$. Then $K^t=-K$ since $-1$ is a nonsquare, and $KK^t=pI-J$ with $J$ the all-ones matrix. Indeed each diagonal entry is $p-1$ and the off-diagonal row product for distinct $x,y$ is $-1$ because $(x-z)/(y-z)$ runs through all field elements except one as $z$ runs through the field excluding $y$. Each row sum of $K$ vanishes. Border $K-I$ with a first row and column of ones to get the required orthogonal sign rows.

Now $t/4$ is a power of two and $(p+1)/4$ is odd. Choose $0\le b<t/4$ such that $b(p+1)/4\equiv h/2\pmod{t/4}$. Since

$$b(p+1)/4<t(p+1)/16<18j^2/16\le h/2,$$

there is a nonnegative integer $a$ with $at+b(p+1)=2h$. Concatenate $a$ copies of the first matrix and $b$ copies of the second, retaining their first $j$ rows. Distinct rows disagree in exactly half of each block. This proves the lemma.

For both applications below, $h>d/2-r-1\ge d/4\ge 3j^2$ by the dimension hypothesis. We pad the words with constant columns when necessary.

* If $d=4m(m+1)$ with $m>0$, set $h=2m^2$. Then $2h=d-2(r-1)<d$. Take full points with the padded words as their sign vectors. The distance calculation in Section 5 gives all $\binom j2$ contacts among these points, attaining $H$.
* Otherwise choose $\alpha\in(r-1,r+1)$ with $h=d/2-\alpha\in 2\mathbb Z$. The open interval of length two contains a representative of this residue class unless $r-1-d/2\in2\mathbb Z$, which would force $r$ integral, $d$ even and $r$ odd. This is the exceptional case. We have $2h=d-2\alpha<d-j$ since $2(r-1)>j$. Put $q=(d/\alpha+\alpha)/2$, $v=(d/\alpha-\alpha)/2$ and $g=1/(q-1)$. Then $q^2=d+v^2$ and $|v|<1$ by $(\alpha-1)^2<d+1<(\alpha+1)^2$. For the $k$th extra point use $vg$ in position $k$, $g$ in the other positions among the first $j$, and $g$ times the $k$th padded word in the remaining $d-j$ positions. These are type-one points. For each pair we have $\sigma=2$ and $2q-2v=2\alpha=d-2h$, so their squared distance is two. The construction attains $H-j$.

The polytope and extra points can now be scaled back to contact distance one. This completes the proof.

## References and scope

* [Erdős Problem a Day report](https://erdosproblemaday.com/report/1084) on $n\le2d$ and [backlands420](https://erdosproblemaday.com/submission/vxu4nb) on $2d+1,2d+2$.
* [Fernando Moreno Ruiz](https://erdosproblemaday.com/submission/y6g8x8) on $2d+3$ and [Bitmatico](https://erdosproblemaday.com/submission/ph3hus) on fixed $j$, including the formula, paired-coordinate decomposition, and contact calculations used above.
* R. E. A. C. Paley, *On orthogonal matrices*, Journal of Mathematics and Physics **12** (1933), 311–320.

The bound here concerns varying dimension. It leaves the general contact number problem open, including fixed dimension with $n\to\infty$. The proof is written mathematics. The accompanying code checks finite arithmetic and constructions. It does not certify the universal rank argument. Codex developed the argument and code using the sources above. No human mathematical review is asserted.
