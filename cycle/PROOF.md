# One spare colour in the balanced rainbow cycle problem

**aperezlillo · 31 December 2026 · partial result for [Erdős #811](https://erdosproblemaday.com/problem/811)**

Fix $m\ge5$. Colour $K_n$, $n=mt+1$, so every vertex has $t$ neighbours of each of the $m$ colours. A rainbow copy has all edge colours different. We give a sufficient condition for a positive density of rainbow $C_{m-1}$, or equivalently a necessary obstruction for any sequence of colourings of vanishing such density. The condition probes only a bounded number of eigenvectors, independently of $n$.

## 1. Statement

Let $T_i$ be the adjacency matrix of colour $i$ divided by $t$. It is a real symmetric stochastic contraction. Write $R_i$ for its restriction to the orthogonal complement of the constants. Use the operator norm unless the Hilbert–Schmidt norm is specified. Put
$$
 D=\sum_i R_i^2,\quad h=\lfloor(m-1)/2\rfloor,\quad
 \rho_m(s)=\prod_{j=1}^{h-1}\min\{1,s/(m-j)\}.
$$

Let $b_0$ be the unique positive solution to $\rho_m(b_0)=1/(2(m-1))$ (the function is strictly increasing up to saturation). Set
$$
 b=\max\{b_0,\ m-144\log m\},\qquad P=1_{(b,m]}(D).
$$
Here and below $\log$ is natural. Section 2 gives the elementary option of using $b_0$ alone without any matrix concentration theorem. Write $[A,B]=AB-BA$.

**Theorem.** There exist $\delta_m,c_m>0$ and $t_m$ such that if $t\ge t_m$ and
$$
\max_i\|[D,R_i]P\|\le\delta_m,\qquad
\max_{i,j}\|[R_i,R_j]P\|\le\delta_m,
\tag{1}
$$
then there are at least $c_m n^{m-1}$ labelled rainbow cycles of length $m-1$. **For even $m$ both conditions together can be replaced by**
$$
\max_{i,j,k,l}\|[R_i R_j,R_k R_l]P\|\le\delta_m.
\tag{2}
$$
Repeated indices are allowed in (2). In particular all these cycle lengths have positive rainbow density for asymptotically commuting colour matrices. The even-$m$ version also permits noncommuting reflections with commuting two-step operators, even without the first condition of (1).

In fact
$$
\sum_i R_i=-I/t,\qquad
Q=\operatorname{tr}D=m(m-1+1/t),
\tag{3}
$$
by summing the adjacency matrices and counting entries. Indeed $\operatorname{tr}R_i^2=n/t-1=m-1+1/t$ for each colour individually. Thus $P$ has rank at most $Q/b$. If the number of cycles is $o(n^{m-1})$, there must be a direction above $b\ge m-144\log m$ witnessing a nonvanishing commutator in (1), and for even $m$ also in (2) alone. A vector in that spectral subspace of norm one satisfies $\sum_i(1-\|R_i v\|^2)<m-b$ when the norm-one vector is denoted by $v$.

For a graph with $m$ edges and exactly one cycle, of length $m-1$, any such cycle extends to a rainbow copy. Place the one remaining edge in the unused colour, possibly from a prescribed vertex, avoiding the bounded set of occupied vertices. Isolated vertices pose no restriction. The theorem leaves the general colouring case of this assertion open.

## 2. Attenuation away from the top of the spectrum

Let $A_i$ be any $m$ real symmetric contractions of common finite dimension with
$$
Q_A=\sum_i\operatorname{tr}A_i^2\le m^2,\quad s=\left\|\sum_i A_i^2\right\|.
$$
Let $W$ be the product of $m-1$ distinct $A_i$ in uniformly random order, omitting a uniformly random index. We claim that for $s\le b+o(1)$ along any sequence,
$$
 |\mathbb E\operatorname{tr} W|\le \frac{Q_A}{2m(m-1)}+o(1).
 \tag{4}
$$
Split the word into two parts of lengths $h$ and $m-1-h$. Each has the marginal law of a random prefix of its length. Cauchy–Schwarz for the trace and then for the expectation reduces the estimate to bounding the expected squared Hilbert–Schmidt norm at length $h$, since subsequent multiplication is contractive.

Start with $Q_A/m$ after one letter. Given $j$ letters, the conditional expectation of the square of the next matrix is bounded above in positive semidefinite order by $\min(1,s/(m-j))I$. This yields the bound $(Q_A/m)\rho_m(s)$, proving (4) for $s\le b_0+o(1)$.

For the other case put $L=144\log m$ and suppose $s\le m-L+o(1)$, so $m\ge L$ and $h-1\ge m/4$. For each $i$ keep in $A_i^2$ only eigenvalues greater than $1/m$, obtaining $B_i$. Their ranges together span a space of dimension at most $m Q_A\le m^3$. On this span sample $I-B_i$ for a uniformly random remaining set of $r=m-j\ge m/2$ labels. The minimum eigenvalue of their expected sum is at least $r(L-o(1))/m$.

By the [matrix Chernoff inequality for sampling without replacement, Tropp, Theorem 2.2](https://tropp.caltech.edu/papers/Tro11-Improved-Analysis-preprint.pdf), with lower-tail parameter $1/2$, except with probability at most
$$
 m^3\exp(-(L-o(1))/16)=m^{-6}+o(1),
$$
their average is at least $(L-o(1))/(2m)$ times the identity. Here the individual norm bound is one and $(1-\log 2)/2>1/8$. The indexed population may contain repeats, as is also seen by perturbing the matrices slightly to distinct positive contractions and taking a limit with arbitrarily small slack in the deviation parameter. On the orthogonal complement the average is the identity. If the span is zero the same conclusion is automatic.

Since $0\le A_i^2-B_i\le I/m$, the conditional average of $A_i^2$ over the remaining indices is at most $(1-L/(4m))I$ outside this exceptional event for sufficiently large sequence index. The event estimate concerns the random prefix, with no independence from its product assumed. Every nonempty prefix has squared Hilbert–Schmidt norm at most $Q_A$. Thus the expected squared norm after the next step is at most the previous expectation times $1-L/(4m)$ plus $Q_A(m^{-6}+o(1))$. Iteration to length $h$ gives the bound
$$
 (Q_A/m)(e^{-L/16}+m^{-4})+o(1)
 \le Q_A/(2m(m-1))+o(1).
$$
This proves (4).

## 3. A sharp scalar estimate

Let $z_1,\ldots,z_m\in[-1,1]$ sum to zero. Write $e_j$ for the elementary symmetric polynomial of degree $j$. Then
$$
 |e_{m-1}(z)|\le \frac{\sum_i z_i^2}{m-1}.
 \tag{5}
$$
Apart from the zero vector, equality requires odd $m$, one zero and equal numbers of positive and negative ones.

To prove this, fix either sign and maximise $\pm e_{m-1}(z)-\sum_i z_i^2/(m-1)$ under the constraints. If two interior coordinates differ, hold their sum and the other coordinates fixed. The objective varies as a constant plus the product of the pair times
$$
 \pm e_{m-3}(\text{remaining coordinates})+\frac{2}{m-1}.
$$
At unequal interior values the coefficient must vanish. We may therefore push the pair until a coordinate reaches the boundary without losing maximality. Iterate until all interior coordinates are equal.

If all coordinates are on the boundary, $e_{m-1}=0$ by the sum constraint. Otherwise let $\ell$ be the number of interior coordinates and $a$ their common value. Then $p=\ell|a|$ is an integer with $0\le p<\ell$, and $m\ge \ell+p$. Direct expansion gives
$$
 |e_{m-1}|=\ell |a|^{\ell-1}(1-a^2),\qquad
 \sum_i z_i^2=m-\ell+\ell a^2,
$$
with the zeroth power interpreted as one. For $\ell=1$ this gives the stated equality pattern. For $\ell\ge2$ and $p=0$ only the zero vector can give equality.

For $1\le p<\ell$, the right hand side of (5) is nondecreasing in $m$ with $p,\ell$ fixed, since $\ell(1-a^2)>1$. At $m=\ell+p$ the ratio of left to right is
$$
 (\ell+p-1)(1-p/\ell)(p/\ell)^{\ell-2}.
$$
For $\ell=2,p=1$ it equals one only at $m=3$, which is excluded. For $\ell=3,4$ the maxima are $8/9$ and $27/32$ respectively. For $\ell\ge5$ maximising $(1-x)x^{\ell-2}$ gives an upper bound
$$
 \frac{2\ell-1}{\ell-1}\left(\frac{\ell-2}{\ell-1}\right)^{\ell-2}
 \le \frac94\left(\frac34\right)^3<1
$$
by monotonicity of $(1+1/j)^j$. This proves (5). There is no additional equality arising from the pushing steps. Their final endpoint would be integral, where the displayed coefficient of the last pair is an integer plus $2/(m-1)$, hence nonzero.

## 4. Passing to the high spectral subspace under (1)

Suppose the claim under (1) fails. We can take $t\to\infty$ with the required commutator norms tending to zero and the number of labelled rainbow cycles $o(n^{m-1})$. For an ordered random list of $m-1$ distinct colours,
$$
 \mathbb E\operatorname{tr}(T_{i_1}\cdots T_{i_{m-1}})
 =1+\mathbb E\operatorname{tr}(R_{i_1}\cdots R_{i_{m-1}})=o(1).
 \tag{6}
$$
Indeed, the trace counts closed walks in the specified colours divided by $t^{m-1}$. The walks with a repeated vertex among the $m-1$ positions number $O_m(n^{m-2})$.

After taking a subsequence the number of eigenvalues of $D$ above $b$ is fixed, and each of them converges (use (3)). Take $H$ to be the span of those eigenvectors whose eigenvalues have limits **strictly** greater than $b$. Its orthogonal complement within the mean-zero space then has eigenvalues at most $b+o(1)$. If $H$ is nonempty it is separated from its complement by a fixed positive gap. For a unit eigenvector $v\in H$ with eigenvalue $\lambda$, we have
$$
 (D-\lambda I)R_i v=[D,R_i]v=o(1)
$$
in norm. Hence the off-diagonal blocks of each $R_i$ between $H$ and its complement have Hilbert–Schmidt norm $o(1)$, by the gap, symmetry and bounded dimension of $H$.

Choose orthonormal coordinates in $H$. Pass to a further subsequence where all compressions to $H$ converge to symmetric contractions $U_i$ of a fixed dimension. By (3), $\sum U_i=0$. The commutator conditions pass to these limits because the off-diagonal blocks vanish in norm. The remaining compressions $A_i$ satisfy $s\le b+o(1)$ since compression before squaring can only decrease the compressed sum of squares. Put
$$
 Q_H=\sum_i\operatorname{tr}U_i^2,\qquad
 Q_L=\lim Q_A=m(m-1)-Q_H.
$$
Replacing all matrices in the trace by their block diagonals costs $o(1)$ by telescoping, using the Hilbert–Schmidt bound on one error and on one other factor. Thus (6) splits into the constant term, a limiting high trace and a low trace bounded in absolute value by $Q_L/(2m(m-1))+o(1)$.

If the $U_i$ commute, take a common real orthonormal eigenbasis. Each joint eigenvalue list $z$ contributes $e_{m-1}(z)/m$ to the high trace. By (5) the high trace is at least $-Q_H/(m(m-1))$. Hence (6) forces $Q_L=0$ and equality with the negative sign in (5) for every nonzero list.

We record a fact needed below. For even $m$ and symmetric contractions $U_i$ with sum zero whose pair products $U_iU_j$ commute pairwise, the high trace has the very same lower bound, strict for $Q_H>0$. Here are details. Every square $U_i^2$ commutes with every $U_j$. Indeed if $C=[U_i^2,U_j]$, then $U_i C=[U_i^2,U_iU_j]=0$ and $C U_i=[U_i^2,U_jU_i]=0$. Thus $C$ is supported on the kernel of $U_i$, where its compression is zero. Decompose into joint eigenspaces of the squares. On each, every nonzero $U_i$ is a scalar times a symmetric involution $J_i$. The products $J_iJ_j$ are commuting orthogonal matrices and have a joint orthonormal eigenbasis over the complex numbers.

Choose one such involution $J_a$ on the block, ignoring blocks where all operators vanish. The products are generated by $J_aJ_i$, which conjugation by $J_a$ sends to their inverses. Therefore $J_a$ and hence every $J_i=J_a(J_aJ_i)$ send each joint eigenspace to that with conjugate eigenvalues. On a nonreal pair of eigenspaces every odd word has trace zero, and here $m-1$ is odd. On a real joint eigenspace all $J_i$ are signed copies of $J_a$, so the scalar bound applies. It is strict for every nonzero list since $m$ is even. This proves the claimed strictness for these limiting matrices.

## 4a. The two-step criterion alone for even $m$

Argue by contradiction as in (6) along a sequence with $t\to\infty$, the left side of (2) tending to zero and rainbow density tending to zero. Work on the mean-zero space throughout. Use the subsequence and high eigenspace of Section 4. In this argument write $H$ also for its orthogonal projection and $L=I-H$. The rank $d$ of $H$ is fixed, $H\le P$, and $\|LDL\|\le b+o(1)$. If $d=0$, (4) and (3) already contradict (6). Otherwise there is a fixed $\gamma>0$ such that eventually the spectrum on $H$ is at least $b+2\gamma$ and that on $L$ is at most $b+\gamma$.

Write $B_{ij}=R_iR_j$. By (2), with repeated indices allowed,
$$
\|[D,B_{ij}]H\|\le \sum_a\|[B_{aa},B_{ij}]P\|=o(1).
$$
For each unit eigenvector $v\in H$ of $D$ with eigenvalue $\lambda$, the identity $(D-\lambda I)B_{ij}v=[D,B_{ij}]v$ and the spectral gap give $\|LB_{ij}v\|=o(1)$. Summing squares in an eigenbasis of the fixed-dimensional high space shows $\|LB_{ij}H\|_{\rm HS}=o(1)$. The reverse block obeys the same estimate because $B_{ij}^*=B_{ji}$.

Choose orthonormal coordinates in $H$. Pass to a further subsequence so that the compressions to $H$ of $R_i$ and $B_{ij}$ tend to matrices $U_i$ and $N_{ij}$, respectively. All $N_{ij}$ commute. Indeed, the compression of a product of two $B$'s differs by $o(1)$ in norm from the product of their compressions, and (2) bounds the compressed commutator. More generally, each fixed polynomial in the $B_{ij}$ has off-diagonal blocks of norm $o(1)$ and its high compression converges to the same polynomial in the $N_{ij}$. This follows by multiplication of the two-by-two block matrices, using uniform boundedness for each fixed polynomial.

We next show that for $E=H$ or $L$ all $R_i E R_j$ have off-diagonal blocks of norm $o(1)$ and that the $U_i U_j$ commute pairwise. Fix $\varepsilon>0$. Choose a continuous function on $[0,m]$ equal to zero on $[0,b+\gamma]$, one on $[b+2\gamma,m]$ and linear in between. By polynomial approximation on a compact interval there exists a real polynomial $p$ within $\varepsilon$ of it uniformly. Thus $\|H-p(D)\|\le\varepsilon$ for all sufficiently late members of the sequence. Every $R_i p(D)R_j$ is a fixed polynomial in the $B$'s, since every monomial after expansion has even length and can be grouped into adjacent pairs. Consequently
$$
\limsup\|L R_i H R_j H\|\le\varepsilon,
\qquad
\limsup\|H R_i H R_j L\|\le\varepsilon.
$$
Letting $\varepsilon\downarrow0$ proves the assertion for $E=H$ and subtraction from $B_{ij}$ proves it for $E=L$. Also, the high compression of $R_i H R_j$ is exactly the product of the high compressions of $R_i$ and $R_j$. Its limit $U_i U_j$ is therefore within $\varepsilon$ of a polynomial in the commuting matrices $N_{ab}$. Such polynomials commute pairwise, so all $U_i U_j$ commute by continuity. There is no need to identify $U_i U_j$ with $N_{ij}$.

Put $k=m-1$, which is odd. Expand a trace $\operatorname{tr}(R_{i_1}\cdots R_{i_k})$ by inserting $I=H+L$ at every cyclic vertex. For a fixed choice $E_1,\ldots,E_k\in\{H,L\}$ the term is
$$
\operatorname{tr}(E_1 R_{i_1}E_2 R_{i_2}\cdots E_k R_{i_k}E_1),
$$
where the final $E_1$ is harmless by cyclicity and idempotence. If both projections occur, some $E_j\ne E_{j+2}$ with indices taken modulo $k$, since adding two generates all residues modulo an odd integer. Rotate the trace to start there. Then $E_jR_{i_j}E_{j+1}R_{i_{j+1}}E_{j+2}$ has norm $o(1)$ by the preceding paragraph and rank at most $d$ because one endpoint is $H$. The remaining factors are contractions. Thus the absolute trace is $o(1)$ by the rank bound. There are finitely many terms for fixed $m$. Only the pure high and pure low terms remain up to $o(1)$.

Write $A_i$ for the compressions to $L$. As in Section 4, $\|\sum_i A_i^2\|\le b+o(1)$, $\sum_i U_i=0$, and each $U_i$ is a real symmetric contraction. After one more subsequence let $Q_L=\lim\sum_i\operatorname{tr}A_i^2$ and $Q_H=\sum_i\operatorname{tr}U_i^2$. The full energy (3) now only gives
$$
Q_H+Q_L\le m(m-1),
$$
since the off-diagonal blocks of individual $R_i$ may carry energy. This suffices. By the even-case argument in Section 4, the limiting high trace is at least $-Q_H/(m(m-1))$, strictly so if $Q_H>0$. The low trace is bounded below by $-Q_L/(2m(m-1))+o(1)$ by (4). If $Q_H>0$, the limiting lower bound including the constant term is strictly greater than
$$
1-\frac{Q_H+Q_L/2}{m(m-1)}\ge0.
$$
If $Q_H=0$, it is at least $1/2$. Either case contradicts (6).

**Scope of the reduction.**

The argument uses odd word length essentially. For even word length the cyclic projections may alternate, and the mixed terms need not be negligible. It uses repeated indices in (2) to control the commutator of each pair with $D$. It requires only a gap after taking a subsequence, not a prescribed gap at the cutoff. The order of limits in the polynomial step is essential. The polynomial and $m$ are fixed before taking the sequence limit. This reasoning does not show that the individual $R_i$ asymptotically preserve $H$, or that the first condition can be discarded in the single-step criterion (1).

## 5. Ruling out scalar equality with actual colour operators

It remains to exclude equality in the commuting case for odd $m$. Every nonzero joint list has one zero and $m-1$ signs. Since $Q_H=m(m-1)$, there are $m$ such lists counted with multiplicity. For each fixed colour $i$, the sum of squares in that coordinate tends to $m-1$ on $H$, by (3), the vanishing off-diagonal blocks and $Q_L=0$. Hence exactly one of the $m$ lists has zero there. This is the point at which the formal scalar obstruction must be tested against a colouring.

Take two common unit eigenvectors for lists with respective zero positions $a\ne b$. Lift them back using the chosen coordinates in $H$, scaling by $\sqrt n$ so that the resulting real functions $f,g$ on vertices have unit norm under uniform probability measure. They have mean zero. With lists $z,w$ we have, in this $L^2$ norm,
$$
 T_i f=z_i f+o(1),\qquad T_i g=w_i g+o(1).
$$
We can and do replace each function by a uniformly bounded one at $L^2$ cost $o(1)$. For example take $z_jT_j f$ with $z_j\ne0$, whose pointwise absolute value is at most $\sqrt{n/t}$ by Cauchy–Schwarz. This replacement preserves the approximate equations, mean zero and asymptotic unit norms.

For each $i\ne a$, on a uniform directed edge $(X,Y)$ of colour $i$ we have
$$
 \mathbb E|f(Y)-z_i f(X)|^2=2\|f\|_2^2-2z_i\langle f,T_i f\rangle=o(1).
$$
Thus $|f|$ differs from its image under $T_i$ by $o(1)$ in $L^2$, by averaging. This forces $|f|$ to be asymptotically constant. In detail let $u=|f|-\mathbb E|f|$. Then
$$
 (m-1)u+T_a u=-u/t+o(1)
$$
by (3). Since $T_a$ contracts, $\|u\|_2=o(1)$, and consequently $\||f|-1\|_2=o(1)$. The same holds for $g$. Their product $p=fg$ therefore has norm tending to one by boundedness.

For each $i$, at least one of $z_i,w_i$ is a sign. If $z_i$ is a sign, replace $f(Y)$ by $z_i f(X)$ inside the conditional expectation of $f(Y)g(Y)$ given $X$. The $L^2$ error is $o(1)$ by the preceding edge estimate and boundedness of $g$. This gives
$$
 T_i p=z_i f\,T_i g+o(1)=z_i w_i p+o(1).
$$
The case where only $w_i$ is a sign is identical with the roles exchanged. But $z_i w_i$ is a sign for exactly $m-2$ indices, an odd number. Hence $\sum_i z_iw_i\ne0$. Taking means in the equation for $i=a$ gives $\mathbb E p=o(1)$. By (3), $\|\sum_i T_i p\|_2=o(1)$, contradicting the nonzero sum and $\|p\|_2\to1$. This proves the theorem.

## 6. An example distinguishing the criteria

For $m=2q$ with odd $q\ge3$, (2) can apply even when the colour operators fail to commute on the high spectral subspace. We use a sum colouring, akin to the polygon blowups in [6l5uar, Paper III](https://github.com/6l5uar/erdos-811/blob/main/paper/erdos811_universal_laws_and_barriers.tex), with a repair for this even order.

For every even $t$, use $m$ classes of $t$ vertices indexed by $\mathbb Z/m$ and one extra vertex. Give each ordinary edge between classes $x,y$ colour $x+y$ modulo $m$, allowing $x=y$. Join the extra vertex to class $x$ in colour $2x$. Ordinary vertices are now balanced. The extra vertex sees each even colour $2t$ times and no odd colour.

Pair class $x$ with class $x+q$ for $0\le x<q$. For each pair, match half the vertices in one class bijectively to half in the other. On these matching edges change colour $2x+q$ to $2x$, and change the edges from their endpoints to the extra vertex from $2x$ to $2x+q$. This keeps the ordinary vertices balanced. The extra vertex now sees every colour exactly $t$ times since $x\mapsto 2x+q$ lists all odd residues.

Compare $T_i$ to the ideal matrix $S_i$ with entries $1/t$ on the ordinary blocks $x+y=i$, including diagonals, and zero elsewhere. They differ on only $O_m(t)$ entries, so their Hilbert–Schmidt difference tends to zero. On class-constant functions vanishing at the extra vertex the $S_i$ act by reflections $x\mapsto i-x$, and they vanish on the orthogonal complement. Thus all their pair products commute and each square is the same projection. It follows that (2) and the first condition of (1) hold with errors tending to zero, since all the $T_i$ preserve the mean-zero space.

In contrast the two orders of $S_0,S_1$ give translations by $1$ and $-1$. For the unit vector proportional to the difference of the class indicators at $0,1$, the commutator has norm bounded away from zero independently of $t$. This vector $v$ is mean-zero and $\|(D-mI)v\|=o(1)$, so $\|v-Pv\|=o(1)$ since $b<m$. The second norm in (1) therefore does not tend to zero. This demonstrates that two-step commutation covers an additional case, without claiming that the existence of rainbow cycles on this specific example requires the theorem.

## 7. Context and limits

The colour operators and spectral search for rainbow cycles are part of [6l5uar, Paper I](https://github.com/6l5uar/erdos-811/blob/main/paper/erdos811.tex). [Paper IV](https://github.com/6l5uar/erdos-811/blob/main/paper/erdos811_asymptotic_laws_and_phase_transitions.tex), in its section on commuting-diagonal spectral barriers, exhibits a ratio-one obstruction when $k=4r+2$ and $m=k+1$. The extremal lists in (5) explain this obstruction. The argument with products of functions in Section 5 uses positivity and regularity, additional structure absent from an abstract diagonal spectral estimate.

Our [earlier two-spare-colour argument](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/12f64d20fc19ac4064315396621f1909c4598b93/PROOF.md) proves existence in all balanced colourings, with a density exception at the maximal length for powers of two, for $k\le m-2$. Here $k=m-1$ and the obstruction concerns a specific high spectral subspace. There are also unconditional results for particular lengths, for example [the seven-cycle](https://erdosproblemaday.com/submission/vxnnz3). Neither argument establishes the full classification. This proof gives no explicit values of $\delta_m,c_m,t_m$.
