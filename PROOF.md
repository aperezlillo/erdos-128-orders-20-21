# Forced induced subgraphs for Erdős problem 734

**aperezlillo · Partial result**

Let a design on $n$ points consist of proper blocks of sizes $2$ through $n-1$, with every pair of points in exactly one block. Empty blocks and singletons, if allowed, may be discarded. Let $M$ be the maximum multiplicity of a block size. The [question](https://erdosproblemaday.com/problem/734) asks for designs with $M=O(\sqrt n)$ for all sufficiently large $n$.

Say that a finite simple graph occurs if it is the **induced** intersection graph of some distinct blocks. We impose two extra conditions throughout. The chosen sizes must all be distinct, and no point may lie in three chosen blocks. Thus each edge is witnessed by a separate point, since two blocks intersect in at most one point.

**Theorem.** For any fixed $C>0$, in every design with $M\le C\sqrt n$ the largest $h$ for which **every** graph on $h$ vertices occurs with these extra conditions is $\Theta_C(\log n)$ as $n$ grows. Moreover, for fixed $h\ge 2$, if even one graph on $h$ vertices fails to occur with the extra conditions then

$$
M=\Omega_h\left(n^{1/2+1/(2h-1)}\right).
$$

For example, avoiding the four-vertex induced path even with these extra conditions forces $M=\Omega(n^{9/14})$. The bounds are necessary conditions. We do not construct the designs in question or rule them out in general.

## 1. Finding many intermediate sizes

Write $s_B=|B|$, $b$ for the number of blocks, $L=\sum_B s_B$, $K=\max_B s_B$, and $r_x$ for the number of blocks containing point $x$. We will work uniformly for

$$
R=\max(1,M/\sqrt n)\le n^{1/3},\qquad q=\sqrt n R^{-1/3}.
$$

All subsequent estimates in this range hold for sufficiently large $n$ with an absolute threshold. Pair counting gives $\sum_B s_B(s_B-1)=n(n-1)$ and $\sum_B s_B^2\le 2n^2$. There are at most $qM$ blocks of size at most $q$ and at most $2n^2/q^2$ larger ones. Hence

$$
b\le3nR^{2/3},\qquad L\le \sqrt{2b}\,n\le3 n^{3/2}R^{1/3}.
$$

In fact $K\le12\sqrt n R^{1/3}$. To see this, fix a largest block. Each of the $n-K$ outside points lies on $K$ distinct blocks joining it to the largest block. At most $n-K-1$ of these can have a second outside point. If $K>3n/4$, this forces more than $n/2$ distinct blocks of size two even for just one outside point, contradicting $M\le n^{5/6}$. Otherwise $L\ge (n-K)K\ge nK/4$.

We use a simple form of the weighted incidence estimate (see the references below). Write $A$ for the point by block incidence matrix. For all nonnegative weights $w_B$, Cauchy–Schwarz and pairwise intersections of size at most one give

$$
\left(\sum_B s_B w_B\right)^2/n\le \|Aw\|^2
\le \left(\sum_B w_B\right)^2+\sum_B(s_B-1) w_B^2.
$$

Put $w_B=(s_B-\sqrt n)_+/(s_B-1)$ and $U=\sum_B(s_B-1)w_B^2$. Then $\sum_B s_Bw_B=\sqrt n\sum_Bw_B+U$, so $2U\sum_B w_B/\sqrt n+U^2/n\le U$. Thus $U\le n$ and $\sum_B w_B\le\sqrt n/2$ (if $U=0$ all weights vanish).

Let $\eta=1/(100R)$. Blocks with $(1+\eta)\sqrt n<s_B\le 2\sqrt n$ have $w_B\ge 1/(101R)$, contributing in total at most $202Rn^{3/2}$ to $\sum s_B^2$. Blocks with $s_B>2\sqrt n$ satisfy $s_B^2\le4K(s_B-1)w_B^2$ and so contribute at most $4Kn$. Both bounds are $o(n^2)$ uniformly in our range. The closed band $|s_B-\sqrt n|\le\eta\sqrt n$ contains at most $(2\eta\sqrt n+1)M\le n/50+n^{5/6}$ blocks, contributing less than $n^2/10$ for large $n$. Blocks smaller than $q/4$ contribute at most $M(q/4)^3\le n^2/64$. Since the sum of squares is at least $n(n-1)$, **at least $n/2$ blocks** have

$$
q/4\le s_B<(1-\eta)\sqrt n.
$$

## 2. A subfamily with a spectral estimate

Large $r_x$ cannot simply be ignored when bounding an operator norm. We remove every intermediate block touching any point of degree greater than $D=1000\sqrt{Rn}$. Fewer than $\sqrt n/100$ points can have such degree. Otherwise take $a=\lfloor\sqrt n/100\rfloor$ of them in a set $X$ and let $Q$ count the blocks touching $X$. Since the $j$th smallest of these blocks has size at least $1+j/M$, we have

$$
Q^2/(2M)\le \sum_{B:B\cap X\ne\varnothing}(s_B-1)
\le \sum_{x\in X}\sum_{B\ni x}(s_B-1)=a(n-1).
$$

Each block meeting $X$ in $t\ge1$ points contributes $t-1\le\binom t2$ excess incidences, so

$$
aD<\sum_{x\in X}r_x\le Q+\binom a2\le\sqrt{2Man}+a^2/2 .
$$

This is impossible since $a\ge\sqrt n/200$ gives $aD\ge5\sqrt R\,n$, while the right side is at most $(\sqrt{2/100}+1/20000)\sqrt R\, n$.

The intermediate blocks through any one point contribute at most $2\sqrt n(n-1)$ to $\sum s_B^2$ since $s_B^2\le 2\sqrt n(s_B-1)$. Thus removing the blocks through all high-degree points costs at most $n^2/50$ from the sum of squares. By the same estimates as in Section 1 the surviving family $\mathcal F$ has at least $n/3$ blocks, each contributing at most $n$.

Let $n'$ be the number of remaining points, so $n'\ge(1-\eta/2)n$ for all sufficiently large $n$ in the stated range. The identity
$$
AA^\top=J+\operatorname{diag}(r_x-1)
$$
holds with $J$ the all-ones matrix. Let $A_0$ consist of the remaining point rows of $A$, keeping **all** columns for the moment, and let $P$ project orthogonally off the constant vector on these rows. Then $\|P A_0\|_{\rm op}^2\le D$ by applying the identity above to $P A_0 A_0^\top P$. Restricting now to columns in $\mathcal F$ gives a matrix $V$ of incidences on the remaining points with $\|PV\|_{\rm op}^2\le D$. These columns kept all their points.

Let $G$ denote the zero-diagonal adjacency matrix of the intersection graph on $\mathcal F$, and $s$ its vector of block sizes. Then

$$
G-ss^\top/n'=V^\top PV-\operatorname{diag}(s),\qquad
\|G-ss^\top/n'\|_{\rm op}\le D+\sqrt n=:E.
$$

Every entry of $ss^\top/n'$ is in $[\eta,1-\eta]$, since its minimum is at least $1/(16R^{2/3})$ and its maximum is at most $(1-\eta)^2/(1-\eta/2)$.

## 3. Simultaneous lists and the power bound

For each of $h\ge 2$ labelled vertices prescribe a list, meaning a subset of $\mathcal F$. Different lists may overlap. If each list has at least $m$ entries, every labelled graph on these vertices can be realized from the lists with both extra conditions provided

$$
m(200R)^{-(h-2)}\ \ge\ T:=10^6 h^2 R^{3/2}\sqrt n .
\tag{1}
$$

Indeed, for any current list $Y$, all but at most $(2E/\eta)^2/|Y|$ blocks have at least $\eta |Y|/2$ neighbors and at least $\eta |Y|/2$ nonneighbors in $Y$ (here nonneighbors include the block itself). Otherwise too many coordinates of $(G-ss^\top/n')1_Y$ would have absolute value exceeding $\eta |Y|/2$, contradicting the norm bound.

For the first $h-2$ vertices choose blocks in order. Before each choice, all remaining lists have at least $T$ entries by (1) and the retention rule below. In the current list discard the exceptional choices for every later list, all sizes already used, and every block through a point shared by two previous choices. At most

$$
h(2E/\eta)^2/T + hM + h^2 D < T/2
$$

choices are discarded, using $E\le1001\sqrt{Rn}$ and $R\ge1$. Choose any survivor, then retain in each later list just its neighbors or its nonneighbors as prescribed. This retains a fraction at least $1/(200R)$ each time.

Both final lists have at least $T$ entries. From each remove used sizes and blocks through previously shared points at cost at most $hM+h^2 D<T/10$. Now separate the two lists by size. Take a median size in each, order the lists by their medians, retain only the sizes strictly below the first median in the first list and strictly above the second median in the second list. This leaves at least $0.45T-M\ge T/4$ in each, as any one size occurs at most $M$ times. The exception count for the second list is at most $4(2E/\eta)^2/T<T/4$. Thus we can choose a first block leaving at least $T/(800R)=1250h^2\sqrt{Rn}$ candidates in the second list for the prescribed relation. At most $hD$ are lost by forbidding blocks through the new intersection points just created. A choice remains. The size and shared-point exclusions enforce both extra conditions. This proves (1).

Take all lists equal to $\mathcal F$ and use $m=n/3$. For bounded $R$, (1) holds for $h=\lfloor c_C\log n\rfloor$ with sufficiently small $c_C>0$, for example $1/(4\log(200\max(1,C)))$. Conversely all labelled graphs on $h$ vertices require $2^{\binom h2}\le b^h$ ordered choices, giving $h\le 1+2\log_2 b=O_C(\log n)$.

For fixed $h\ge2$ an absent graph forces (1) to fail, so

$$
R^{h-1/2}>\frac{\sqrt n}{3\cdot10^6 h^2\,200^{h-2}} .
$$

This implies the claimed power bound since eventually $R>1$. Outside the range used for the proof, $R>n^{1/3}$ already suffices for all $h\ge2$. $\square$

## Context

The weighted inequality is background, not a novelty claim. See [B. L. Koch, version 2](https://doi.org/10.5281/zenodo.25134586) and [L. López Sanz, weighted incidence bounds, including intersection-graph constraints](https://github.com/llopez-s/erdos-734-incidence-bounds). Our focus is the simultaneous embedding conclusion and the resulting multiplicity obstruction. The conclusion chooses an entire configuration. It does not assert that every *prescribed* partial configuration can be extended, as in [existential closure of block-intersection graphs](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r70).
