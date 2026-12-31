# Exact four-support orchard counts and a uniform gap away from harmonic pencils

**aperezlillo · 31 December 2026 · Partial result on [Erdős #669](https://erdosproblemaday.com/problem/669)**

Consider $n$ distinct points of the real plane contained in the union of four distinct lines. Let $f(n),F(n)$ be the maxima, in this class, of the numbers of lines through exactly four and at least four of the points, respectively.

**Theorem.** For all sufficiently large $n$,
$$
 f(n)=F(n)-4=\left\lfloor n^2/28+1/2\right\rfloor .
$$
Moreover, there are absolute constants $\epsilon>0$ and $N$ such that for $n\ge N$, even the at-least-four count is at most $(1-\epsilon)n^2/28$ unless the supports form a harmonic pencil. This means they are concurrent projectively and on sending the common point to infinity and writing their ordered parallel positions as $u_1<u_2<u_3<u_4$, we have
$$
 \eta=\frac{(u_3-u_2)(u_4-u_1)}{(u_3-u_1)(u_4-u_2)}=\frac12.
$$

The uniform part excludes even nonharmonic pencils tending to a harmonic one. We give neither an effective threshold here nor a result determining the unrestricted orchard limit. The only restriction in the theorem on the distribution of the points is the four-line support condition.

We use the following earlier notes of this project as lemmas. They include computational arguments, in particular the rational certificate in [D]. The new argument below is analytic and combinatorial and does not rely on running our accompanying checks.

* [P, Theorem 2, the arithmetic construction](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/2ac4cfaf08f3590d2b0a49de7214a24101c850cb/PROOF.md)
* [B, §§1–3, opposite graphs and the weighted bound](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/f8af7fd65f8b109a41343999d317d6cf7539286d/PROOF.md)
* [D, the irrational gap and reduction to parallel supports](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/0676f37352fb14fe9dc12c66b78c012c2e4693d8/PROOF.md)

## 1. Localization

By [P] the claimed lower value of $f$ is attained or exceeded for all large orders. By [D, §5], which uses [Roche-Newton and Warren, Theorem 1](https://arxiv.org/abs/1805.09188), nonconcurrent supports give $O(n^{11/6})$ counted lines uniformly. In the concurrent case the common point, if selected, may be discarded when counting nonsupport lines. The latter are precisely the transversals after the projective change of chart in [D]. Write $T$ for their number. There are at most four additional lines. At either maximum all supports have more than four selected points for large $n$, since otherwise $T\le4n$ by pairing points. Thus $F=f+4$ there. For parallel lines [D] gives $T\le n^2/28+6$ and for irrational $\eta$ even $T\le0.999 n^2/28+6$.

It suffices therefore to study sequences of parallel examples with rational $\eta$, orders tending to infinity and
$$
 T=n^2/28-o(n^2)
$$
(where the error can have either sign). For the exact count we need only consider a putative sequence with $T>\lfloor n^2/28+1/2\rfloor$. Here and below $n$ counts the remaining points. Discarding a common point could only lower the target in this strict inequality.

Prune levels of small degree (degree counts incident transversals). For the exact problem delete a level whenever its degree is less than $n/14$, updating $n$. By integrality each deletion increases $T-n^2/28$ by at least $1/28$, so there are only $O(1)$ deletions by [D]. The strict inequality survives. For the leading-term problem use threshold $(1-\rho)n/14$, where $\rho\to0$, $\rho n_0\to\infty$ and the initial absolute error plus 6 is $o(\rho n_0^2)$ at initial order $n_0$. Such $\rho$ exists by the hypothesis. Until half are deleted each deletion increases the score by at least $\rho n_0/28-1/28$. Thus only $o(n_0)$ deletions occur and the asymptotic relation survives.

Set $m=n/14$. By [B, §1] the transversals become solutions on four finite sets of real levels
$$
 z=x+y,\quad w=x-\lambda y,\qquad
 x=\eta z+(1-\eta)w,\quad y=(1-\eta)(z-w),
 \qquad \lambda=\eta/(1-\eta).
$$
At least one of the opposite graphs $XY,ZW$ with one edge per transversal is disconnected, since $0<\eta<1$ is rational. Indeed the connected case in [B] forces an algebraic integer. Split that graph into two nonempty groups of components, giving two arrays of dimensions $A_i,B_i$ with occupied cells the edges, $i=1,2$. Every side has size at least $(1-o(1))m$ by pruning. Write $C,D$ for the sizes of the two remaining level sets, common to both arrays. In increasing order of the indices the first output is strictly increasing on chains going right and up, the second on chains going right and down. Hence on such chains at most $C,D$ cells respectively are occupied. Any pair of output values determines the whole solution.

Use unnormalized variables
$$
 s_i=(A_i+B_i)/2,\quad d_i=(A_i-B_i)/2,\quad
 s=s_1+s_2,\quad t=(C+D)/2,\quad s+t=7m .
$$
We record the localization supplied by [B],
$$
 A_i,B_i=2m+o(m),\qquad t=3m+o(m). \tag{1}
$$
In the exact problem all these errors are $O(1)$. Here are details to make the stability inference explicit. By [B, §2] each mass is at most $H(s_i,t)+3$ with
$$
 H(v,t)=
 \begin{cases}
 v^2 & v\le t/2,\\
 v^2-(2v-t)^2/2 & t/2\le v\le t/\sqrt2,\\
 (2-\sqrt2)vt & v\ge t/\sqrt2 .
 \end{cases}
$$
Take any convergent subsequence of the sizes divided by $m$. In the limit $s_i/m\ge1$ and the sum of the two normalized $H$ terms is at least 7. As in [B, §3], $H(v,t)\le (2-\sqrt2)vt$ puts both limiting $s/m,t/m$ strictly between 2.9 and 4.1. A limiting $s_i/m\le t/(2m)$ would bound the sum by $(2-\sqrt2)49/4-(3/2-\sqrt2)2.9<7$. Above that breakpoint concavity applies, with the mean strictly inside the quadratic branch. The sum is bounded by $7-\tfrac72(s/m-4)^2$ in the limit, with strict loss for unequal arguments since their mean lies in a strictly concave neighborhood. Thus $s_i/m\to2$ and $t/m\to3$. Eventually both terms are quadratic, and
$$
 \sum H(s_i,t)=7m^2-\tfrac72(s-4m)^2-\tfrac12(s_1-s_2)^2.
$$
The stronger middle-branch estimate in [B, §2] adds to each $H$ at most
$1+\sqrt2+2(1-1/\sqrt2)^2(1+|d_i|)^2-d_i^2$.
This has a strictly negative quadratic coefficient, proving (1) with the asserted errors.

## 2. Counting holes with two families of paths

Use one $A$ by $B$ array with indices $0\le x<A,0\le y<B$ (indices here are integers, not level values). Write
$$
 p=A+B-C,\quad q=A+B-D,\qquad
 L=\min(x+y+1,A+B-1-x-y),\quad L'=\min(A-x+y,B-y+x).
$$
Thus $L'$ is $L$ after reflecting the second coordinate. In particular $L+L'\ge\min(A,B)+1$. Holes are unoccupied cells.

An up-right unit-step path from the southwest corner to the northeast contains at least $p-1$ holes. Label each hole by the minimum number of holes on such a path from the southwest to that hole inclusive. For $1\le j<p$, the holes of label $j$ meet **every** full path. The minimum up to a cell can increase along a step by at most one, and only at a hole, and the terminal minimum is at least $p-1$. A label-$j$ hole has incoming diagonal length parameter $x+y+1\ge j$ and outgoing parameter $A+B-1-x-y\ge p-j$, the latter by extending a minimizing prefix.

Fix integers $1\le R$ and $2R\le W\le\min(A,B)$. For label $j$ send mass
$r=\min(j,p-j,R)$
along random paths from incoming parameter $r$ through outgoing parameter $r$. Each path must meet that label, since the omitted prefix and suffix can be added and cannot contain it. Use these marginals.

* Start uniformly on the $r$ cells. Expand uniformly at each step from width $l$ to $l+1$ up to $W$. From position $h=0,\ldots,l-1$ in increasing horizontal order move right with probability $(h+1)/(l+1)$ and up otherwise. This gives mass $1/(l+1)$ per position for unit input mass.
* Translate the full width-$W$ diagonal by unit right or up moves to offset $(A-W,B-W)$, alternating until one component is exhausted and finishing the other. End by the reversed, centrally reflected expansion. The marginal at the join is uniform, so these pieces couple by conditioning on the joining cell.

At a cell receiving mass the amount for this label is exactly $r/\min(L,W)$. The mass at any cell is at most $\min(1,R/\min(L,W))$, vanishes outside $|x-y|\le W+|A-B|$, and for $L\ge W$ is at most $R/W$. The support assertion follows from the translation offsets having coordinate difference at most $\max(1,|A-B|)$. We may take mixtures of these routings. For a fixed routing rule, let $f$ be the pointwise maximum of the masses over the labels, zero for an empty family. Since a hole has only one label in this orientation,
$$
 \sum_{\rm holes} f\ \ge\ \sum_{1\le j<p}\min(j,p-j,R)\ \ge\ R(p-R).
 \tag{2}
$$
For $R=\lfloor p/2\rfloor>0$ both right expressions equal $\lfloor p^2/4\rfloor$. For $R>p/2$ use the same sum or the empty sum when $p\le1$. The reflected orientation gives $g$ and $S(q-S)$ with width at least $2S$.

With widths $2R,2S$ we have $f+g\le1$ whenever
$$
 2R+2S+|A-B|\le\min(A,B). \tag{3}
$$
Indeed on the support of $g$, $L\ge\min(A,B)-2S-|A-B|$, and analogously for $f$. Thus where both are positive each is at most half.

## 3. Removing the rounding error

First, $C,D=3m+o(m)$, with errors $O(1)$ in the exact problem. To see the bounded-error statement choose $R,S$ within $O(1)$ of $m/2$ with $R-S=\operatorname{sgn}(p-q)$ if nonzero and with (3), possible by (1) by subtracting a sufficiently large constant. With $h=(p+q)/2=2s_i-t=m+O(1)$, the sum of the two lower bounds in (2) is
$$
 h^2/2-(R-h/2)^2-(S-h/2)^2+(R-S)(p-q)/2 .
$$
Thus the mass of each array is at most $H(s_i,t)+O(1)-|C-D|/2$. This proves the assertion. Similarly, if $|C-D|\ge\gamma m$ along a subsequence for some $0<\gamma<1$, use $R,S$ near $(1/2\pm\gamma/8)m$, larger on the side of larger deficit, subtracting $o(m)$ to secure (3). The gain at least $\gamma^2m^2/8$ exceeds the two-square cost $\gamma^2m^2/32+o(m^2)$, impossible.

In the exact problem we claim that each array has at least
$$
 \lfloor p^2/4\rfloor+\lfloor q^2/4\rfloor \tag{4}
$$
holes, for all sufficiently late members of the sequence. Take $R=\lfloor p/2\rfloor$, $S=\lfloor q/2\rfloor$. Now $R,S=m/2+O(1)$, and (3) may just fail. Choose a fixed integer $b\ge1$ bounding
$$
 |A-B|+\big|\min(A,B)-2R-2S\big| .
$$
Use half-and-half mixtures of widths $2R,2R+K$ and $2S,2S+K$ respectively, with $K=10b$. All fit eventually. We show
$$
 \sum_{\text{all cells}}(f+g-1)_+=o(1).
$$
It suffices to consider cells in both supports, where $L\ge2R-b-K$ and $L'\ge2S-b-K$. Thus each mass is at most $1/2+O(1/m)$. If $L\ge2R$ and $L'\ge2S$ there is no excess. Suppose $L<2R$.

* If $L'\ge2S+K$ then $g\le1/2-K/(4(2S+K))$. For $L<2R-b$ the narrow reflected routing misses the cell and $g\le1/4$. Otherwise $f\le R/(2R-b)=1/2+b/(2(2R-b))$, so in either case $f+g\le1$ eventually.
* If $L'<2S+K$ then $L,L'$ each lie in an interval of bounded length. Each pair of values gives at most four cells by intersecting the two possible diagonals of each orientation. Hence only $O(1)$ cells are involved.

Interchange the orientations for $L'<2S$. This proves the estimate. Inequality (2) and integrality give (4).

Write $p_i=A_i+B_i-C$, $q_i=A_i+B_i-D$, and let $o$ be the number of odd integers among the four deficits. Subtracting (4) from the two areas gives
$$
 T\le 7m^2+o/4
 -\tfrac72(s-4m)^2-\tfrac12(s_1-s_2)^2
 -d_1^2-d_2^2-((C-D)/2)^2. \tag{5}
$$
For a strict violation of the theorem we need $T>7m^2+1/2$. If $C,D$ have opposite parity then $o=2$. Otherwise $o$ is even, so we need $o=4$ and total penalty less than $1/2$. This forces $C=D=c$ and the two side sums to have the same parity. Odd side sums would cost at least $1/2$ in $d_1^2+d_2^2$. Thus both are even, giving integral $d_i,s_i$, whence $d_i=0$ and $s_1=s_2$. Both arrays are squares of the same side $a$. Equality is required in (4) for each since even one extra hole precludes the violation.

Here $2a-c=2R+1$ and $m=(2a+c)/7$. From $|2a-4m|<1/\sqrt7$ we get $|3a-2c|\le1$, hence $a\ge4R+1$. Use single widths $2R+1$ in both orientations. Where both flows occur, $L,L'\ge a-(2R+1)\ge2R$, with at least one strictly larger by $L+L'\ge a+1$. Thus $f+g<1$ there. Where only one occurs we also have strict inequality unless $L\le R$ or $L'\le R$. Consequently equality in (4) forces all holes into the four corner triangles $L\le R$ or $L'\le R$. These disjoint triangles contain exactly $2R(R+1)$ cells, the required hole count. Both arrays therefore have identical occupancy.

Take the central cell $(\lfloor(a-1)/2\rfloor,\lfloor(a-1)/2\rfloor)$ in each. An up-right staircase within $|x-y|\le1$ through this cell meets only the initial and terminal $R$ holes each, hence contains $2a-1-2R=c$ occupied cells. The reflected staircase can likewise pass through the cell since $|x+y-(a-1)|\le1$ there. In either direction an alternating staircase can choose its first step to include the specified middle cell. Each output rank at the cell is therefore fixed by the common occupancy pattern, because the corresponding chain exhausts the output set in increasing order. The two central cells have the same two outputs. This is impossible for distinct solutions, proving the exact assertion.

## 4. Rigidity at the leading term

Return to (1) with $o(m)$ errors. We show that eventually $\eta=1/2$. In each array take $R=S=m/2-o(m)$ rounded down and reduced enough to satisfy (3), and widths $2R,2S$. Both lower bounds in (2) are $m^2/4+o(m^2)$ and the two arrays together have $m^2+o(m^2)$ holes. Hence each array has $m^2/2+o(m^2)$ holes.

For a hole $v$ let $u(v)$ be the actual mass there from its own label in the first orientation, zero if the label is not used. Define $u'(v)$ in the other orientation. By the path argument, for each array
$$
 \sum_{\rm holes}(1-u-u')=o(m^2),\qquad 0\le u+u'\le f+g\le1 .
$$
In each orientation the sum, over used labels, of the excess of the mass on its labelled holes over its starting mass is also $o(m^2)$, by the same sandwich.

For each fixed $0<\delta<1/10$ the region
$$
 L,L'\ge (1/2+\delta)m \tag{6}
$$
has $o(m^2)$ holes. Indeed fix $0<\tau<1/10$. Labels with $r>(1/2-\tau)m$ number at most $2\tau m+o(m)$ in either orientation, since $p,q=m+o(m)$. They contribute in total $O(\tau m^2)+o(m^2)$ mass on their labelled holes by the preceding excess estimate, with an absolute implied constant. All other contributions in (6) are bounded by $(1/2-\tau)m/\min(L,2R)$ or its reflection. If both are present and neither label is in the exceptional range, each is at most $1/2-\tau/2$ eventually by (3). A lone such contribution is at most $(1/2)/(1/2+\delta)$. Hence the number of holes there with no exceptional contribution is $o(m^2)$ for fixed $\tau,\delta$. More explicitly, on **all** holes in (6) the sum of the nonexceptional contributions is at most $1-\min(\tau, \delta)$ eventually. To bound the exceptional holes without dividing by $\tau$, note that if an exceptional contribution is positive it is at least $(1/2-\tau)m/(2R)$ or its reflected counterpart, since the width never exceeds $2R=2S$. Thus only $O(\tau m^2)+o(m^2)$ holes can have such a contribution. Letting $\tau$ tend to zero proves (6).

In one array use zigzags with $x-y$ alternating between $t_0$ and $t_0+1$, for even integers $|t_0|\le m/4$. In each take the segment with $L\ge(1/2+\delta)m$. It has $(3-2\delta)m+o(m)$ cells, uniformly, since there is one position at every permitted integer value of $x+y$ (the parity specifies the difference and the two coordinates lie within the array by (1)). Throughout it $L'\ge(1/2+\delta)m$. The segments are disjoint. The ranks in the first output set along occupied cells are strictly increasing. Therefore the sum of the unused ranks along all segments is $O(\delta m^2)+o(m^2)$, by (6) and $C=3m+o(m)$. Here unused ranks are counted separately for each segment. Apply the same argument after reflection, using the second output and offsets of parity $B\bmod 2$ instead of even.

Consider unit squares with lower left index $(x,y)$ satisfying $|x-m|,|y-m|\le m/20$ and $x-y$ even. There are $\gg m^2$ of them. Their southwest to northeast diagonals are two-step portions of the first segments. Their northwest to southeast diagonals are two-step portions of the reflected segments, since the reflected starting difference is $x+y+2-B$. For large $m$ these portions lie within the indicated ranges. All but $o(m^2)$ squares have all four cells occupied by (6). In each family, except for $O(\delta m^2)+o(m^2)$ squares, the occupied endpoint ranks of these full squares differ by exactly two. Indeed a larger difference skips at least one rank along that two-step portion, and the portions on each segment have disjoint step interiors. Explicitly there are $m/4+O(1)$ segments per orientation, with at most $(\delta/2)m^2+o(m^2)$ missing ranks in each family, versus $m^2/200+O(m)$ candidate squares. Take $\delta=1/1000$ and then $m$ large to obtain a full square with both differences exactly two.

Each of the other two cells has output strictly between the endpoints for the respective orientation. There is only one available intermediate rank, so the two intermediate values agree in each orientation. With $XY$ indices, writing $\Delta x,\Delta y$ for the **positive level gaps**, the equalities say $\Delta x=\Delta y$ and $\Delta x=\lambda\Delta y$. With $ZW$ indices they say $\eta\Delta z=(1-\eta)\Delta w$ and $\Delta z=\Delta w$. Either way $\eta=1/2$.

If the uniform gap failed there would be a sequence of nonharmonic examples with orders tending to infinity and at-least-four counts approaching or exceeding the leading ratio. Section 1 reduces this to the just excluded sequence with rational $\eta\ne1/2$. This proves the theorem. $\square$

The mathematics and code were developed using OpenAI Codex under user direction. Separate Codex agents were used for review. No formal certification, human verification or priority is claimed.
