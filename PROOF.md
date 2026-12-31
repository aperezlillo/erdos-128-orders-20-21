# A congruence obstruction for Euclidean two-distance sets and the isosceles maximum in dimension 35

**aperezlillo · 31 December 2026 · Partial result on Erdős #503**

Write $B_d=d(d+1)/2$. The following is the arithmetic statement we prove.

**Theorem.** Suppose $d=8s+3$, $s\ge1$, and $0<a<b$ are integers with $ab\equiv2\pmod4$. If $N=B_d+2$ points in $\mathbb R^d$ have all squared distances between distinct points in $\{2a,2b\}$, then $s$ is odd. In particular for $d\equiv3\pmod{16}$ and $d\ge19$ such sets have size at most $B_d+1$.

**Corollary.** In dimension 35 the maximum size of a set in which every three points have two equal distances is **631**.

The last section deduces this corollary from the theorem and prior results. The problem of determining the maximum in arbitrary dimension remains open in this work.

## 1. Binary moments at equality

We use the lattice and moments of [Lee and Yu, §2](https://arxiv.org/html/2612.35306v1), the half-weight refinement of [Javi Lopez, §2](https://github.com/Javilop/erdos-503-isosceles/blob/285cd1213bbd1e37275da950b72650414719cc3d/paper.tex), and a pointwise version of the distance identity as in [OpenAI Codex and Cinna Davis](https://itsdavis.com/solved-conjectures/results/erdos-503-isosceles/proof/). We give the computations needed here. In this residue class the binary Gram matrix has a one-dimensional radical. The key will be to compute the same bit from cubic moments and from a quadratic sum.

Put $m=4s+1$, $t=2m=d-1$, $p=\binom t2$, $\lambda=ab/2$ and $\sigma=a+b$. Both $\lambda$ and $\sigma$ are odd. Notice that
$$
N=2m^2+3m+3=32s^2+28s+8,\qquad N-2(d+1)=p-1.
$$
Translate one point to zero. The integral span is an even integral lattice by polarization, since all its inner products are integral and all squared norms even, so nonzero vectors have length at least $\sqrt2$. Let $r\le d$ be its rank, $G$ its Gram matrix, $t'$ its binary Gram rank, and $X_i$ the integral coordinate columns. The augmented columns $(1,X_i)$ generate $\mathbb Z^{r+1}$. A bar denotes reduction modulo two. In $\mathbb F_2^N$ let $U$ be the row span of the reduced augmented matrix and $W=U^\perp$ for the dot product. By Lee and Yu, Theorem 2.4, the rank $R$ of the restricted dot product on $W$ satisfies
$$
p-1\le N-2(r+1)\le R\le 2\left\lfloor\tfrac12\binom{t'}2\right\rfloor\le p-1.
$$
Indeed $t'$ is even and $p$ is odd. Equality forces $r=d$, $t'=t$ and $U\subseteq W$, since $\dim(W\cap U)=\dim W-R=d+1$.

Choose a lattice basis with
$$
G=\begin{pmatrix}H&2v\\2v^T&2\tau\end{pmatrix},\qquad
\bar H=J=\bigoplus_{j=1}^m\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Binary basis changes lift by elementary operations. We also arrange $v\equiv0\pmod2$ by adding to the last basis vector twice an integral combination of the first $t$ with coefficient vector $l$ satisfying $Hl\equiv v\pmod2$. This replaces $v$ by $v+Hl$ and leaves the binary Gram matrix unchanged. Write $X_i=(x_i,r_i)$, $y_i=\bar x_i$, $z_i=\bar r_i$, and denote the coordinate words of the $y_i$ by $Y_1,\ldots,Y_t$, the last word by $z$. Products of words are pointwise. For **any** word $w$ define $T(w)=\sum_i w_i y_i y_i^T$. On $W$ this takes values in $V$, the $p$-dimensional space of alternating matrices (symmetric with zero diagonal). Write
$$
\ell(A)=\sum_{j=1}^m A_{2j-1,2j},\quad
P_0(A,C)=\sum_{j<k}(JAJ)_{jk}C_{jk},\quad
P=P_0+\ell\otimes\ell.
$$
$P_0$ is nonsingular and $P_0(J,A)=\ell(A)$. As $\ell(J)=1$, the radical of $P$ is precisely $\langle J\rangle$.

For an even-weight word set $q_*(w)=\mathrm{wt}(w)/2\bmod2$. The refinement we need is
$$
q_*(w)=Q(T(w)),\qquad w\cdot w'=P(T(w),T(w'))\quad(w,w'\in W), \tag{1}
$$
where $Q$ has polar form $P$ and value $J_{jk}$ on $S_{jk}=e_je_k^T+e_ke_j^T$ for $j<k$.

For completeness lift $w$ to integral $c$ with $\sum c_i=0$ and $\sum c_iX_i=0$, possible by correcting the even errors using augmented generation. Put
$$
C=\sum c_i X_i X_i^T,\quad q_i=X_i^TGX_i/2,\quad h=\sum c_iq_i=\mathrm{tr}(CG)/2,\quad R_c=\sum c_iq_iX_i.
$$
The diagonal of $C$ is even by the first moment. With $u_{ij}=q_i+q_j-X_i^TG X_j$, the identity $(u_{ij}-a)(u_{ij}-b)=ab\delta_{ij}$ summed against $c_j$ gives
$$
\lambda c_i=j_c-X_i^TG R_c+\tfrac12 X_i^TGCG X_i+hq_i,\qquad
j_c=\tfrac12\sum c_j(q_j^2-\sigma q_j)\in\mathbb Z. \tag{2}
$$
Summing again against $c_i$ gives
$$
\lambda\sum c_i^2=\tfrac12\mathrm{tr}(CGCG)+h^2. \tag{3}
$$
Divide (3) by two. The right side as a quadratic polynomial on even-diagonal symmetric matrices is integral. On generators $2e_je_j^T$ and $S_{jk}$ its values are $3G_{jj}^2/2$ and $G_{jk}^2+G_{jj}G_{kk}/2$. Mixed coefficients involving a diagonal generator are even. Those for $S_{jk},S_{uv}$ are $G_{ju}G_{kv}+G_{jv}G_{ku}+G_{jk}G_{uv}$. Thus reduction depends only on the first $t$ coordinates and gives $Q(T(w))$. The left side reduces to $q_*(w)$ since $\lambda$ is odd. Polarization gives (1).

## 2. The radical coordinate and the fourth moments

The restriction of $P$ to $T(W)$ has rank $p-1$, by (1). Thus $T(W)$ is either all of $V$ or a nonsingular hyperplane. As $U$ is the radical of $W$, we obtain $T(U)\subseteq\langle J\rangle$. Also $T(\mathbf1)=0$ by self-orthogonality of $U$. The $j$th column of $T(Y_j)$ equals the $j$th column of $T(\mathbf1)$, hence $T(Y_j)=0$. In particular all moments through degree three in $y$ vanish in the binary field.

We claim
$$
T(z)=J,\qquad \bar\tau=1. \tag{4}
$$
Lift $z\in W$ as in (2). The reduction of $X_i^TGCGX_i/2$ depends only on $y_i$, since $Ge_d$ is even and $C$ has even diagonal. If $T(z)=0$ this reduction is linear in $y_i$ (the off-diagonal entries of $GCG$ are even) and $h\equiv\ell(T(z))=0$. Then (2) would express $z$ as an affine function of $y$, contrary to augmented generation. Hence $T(z)=J$, and $T(W)=V$. Now $h$ is odd. In (2) the off-diagonal quadratic part on $y$ from $GCG$ is given by $JJJ=J$ and cancels that of $hq_i$. The only remaining term outside the affine span of $y$ is $\bar\tau z$ from $hq_i$. This proves (4). In particular $q_*(z)=Q(J)=m(m+1)/2\bmod2=1$ by (1).

For a symmetric binary matrix $M$ put $F_M(y)=\sum_{j<k}M_{jk}y_jy_k$. For a binary alternating matrix $B$ we will use
$$
T(F_{JBJ})=B+\ell(B)J, \tag{5}
$$
where a polynomial denotes its evaluation word. Here are details. For $j<k$ in different exchange blocks, $Y_jY_k\in W$ by (4) and the vanishing lower moments. Its dot product with $w\in W$ is $T(w)_{jk}$. By (1) and surjectivity of $T$,
$$
T(Y_jY_k)=JS_{jk}J+cJ.
$$
The $j$th column vanishes by the third moments, so $c=0$. For $j,k$ in a single exchange block, the entries of $T(Y_jY_k)$ vanish on repeated indices. On four distinct indices one can reorder the factors to start with a pair in different blocks and apply the preceding formula. This gives $T(Y_jY_k)=J+S_{jk}$. Linearity gives (5). In particular $T(\bar q)=J$ since $\bar q=F_J(y)+\text{linear}(y)+z$ and $\ell(J)=1$.

## 3. Integral cubic moments

Use the lifts of (2) for $w=\mathbf1$ and $w=Y_j$. Choose $c_i=L_i+2e_i$ with $L_i=1$ or $L_i=(x_i)_j$, respectively. In this section $e$ denotes the correction word, not a basis vector. Because $T(w)=0$, write
$$
C=\begin{pmatrix}2D&K\\ K^T&2u\end{pmatrix},\quad
B=\bar D,\qquad
k=\bar K=\begin{cases}0&w=\mathbf1,\\ J e_j&w=Y_j,\end{cases}
$$
using (4), with $e_j$ here a coordinate basis vector. Then $h$ is even. The first $t$ entries of $\bar R_c$ are zero or $Je_j$, respectively, by $T(\bar q)=J$ and vanishing through degree three in $y$ together with $U\subseteq W$. Consequently $-X_i^TG R_c\equiv L_i$ up to a constant modulo two. The quadratic term of (2) reduces to $y_i^T J B J y_i$ since the cross terms involving $K$ have a factor two. It follows by affine spanning that **$B$ has zero diagonal**.

We need one more bit of (2). Substitute $c_i=L_i+2e_i$, subtract $\lambda L_i$ on the right, and divide by two. The result modulo two has the form
$$
\bar e_i=\text{affine}(y_i)+\eta z_i+\overline{h/2}F_J(y_i)+F_{JBJ}(y_i)+z_i k^T J y_i \tag{6}
$$
for some bit $\eta$. To verify it, put $M=GCG/2$. This matrix is integral, $\bar M_{yy}=JBJ$ has zero diagonal, $M_{yd}\equiv\tau HK\pmod2$ and $M_{dd}\equiv0\pmod4$. The last two congruences follow by block multiplication, using $G_{yd}=2v\equiv0\pmod4$. Hence $X_i^TMX_i/2$ contributes $F_{JBJ}$, a linear term and $z_i k^TJy_i$. The term $(h/2)q_i$ contributes $\overline{h/2}(F_J+z)$ up to a linear term.
The remaining numerator $j_c-X_i^TG R_c-\lambda L_i$ is affine with even coefficients, by (2) modulo two and augmented generation. For the all-ones lift we have $\bar R_c=(0,1)$, since $z\cdot\bar q=1$ by (4). In this case $k=0$ and
$$
\eta=1+\overline{h/2}=1+\ell(B)+\bar u, \tag{7}
$$
where the first one comes from $-X_i^TG R_c/2$ and the second equality uses $h=\mathrm{tr}(DG_{yy})+2v^TK+2\tau u$.

Define the raw integral moment residues
$$
A=\tfrac12\sum_i x_i x_i^T\bmod2,\qquad
A_j=\tfrac12\sum_i (x_i)_j x_i x_i^T\bmod2.
$$
They exist by the binary moment vanishings. In (6) the term with $F_J$ is killed by $T$ by (5). For $w=\mathbf1$, $B=A+T(\bar e)$, so (5)–(7) yield
$$
A=(1+\bar u)J. \tag{8}
$$
From now on $u$ denotes the all-ones lift's entry. For the $Y_j$ lift, $B=A_j+T(\bar e)$ and (5)–(6) similarly give
$$
A_j=T(zY_j)+\mu_j J\qquad(1\le j\le t)
$$
for some bits $\mu_j$. The arrays $(A_j)_{kl}$ and $T(zY_j)_{kl}$ are each symmetric in **all three indices**, including repeated indices. Thus $\mu_j J_{kl}=\mu_k J_{jl}$ for all $j,k,l$. Taking $k$ distinct from $j$ and $l$ the exchange partner of $k$ gives $\mu_j=0$.

This symmetry removes a possible carry when replacing integral coordinates by bits. Write $(x_i)_j=(y_i)_j+2a_{ij}$ with binary entries represented by zeros and ones. Let $D_{jk}=\sum_i(y_i)_j(y_i)_k/2\bmod2$. For distinct $j,k$,
$$
J_{jk}=T(zY_j)_{jk}=(A_j)_{jk}=D_{jk}+\sum_i(y_i)_j a_{ik}\pmod2.
$$
Swapping $j,k$ shows the two correction sums agree. Their sum cancels in $A_{jk}$, so $D_{jk}=A_{jk}$. In particular
$$
q_*(Y_jY_k)=\beta J_{jk}\quad(j<k),\qquad \beta=1+\bar u. \tag{9}
$$

## 4. Two evaluations of the sign

For the all-ones lift, $C=2D'$ since $k=0$. The upper block of $\bar D'$ is $B$ and its last diagonal entry is $\bar u$. The last column of $\overline{D'G}$ is zero and its upper block is $BJ$ regardless of $K/2$. Divide (3) by four and reduce modulo two. Every $c_i$ is odd, so
$$
N/4\equiv\tfrac12\mathrm{tr}((D'G)^2)+(h/2)^2
\equiv\ell(B)+\ell(B)+\bar u=\bar u\pmod2. \tag{10}
$$
Indeed $h/2\equiv\ell(B)+\bar u$ by (7). For the first term the diagonal of $D'G$ modulo two consists of equal pairs $B_{2j-1,2j}$ and a final zero. Half the sum of its diagonal squares thus gives $\ell(B)$ modulo two. The off-diagonal products $(D'G)_{jk}(D'G)_{kj}$ for $j<k$ sum to zero modulo two. Those involving the last coordinate vanish, those within a pair vanish by the zero diagonal of $B$, and those between two pairs cancel on exchanging both indices with their partners.

It remains to show $\beta=0$. We adapt the sign comparison of [Lopez, §3](https://github.com/Javilop/erdos-503-isosceles/blob/285cd1213bbd1e37275da950b72650414719cc3d/paper.tex). Put $U_0=\langle\mathbf1,Y_1,\ldots,Y_t\rangle$ and $W_0=U_0^\perp$. By (1), $q_*$ vanishes on $U_0$ since $T$ does. Translating even words by elements of $U_0$ and averaging therefore cancels the signs outside $W_0$. On $W_0$ the signs are constant on cosets of $U_0$. Hence
$$
\Re((1+\mathrm i)^N)=\sum_{w\text{ even}}(-1)^{q_*(w)}
=|U_0|\sum_{w\in W_0/U_0}(-1)^{q_*(w)}. \tag{11}
$$
The quotient has dimension $N-2(t+1)=p+1$. A basis consists of $z$ and the $p$ products $Y_jY_k$ with $j<k$. They belong to $W_0$ by the known moments. To see independence, their dot products follow from (4) and (5). For two different exchange blocks the four cross products pair off into two pairs, each product paired with the one obtained by exchanging both indices with their partners, with no other nonzero pairings. The remaining $m$ within-block products and $z$ have all off-diagonal pairings one and diagonal zero. This last matrix is nonsingular since its size $m+1$ is even. These pairings prove the basis assertion.

By (9) every cross product has $q_*=0$, so each paired pair contributes a positive factor $2$ to the sum in (11). The within-block products have $q_*=\beta$ and $q_*(z)=1$. Their joint factor, summing over the choice of $z$ last, is
$$
\sum_{r=0}^m\binom mr(-1)^{\beta r+\binom r2}(1+(-1)^{1+r})
=2(-1)^\beta\Im((1+\mathrm i)^m).
$$
Its sign is $(-1)^{s+\beta}$ since $m=4s+1$. The left side of (11) has sign $(-1)^s$ since $N\equiv4s\pmod8$. Thus $\beta=0$. Equations (9) and (10) imply $N/4$ is odd, so $s$ is odd. This proves the theorem.

## 5. Dimension 35

Write $g(d)$ for the maximum size with at most two distances, and $I(d)$ for the isosceles maximum. By [Yi, Corollary 1.5](https://arxiv.org/abs/2611.05421v3), $I(35)=\max\{g(35),631\}$, since neither 35 nor 34 is an odd square minus three. We take this reduction as an external input.

Suppose $g(35)\ge632$ and take 632 points. They have two distinct squared distances $\alpha<\delta$, since at most 36 are equidistant. We give the short rank argument behind the ratio reduction here for clarity. See [Larman, Rogers and Seidel](https://doi.org/10.1112/blms/9.3.261), [Bu et al., Proposition 4.1](https://arxiv.org/pdf/2610.40367v1), [Beltran](https://erdosproblemaday.com/submission/92zjhg) and [Davis and Codex](https://itsdavis.com/solved-conjectures/results/erdos-503-isosceles/proof/) for the classical bounds and their application to these dimensions.

Let $D$ be the squared distance matrix, $E$ the all-ones matrix and $A$ the adjacency matrix for squared distance $\alpha$. Every column of $D$ and $E$ belongs to the span of the constant vector, the vector of squared norms and the 35 coordinate columns. Thus
$$
\frac{\delta E-D}{\delta-\alpha}=kI+A,\qquad k=\frac{\delta}{\delta-\alpha}>1,
$$
has rank at most 37. The eigenvalue $-k$ of $A$ has multiplicity at least 595. Its minimal polynomial over the rationals must be linear, since each distinct conjugate would have that same multiplicity and $2\cdot595>632$. Being a rational algebraic integer, $k$ is an integer.

Now $M=((\delta+\alpha)E-2D)/(\delta-\alpha)$ has rank at most 37, diagonal $\gamma=2k-1$ and off-diagonal entries $\pm1$. Cauchy–Schwarz on its nonzero eigenvalues gives
$$
(632\gamma)^2\le37\,\mathrm{tr}(M^2)=37\cdot632(\gamma^2+631).
$$
Hence $\gamma^2\le37\cdot631/595<49$, leaving $k=2,3$. In either case scale to squared distances $2(k-1),2k$. Since $k(k-1)\equiv2\pmod4$, the theorem excludes both cases at $s=4$.

Thus $I(35)=631$. Explicitly take the $630$ edge sums $e_i+e_j$ in $\mathbb R^{36}$, $i<j$, and their centroid $(1/18,\ldots,1/18)$. All lie in the affine hyperplane of coordinate sum two. The edge sums give only squared distances two and four and the centroid is equidistant from them. This is the known construction attributed to Alweiss and Weisenberg.
