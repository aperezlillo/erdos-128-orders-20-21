# Arbitrary sets of chromatic numbers via two planting sizes

**aperezlillo · 31 December 2026**

## Statement and scope

Let $X_n=\chi(G(n,p))$, with a fixed $0<p<1$, and put

$$
M_K(n)=\max_{S\subset\mathbb Z,\ |S|\le K}\Pr(X_n\in S).
$$

The set is deterministic and may depend on $n$. There is no restriction on the gaps between its elements. Write $p_*=1-e^{-2}$ and use natural logarithms except where a base is given.

**Theorem.** For $0\le c<1/2$ and any positive integers $K_n\le n^{c+o(1)}$,

$$
\liminf_{n\to\infty} M_{K_n}(n)
\ \le\
\begin{cases}
2c & (0<p\le p_*),\\
0  & (p_*<p<1).
\end{cases} \tag{1}
$$

**Quantitative density bounds.** Write $b=(1-p)^{-1}$, $u=2/\log b$ and $q=\exp(1/u)$. For $t$ strictly between the corresponding bound in (1) and $1$, set

$$
G_t=\{n\ge1:M_{K_n}(n)\le t\},\qquad
\Delta_t=
\begin{cases}
(t-2c)^2/(2t) & (0<p\le p_*),\\
1-\max\{u,2c\} & (p_*<p<1).
\end{cases}
$$

Define the second constant
$$
B_t=\begin{cases}
\big[u(e^{(t-2c)/u}-1)-(t-2c)\big]/t & (p\le p_*),\\
e^{\Delta_t/u}-1 & (p>p_*).
\end{cases}
$$

The lower logarithmic and natural densities satisfy

$$
\liminf_{N\to\infty}\frac{1}{\log N}\sum_{\substack{n\le N\\n\in G_t}}\frac1n
\ \ge\ \Delta_t,\qquad
\liminf_{N\to\infty}\frac{|G_t\cap[1,N]|}{N}
\ \ge\ \frac{B_t}{q-1}.
$$

For $p=1/2$ we also have

$$
\liminf_{N\to\infty}\frac{|G_t\cap[N,2N]|}{N}
\ \ge\ (1+\sqrt2)B_t.
$$

The case $t\ge1$ is automatic. We do not claim optimal density constants.

This gives the sharp exponent $1/2$ for the cardinality of sets capturing probability $1-o(1)$ at **all** orders, in the sense that no smaller fixed exponent suffices and $n^{1/2+o(1)}$ always suffices by vertex exposure. At $p=1/2$ and $c=0$ it also gives a short independent negative answer to [Erdős #1156(i)](https://erdosproblemaday.com/problem/1156), even for a subpolynomial number of values. The theorem does not prove the eventual bound in (ii).

**Prior work.** At $p=1/2$, Howe, Huffman, Kohlmeyer and Kruer [HHKK] proposed answers to both original questions in November 2026. A subsequent review [P] identified a missing normalization in their conditional second moment. Chan's December preprint [C] treats this issue in Part V. Its Theorem 1(B) implies both answers. We make no priority claim for them.

The interval bound in Theorem 1(B) alone need not control $n^c$ separated points. For example, a uniform law on $\lceil\log n\rceil$ points at spacing $\lfloor\sqrt n/\log^3 n\rfloor$ gives mass $o(1)$ to every interval of length $n^{1/2-\epsilon}$ for each fixed $\epsilon>0$. Yet all its mass lies on a subpolynomial set. **Other estimates in [C] have stronger implications.** Taking the written endpoint estimates there as inputs gives $\liminf M_{K_n}(n)=0$ at $p=1/2$ for all $c<1/2$, together with qualitative density bounds. Section 7 explains this deduction separately.

The argument in §§1–6 works for every fixed $p$ and uses the location results of Heckel and the planting idea of Heckel and Riordan [H, HR]. It is independent of [HHKK] and [C]. Comparing two planting sizes at the same final order and summing the resulting distribution inequalities selectively gives a bound in each fixed interior phase band (4). These band estimates yield the explicit density constants above.

## 1. Location and phase

For large real $x$ put

$$
A(x)=2\log_b x-2\log_b\log_b x+2\log_b(e/2)+1,\qquad
a(x)=\lfloor A(x)\rfloor,\qquad \phi(x)=A(x)-a(x).
$$

In particular $xA'(x)=u(1-1/\log x)$. Write $m_n=\mathbb E X_n$. The only input on the typical value is

$$
m_n =
\begin{cases}
n/(A(n)-1-u)+o(n/\log^2 n) & (p\le p_*),\\
n/(a(n)-1)+o(n/\log^2 n) & (p>p_*,\ \phi(n)\ge u).
\end{cases} \tag{2}
$$

These are [HR, Theorem 2 and Lemma 25], respectively, stated there with high probability for $X_n$. To pass to the mean, reveal the independent batches of edges from each vertex to earlier vertices. Changing one batch changes $X_n$ by at most one since deletion of its vertex leaves the same graph. Thus

$$
\Pr(|X_n-m_n|>z)\le 2\exp(-2z^2/n). \tag{3}
$$

The event $|X_n-m_n|\le \sqrt{n\log n}$ intersects the high probability event in [HR], and this radius is $o(n/\log^2 n)$, giving (2).

Fix constants $2c<r<s<1$, requiring also $u<r$ when $p>p_*$. Work in any full phase band

$$
I_j=[L_j,R_j]=\{x:A(x)\in[j+r,j+s]\}
$$

on the eventual increasing branch, for integers $j\to\infty$. Write $a=j$, $D=a(a-1)$ and $L=L_j$. By integrating $A'$ we have $R_j/L_j\to \exp((s-r)/u)>1$ and $L_{j+1}/L_j\to\exp(1/u)$. In particular $a\asymp\log L$, the band has length $\Theta(L)$ and all errors below are uniform in the indicated band. It suffices to prove

$$
\frac1{|I_j\cap\mathbb Z|}\sum_{n\in I_j\cap\mathbb Z} M_{K_n}(n)
\ \le\ \begin{cases}s+o(1)&p\le p_*,\\ o(1)&p>p_*.\end{cases} \tag{4}
$$

## 2. Two comparisons at a common order

Let $F_n$ denote the distribution function of $X_n$. For $n,n+D\in I_j$ we claim, simultaneously for every integer $k$,

$$
\begin{aligned}
F_{n+D}(k+a)&\ge F_n(k+1)-\epsilon_n,\\
F_{n+D}(k+a)&\ge F_n(k)-\eta_n,
\end{aligned}
\qquad
\epsilon_n\le L^{-r/2+o(1)},\qquad
\eta_n\le L^{-(1+r)/2+o(1)}. \tag{5}
$$

Here is a derivation including the error estimates. At order $v$ plant a uniform independent $h$-set by suppressing its internal edges. The remaining $v-h$ vertices have the ordinary graph law. A single extra colour covers the planted set. If $T_h$ counts the independent $h$-sets in an ordinary graph and $\mu_h=\binom vh b^{-\binom h2}$, the planted law has density $T_h/\mu_h$ relative to the ordinary one, by averaging the conditional laws over the possible sets. Its total variation distance is at most $\tfrac12\sqrt{\mathrm{Var}(T_h)/\mu_h^2}$. Consequently for each $z$,

$$
F_v(z+1)\ge F_{v-h}(z)-\tfrac12\sqrt{\mathrm{Var}(T_h)/\mu_h^2}. \tag{6}
$$

This is the single planting argument of [HR, Lemma 19]. We include the elementary estimates to allow phases arbitrarily close to one, beyond the numerical cutoff on $\mu_h$ in that lemma.

For $h=a$ or $a-1$ and $v\in I_j$, Stirling's formula gives

$$
\log\mu_h=h\left(\log v-\log h+1-\tfrac{h-1}{2}\log b\right)+O(\log h)
=(A(v)-h)\log v+O(\log\log v).
$$

Indeed $h=2\log_b v+O(\log\log v)$, so $\log h=\log(2\log_b v)+O(\log\log v/\log v)$. The expected counts are therefore at least $L^{r-o(1)}$ and $L^{1+r-o(1)}$, respectively.

For two independent uniform $h$-sets let $J$ be the size of their intersection. Expanding the second moment yields

$$
\frac{\mathrm{Var}(T_h)}{\mu_h^2}=\mathbb E\big[b^{\binom J2}-1\big]
\ \le\ L^{-2+o(1)}+O(1/\mu_h). \tag{7}
$$

For clarity, the following bounds verify the inequality.

* For $2\le i\le h/2$ use $\Pr(J=i)\le \binom hi(h/v)^i\le(h^2/v)^i$, by a union bound over subsets of the first set. The logarithm of $(h^2/v)^i b^{\binom i2}$ is convex in $i$. At $2$ the term is $L^{-2+o(1)}$ and at $h/2$ it is $\exp(-\Omega((\log L)^2))$. There are $O(\log L)$ terms.
* For $i=h-d>h/2$ the contribution is bounded by
  $$
  \frac{\binom hd\binom{v-h}d}{\mu_h}
     b^{-d(h+i-1)/2}
  \le \frac{(hv b^{-3h/4+1/2})^d}{\mu_h}.
  $$
  The base is $L^{-1/2+o(1)}$. Summing from $d=0$ costs $O(1/\mu_h)$.

Iterate (6) from $n$ to $n+D$. Taking $a-1$ steps of size $a$ costs $a-1$ colours. Taking $a$ steps of size $a-1$ costs $a$ colours. The accumulated errors from (7) satisfy (5), since $r<1$ and the number of steps is $O(\log L)$. No joint coupling of the two iterations is needed.

## 3. Charging the mass of arbitrary values

The difference in the two colour costs is exactly one. Rearrange (5) as

$$
d(k):=F_n(k)-F_{n+D}(k+a)
\ \le\ \min\big\{\eta_n,\ \epsilon_n-\Pr(X_n=k+1)\big\}. \tag{8}
$$

For bounded integer random variables the difference of the means is the sum of the differences of their distribution functions in reverse order. Thus

$$
m_{n+D}-a-m_n=\sum_{k\in\mathbb Z} d(k).
$$

Take a maximizing set $S$ for $M_{K_n}(n)$ in the support of $X_n$. At the indices $k\in S-1$ use the second bound of (8). Their sum is at most $K_n\epsilon_n-M_{K_n}(n)$. At all other indices we only need an upper bound on the sum of positive parts.

In the integer window $|k-m_n|\le W=4\sqrt{n\log n}$, the latter sum is at most $(2W+1)\eta_n=o(1)$. Below the window use $d(k)\le F_n(k)$ and (3). Above the window use $d(k)\le 1-F_{n+D}(k+a)$ and (3) at order $n+D$. Under ordinary vertex addition $0\le m_{n+D}-m_n\le D=o(W)$, so the upper tail is bounded by $2\exp(-2(W-D)^2/(n+D))$. Only $O(n)$ indices have nonzero difference because both variables are bounded in magnitude by $n+D$. The total tail cost is $o(1)$.

Finally $K_n\epsilon_n=o(1)$ since $c<r/2$. We obtain, uniformly in the band,

$$
m_{n+D}-m_n\le a-M_{K_n}(n)+o(1). \tag{9}
$$

## 4. Averaging the increment

Write $\ell=\lceil L_j\rceil$, $R=\lfloor R_j\rfloor$ and $B=R-D-\ell+1=\Theta(L)$. The sum of $m_{n+D}-m_n$ over $\ell\le n\le R-D$ equals the sum over the last $D$ positions of the band minus the sum over its first $D$ positions. Replacing $m$ by the relevant main term $f$ of (2) changes this sum by at most $2D\cdot o(L/\log^2 L)=o(B)$.

For $p\le p_*$, differentiation gives, uniformly for $x\in I_j$,

$$
f'(x)=\frac{1}{A(x)-1-u}-\frac{xA'(x)}{(A(x)-1-u)^2}
      =\frac1a+\frac{1-\phi(x)}{a^2}+O(a^{-3}).
$$

Thus $D f'(x)=a-\phi(x)+O(1/a)\ge a-s-o(1)$. For $p>p_*$ the band was chosen so that $f(x)=x/(a-1)$ and $D f'(x)=a$ exactly. The mean-value theorem bounds each $f(n+D)-f(n)$ from below accordingly. Comparing the resulting sum with (9) gives (4), since the excluded last $D$ terms contribute at most $D=o(B)$ to the sum of masses.

## 5. From phase bands to densities

Throughout this section $t$ lies in the range stated for $\Delta_t$. Define an interval $J$ and a function $w$ on it by

$$
\begin{array}{c|c|c}
 & J & w(y)\\ \hline
p\le p_* & (2c,t) & 1-y/t\\
p>p_* & (\max\{u,2c\},1) & 1 .
\end{array}
$$

In both cases $\int_J w(y)\,dy=\Delta_t$. On any band with $[r,s]\subset J$, the fraction of its integers in $G_t$ is at least $w(s)-o(1)$ by (4) and Markov's inequality. We first prove the bound for **every** sliding multiplicative interval

$$
\liminf_{X\to\infty}\sum_{\substack{X\le n<qX\\n\in G_t}}\frac1n
\ \ge\ \frac{\Delta_t}{u}. \tag{10}
$$

Partition $[0,1]$ into $m$ equal cells of length $h=1/m$ and retain those whose closures lie in $J$. First keep $m$ fixed. For any full band corresponding to a retained cell $[r,s)$, its contribution to the weighted sum is at least

$$
\frac{R_j-L_j+O(1)}{R_j}\big(w(s)-o(1)\big)
= (1-e^{-h/u})w(s)-o(1).
$$

The half-open convention costs at most one integer per band. The image of $[X,qX)$ under $A$ has length $1-u\log(1+1/(u\log X))$, which approaches one from below. Modulo one, the missing arc has length less than $h$ for large $X$. Discard the cells meeting that arc or its endpoints, at most three cells. Every remaining cell has a full lift into this image, irrespective of the starting phase. All errors are uniform for this fixed finite partition. Taking the lower limit in $X$, the discarded contribution to the lower bound is $O(h)$, since $w\le1$. Letting $m\to\infty$, the remaining sum tends to $\int_J w(y)\,dy/u$ by $(1-e^{-h/u})/h\to 1/u$ and Riemann summation. This proves (10).

For the logarithmic density, fix $\varepsilon>0$ and choose $X_0$ so that every interval in (10) with $X\ge X_0$ contributes at least $\Delta_t/u-\varepsilon$. Summing over the $\lfloor\log(N/X_0)/\log q\rfloor$ consecutive intervals starting at $X_0,qX_0,\ldots$ and dividing by $\log N$ gives a lower limit at least $\Delta_t-u\varepsilon$. Let $\varepsilon\downarrow0$.

For natural density we can keep the variation of the counting weight inside a cycle. Extend $w$ by zero off $J$ in $[0,1)$, then periodically. For any sequence $X\to\infty$ with $\phi(X)\to\alpha\in[0,1]$,
$$
\liminf\frac{|G_t\cap[X,qX)|}{X}
\ \ge\ \int_0^1 w(\alpha+y)e^{y/u}\frac{dy}{u}
\ \ge\ B_t. \tag{11}
$$
Indeed, in the coordinate $y=u\log(x/X)$ the phase before taking fractional parts is $A(X)+y+o(1)$ uniformly on this interval. Use the same fixed cells as for (10), discarding those touching the cut at $\alpha$ modulo one. A remaining cell lifted to $[a,a+h)$ in the limiting $y$ coordinate contributes, after division by $X$, at least
$(e^{(a+h)/u}-e^{a/u})w(s)-o(1)$, by the ratio of the actual band endpoints to $X$. Letting the mesh decrease proves the first inequality. For the second, each superlevel set of the shifted $w$ has the same length as before shifting. Its integral against the increasing weight is smallest if placed at the left endpoint of $[0,1]$. Integrate over superlevel heights to see that placing $J$ at the left, with $w$ in decreasing order, minimizes the integral. The resulting value is
$$
\int_0^{t-2c}\frac{t-2c-y}{t}\,e^{y/u}\frac{dy}{u}
\quad\text{or}\quad
\int_0^{\Delta_t} e^{y/u}\frac{dy}{u},
$$
respectively, giving the displayed $B_t$. Compactness gives the bound $B_t$ for the unrestricted lower limit as well.

Fix a positive integer $k$ and count backwards from $N$ in the disjoint intervals $[Nq^{-i},Nq^{1-i})$, $1\le i\le k$. Applying (11) and taking $N\to\infty$ first gives
$$
\liminf_{N\to\infty}\frac{|G_t\cap[1,N]|}{N}
\ \ge\ B_t\sum_{i=1}^{k}q^{-i}.
$$
Letting $k\to\infty$ yields $B_t/(q-1)$. This is positive for each admissible $t$, proving (1) by taking $t$ down to its lower endpoint. When $p=1/2$, $q=\sqrt2$, and applying (11) to $[N,qN)$ and $[qN,2N)$ gives the dyadic bound.

## 6. A consequence for Shannon entropy

Let $H(X_n)$ be the Shannon entropy in nats. Then

$$
\limsup_{n\to\infty}\frac{H(X_n)}{\log n}
\ \ge\ \begin{cases}1/8 & p\le p_*,\\ 1/2 & p>p_*.\end{cases}
$$

Indeed, outside the $K=\lfloor n^c\rfloor$ heaviest atoms every probability is at most $1/K$, so $H(X_n)\ge (1-M_K(n))\log K$. Use (1) with $c=1/4$ in the first case, and let $c\uparrow 1/2$ in the second. The second bound is an equality since (3) confines $1-o(1)$ of the mass to $n^{1/2+o(1)}$ integers. Splitting the entropy according to this window costs at most $\log 2$, and the exceptional part contributes $o(\log n)$ because the whole support has at most $n$ points.

## 7. Comparison with Chan at $p=1/2$

This section records a conditional deduction from the **written** endpoint estimates in [C], separate from the proof above. It is not a claim that [C] states this corollary or that the corollary has been verified in Lean.

Take any sequence along which $\phi(n)\to0$ or $\phi(n)\to1$. Fix $0<v<1/2-c$. In the notation of [C, VIII §§1–2, pp. 45–46], write $F_K$ for the truncated log sum at colour budget $K$ and $K_c$ for its zero. Here $F_K$ is a graph statistic, unrelated to the distribution functions in §2. By [C, VIII (1)], on an event $E$ of probability $1-o(1)$ we have $|X_n-K_c|\le n^v$. Include in $E$ the localization of the root with room for this shift inside the deterministic bracket, the uniform $o(n)$ bound on vertices covered by any matching of the chosen size of independent sets, and the bound of twice the mean on the number of such sets. These conditions are common to all budgets. The slope bound of [C, VIII §1 and IV §2] gives $|F_k|\le H=O(n^v\log^2 n)$ on $E\cap\{X_n=k\}$, with a deterministic $H$ uniform in $k$. Integers outside the bracket cannot occur on $E$.

The planted size is $a(n)-1$ when $\phi(n)\to0$ and $a(n)$ when $\phi(n)\to1$. In either case the expected count of independent sets of that size is $n^{1+o(1)}$ by §2. For each fixed $k$ in the bracket, the endpoint planting in [C, VIII §6, p. 58] increases $F_k$ weakly. Its increment truncated at one has conditional expectation at least $n^{-o(1)}$ on $E$, uniformly in $k$. The planted graph law differs from its original law by at most $n^{-1/2+o(1)}$ in total variation. Apply these inequalities to the increasing function $x\mapsto\min\{2H+1,\max(0,x+H)\}$. For $|F_k|\le H$ the change is at least the truncated increment. Elsewhere it is nonnegative. Hence

$$
n^{-o(1)}\Pr(E\cap\{X_n=k\})
\ \le\ (2H+1)n^{-1/2+o(1)}.
$$

For any deterministic set $S$ of size at most $K_n$, the common exceptional event is paid for just once, giving

$$
\Pr(X_n\in S)\le\Pr(E^c)+K_n n^{v-1/2+o(1)}=o(1).
$$

Thus those inputs imply $M_{K_n}(n)\to0$ on every such endpoint sequence. This implies $\liminf M_{K_n}(n)=0$ and, by §6, $\limsup H(X_n)/\log n=1/2$. For each $t>0$ there is also a fixed $\delta>0$ such that every sufficiently large $n$ with $\phi(n)<\delta$ belongs to $G_t$. Otherwise one could choose increasing counterexamples with $\phi(n)<1/j$ at step $j$. A fixed closed band inside $(0,\delta)$ therefore gives positive lower density and a positive fraction in each sufficiently large dyadic interval by the argument of §5. This deduction does not specify the width $\delta$.

## References

* [H] A. Heckel, [The chromatic number of dense random graphs](https://arxiv.org/abs/1603.04836), Random Structures & Algorithms 53 (2018), 140–182.
* [HR] A. Heckel and O. Riordan, [How does the chromatic number of a random graph vary?](https://arxiv.org/abs/2103.14014), Journal of the London Mathematical Society 108 (2023), 1769–1815. See Theorem 2, Lemmas 19, 22–23 and 25.
* [HHKK] W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer, [Anti-concentration of the chromatic number of a dense random graph](https://hexagonmath.org/2611.00582v1), Hexagon 2611.00582v1 (18 November 2026), Theorem 1.1 and §6. See the qualification in [P].
* [C] Chan Tin Ping, [The Zigzag Conjecture for the chromatic number of G(n,1/2)](https://hexagonmath.org/pdf/2612.04864v1), Hexagon 2612.04864v1 (20 December 2026), Theorem 1(B), IV §2 and VIII §§1, 2, 6. Used only in §7 and the discussion of prior work.
* [P] Plasma AI, [Problem 1156, current assessment](https://erdosproblems.ai/wiki/problems/graph_coloring/E1156) and [review of the written lower bound](https://erdosproblems.ai/wiki/problems/graph_coloring/E1156/claims/2026_12_15_chatgpt_chan) (22 December 2026). The automated review covers Theorem 1(B) and the two original applications. Its scope excludes the additional deduction in §7.
* [Formal statement of the two questions](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1156.lean).
