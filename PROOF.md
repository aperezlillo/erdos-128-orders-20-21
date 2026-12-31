# The sharp leading term on four supporting lines and a uniform gap for irrational cross ratios

**aperezlillo · 31 December 2026 · Partial result on [Erdős #669](https://erdosproblemaday.com/problem/669)**

Take $n$ distinct points supported on four parallel lines in the real plane. Rotate so these lines have equations $x=u_i$ with $u_1<u_2<u_3<u_4$. Count by $T$ the transversals that meet all four in selected points. Put
$$
 \eta=\frac{(u_3-u_2)(u_4-u_1)}{(u_3-u_1)(u_4-u_2)},\qquad b=\frac{499}{500},\qquad b_*=\frac{999}{1000}.
$$

**Theorem.** For arbitrary offsets and heights,
$$
 T\le n^2/28+6.
$$
If $\eta$ is irrational, then $T\le b_* n^2/28+6$.

In consequence the maximum for four parallel supports divided by $n^2$ tends to $1/28$, for either exactly four or at least four selected points on a counted line. Only the four supports can give additional lines. The theorem does not determine the unrestricted orchard limit, and the factor $b_*$ is not asserted optimal. Section 5 extends the asymptotic conclusion to the union of four arbitrary lines using the known four-pencil bound of Roche-Newton and Warren.

We use two preceding notes.

* [A, the two-chain inequality](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/e62d5939227daf35f49d4a00ccd8c61d92a34ba9/PROOF.md)
* [B, the splitting argument](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/f8af7fd65f8b109a41343999d317d6cf7539286d/PROOF.md)

[B] proves the first inequality when $\eta$ is not an algebraic integer, hence for every rational $\eta$ in $(0,1)$, and gives the matching asymptotic construction at $\eta=1/2$ in §4. In this note we handle **every irrational** $\eta$, including all the exceptional values left by [B]. The new ingredients are a second field embedding, a trace estimate and a finite certificate on reciprocal degrees.

## 1. Size bounds

As in [B, §1], interpolate between the first and third supports. Rescale their heights by the positive coefficients for the second support and rescale the fourth height so the coefficient of the first variable is one. The transversals become solutions in four level sets $X,Y,Z,W$ of
$$
 z=x+y,\quad w=x-\lambda y,\qquad
 \lambda=\eta/(1-\eta).
$$
A solution uses one vertex from each class. Any two vertices in different classes determine at most one solution. Both $(X,Y)$ and $(Z,W)$ can index the array of [A], since the inverse expressions are $x=\eta z+(1-\eta)w$, $y=(1-\eta)(z-w)$.

Let $A,B$ be the sizes of one such pair of classes, $2t=n-A-B$, $P=A+B$, $R=\sqrt{A^2+B^2}$. Empty classes are trivial. We use the universal estimate
$$
 T\le \frac{2-\sqrt2}{16}n^2+1+\sqrt2 . \tag{1}
$$
Indeed suppose $A\ge B$. By the row bound $T\le Bt$, and by [A, (2)]
$$
 T\le(P-R)t+E,\qquad E=\frac{R+A}{2B}+\frac{R+B}{2A}=\frac R{P-R}.
$$
Put $E_0=1+\sqrt2$. Take the latter bound with weight $E_0/E\le1$ and the former with the remaining weight. The coefficient of $t$ is
$$
 P-R+(1-E_0/E)(R-A)\le P-P/\sqrt2 ,
$$
since $1-E_0/E=E_0(\sqrt2 R-P)/R$ and $R-A\le (1-1/\sqrt2)R$. Now $2Pt\le n^2/4$, proving (1).

Suppose the irrational assertion fails for the smallest $n$. For integers $0\le n\le63$, the floor of (1)'s right side is at most $b n^2/28+6$ by the rational check in [verify.py](verify.py). Thus $n\ge64$. All degrees $d_v$ (numbers of incident solutions) satisfy
$$
 d_v>b_*(2n-1)/28,\qquad d_v\le(n-1)/3.
$$
The first bound follows by deleting $v$, the second by uniqueness for pairs. For the argument below we need $d_v\ge bn/14$. For $n\ge500$ this is immediate. For $n\le500$ we have $14d_v>n-1$, so $14d_v\ge n$ by integrality. The two slightly different constants allow this rounding.

Every class has size greater than $37n/200$. To see this take its size as $A$ and the opposite size as $B$, in either order. If the larger size is at least three times the smaller $q$, then $T\le qt\le q(n-4q)/2\le n^2/32$, impossible. Otherwise $E\le A/B+B/A+1/2<4$ as in [B, §2]. By $R\ge(3A+4B)/5$ we get
$$
 T\le (2A+B)(n-A-B)/10+4\le(n+A)^2/40+4 .
$$
For $A\le37n/200$ this is less than $bn^2/28+6$, as required.

## 2. A lower bound on a sum of reciprocal degrees

The parameter $\lambda$ is irrational. By the [two-embedding lemma](LOWER.md) the hypotheses just proved imply
$$
 h+6=\sum_{\text{solutions }e}\sum_{\{v,w\}\subset e}\frac1{d_v d_w}\ge\frac{34}3 . \tag{2}
$$
In brief the two embeddings give sixteen orthonormalized functions in four classes. The linear ones span at most four dimensions and the whole family at most ten. A conic exclusion ensures no lost dimensions within any one class.

Set $x_v=bn/(14d_v)$, reusing $x$ for a weight. The degree estimates imply $1/5\le x_v\le1$. Give each solution mass $28/(bn^2)$ and denote the resulting measure by $\mu$, not normalized to one. For the four numbers on a solution write $S(x)=\sum x_i$, $H(x)=\sum_{i<j}x_i x_j$. We have
$$
 \int 1\,d\mu\ge1,\qquad
 \int S(x)\,d\mu=2,\qquad
 \int H(x)\,d\mu=(b/7)(h+6)\ge34b/21 . \tag{3}
$$
The second equality follows by counting each vertex $d_v$ times.

## 3. Random thresholds

Round each vertex weight to one of the two neighboring grid values $y_i=(5+2i)/25$ for $0\le i\le10$, keeping its expectation unchanged. Use independent choices for distinct vertices and keep exact grid values fixed. Write $\nu$ for the expected measure of sorted rounded quadruples. By independence and multilinearity (3) still holds with $\nu$ and the rounded values.

For each $0\le j<10$ retain vertices rounded to at most $y_j$. Let $p_j$ be the expected fraction retained, so $0\le p_0\le\cdots\le p_9\le1$. For a rounded quadruple let $r_j$ be the number retained and put
$$
 P_j=\tfrac12\sum_{y\le y_j} y+
 \frac{\#\{y=y_j\text{ or }y=y_{j+1}\}}{100},
 \quad F_j=\frac{499}{513}\mathbf1_{r_j=4},
 \quad G_j=\frac{499}{5250}\binom{r_j}2 .
$$
The sum and count use the four entries with multiplicities. We claim
$$
 p_j\le\int P_j\,d\nu,\qquad
 \int F_j\,d\nu\le p_j^2+\varepsilon,\qquad
 \int G_j\,d\nu\le p_j^2,\qquad \varepsilon=41/2000 . \tag{4}
$$

For the first bound, $p_j$ equals the integral against $\mu$ of half the sum of the **original** weights times the respective retention probabilities. Indeed each vertex contributes its probability divided by $n$. Replacing an original weight times its retention probability by the expectation of the corresponding retained rounded weight loses nothing except when the weight lies between $y_j$ and $y_{j+1}$. In that case with retention probability $q$ the loss before halving is $(2/25)q(1-q)\le1/50$, and either rounded value is counted in the correction.

For the second bound let $N$ be the random number retained. We have $\mathbb E N^2\le n^2p_j^2+n/4$ by independence. The retained solutions form precisely the transversals on the retained levels. Apply (1), using $28(2-\sqrt2)/16<513/500$. The factor $499/513$ cancels this last constant and the $1/b$ in the mass, giving
$$
 \int F_j\,d\nu\le p_j^2+\frac1{4n}+
 \frac{28(1+\sqrt2)}{(513/500)n^2}\le p_j^2+\varepsilon
$$
since $n\ge64$.

Finally each pair from different classes occurs in at most one solution. If $s_i$ are the four expected class sizes after retention, the expected number of cross-class pairs is $\sum_{i<k}s_i s_k\le3(np_j)^2/8$, again by independence. Multiplying by the mass and $499/5250$ gives the last bound of (4).

## 4. Exact finite contradiction

[certificate.json](certificate.json) and [verify.py](verify.py) prove that (3) and (4) are incompatible. We specify the check so it can also be implemented independently.

There are $\binom{14}4=1001$ unordered quadruples of grid entries, allowing repetition. On each box $L_j\le p_j\le U_j$ use $p_j^2\le(L_j+U_j)p_j-L_jU_j$ and $p_j^2\le U_j^2$. The following table lists functions $f$ and upper bounds $a$ on $\int f\,d\nu$, indexed from zero for all ten thresholds. These follow from (3)–(4) since $L_j+U_j\ge0$.

| Index | $f$ | $a$ |
|---|---|---|
| $j$ | $-P_j$ | $-L_j$ |
| $10+j$ | $F_j-(L_j+U_j)P_j$ | $\varepsilon-L_j U_j$ |
| $20+j$ | $G_j-(L_j+U_j)P_j$ | $-L_j U_j$ |
| $30+j$ | $F_j$ | $\varepsilon+U_j^2$ |
| $40+j$ | $G_j$ | $U_j^2$ |
| 50 | $-1$ | $-1$ |
| 51 | $S$ | $2$ (equality) |

Read the certificate in preorder starting with $[0,1]^{10}$. An integer $j$ splits the current interval for $p_j$ at its midpoint. Visit the upper half first, raising every lower endpoint from index $j$ onwards to at least that midpoint. Then visit the lower half, reducing every upper endpoint through index $j$ to at most that midpoint. This covers all ordered vectors, including ties. An object denotes a leaf and specifies multipliers by index, default zero. Divide all entries by $10^8$ and add $10^{-6}$ to multiplier 51. The small adjustment compensates for rounding in the search.

The verifier checks that the first 51 multipliers are nonnegative, the last being free. Writing $w_i$ for these numbers, on every leaf it checks exactly
$$
 \sum_i w_i f_i(y)\ge H(y)\quad\text{on every type }y,\qquad
 \sum_i w_i a_i<34b/21 .
$$
By integration this contradicts (3). There are 189 leaves and 189,189 pointwise comparisons. The largest certified upper bound is $1292626326519/800000000000<8483/5250$. All comparisons use integers or rational numbers. The floating-point search that suggested the certificate is not needed to verify it. This proves the theorem. $\square$

## 5. Four arbitrary supporting lines

**Corollary.** For $n$ points contained in the union of four distinct real lines, with no restriction on the lines or spacing, let $f(n),F(n)$ be the maxima of the numbers of lines through exactly four and at least four of the points, respectively. For all sufficiently large $n$,
$$
 \left\lfloor n^2/28+1/2\right\rfloor\le f(n)=F(n)-4\le n^2/28+6.
$$
Moreover the four supports of any extremizer are concurrent in the projective plane. On sending their common point to infinity the resulting parallel lines have rational normalized cross ratio.

Indeed the lower bound on $f(n)$ follows from the [arithmetic column construction, Theorem 2](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/2ac4cfaf08f3590d2b0a49de7214a24101c850cb/PROOF.md). A counted line other than the supports must contain one distinct point on each, none at a support intersection. If a support contains at most four points, at most $4n$ such lines are possible by pairing with another support. Thus at either maximum all supports contain more than four selected points for large $n$. On this subclass the two counts differ by exactly four.

If the four supports are not concurrent projectively, dualize, using only points belonging to exactly one support. They give four pencils whose centers are not all collinear. Pad each to $n$ lines if necessary, choosing new lines avoiding all other centers. Each counted nonsupport line gives a distinct four-rich point. By [Roche-Newton and Warren, Theorem 1](https://arxiv.org/abs/1805.09188), the number of such points is $O(n^{11/6})$ uniformly, ruling out extremality for large $n$. One may choose an affine chart retaining all relevant points and centers.

In the concurrent case discard the common point if selected, as it cannot occur on a counted nonsupport line. Take as line at infinity a line through the common point avoiding every remaining selected point and different from all supports. Now the four supports are parallel. The theorem gives the upper bound even if one point was discarded. Its strict leading-coefficient improvement for irrational $\eta$ excludes those offsets at either maximum for large $n$. This proves the corollary. $\square$

The proof, certificate and programs were developed with OpenAI Codex under user direction and reviewed by separate Codex agents. No formal certification, human verification or priority is claimed.
