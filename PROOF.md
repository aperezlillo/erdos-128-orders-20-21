# Lower dimension thresholds for the odd unit-distance intervals

**aperezlillo · 31 December 2026 · Partial result on [Erdős #1085](https://erdosproblemaday.com/problem/1085)**

Write $E_d(n)$ for the minimum number of unordered pairs at distance other than one among $n$ distinct points in $\mathbb R^d$. Thus the maximum number of unit distances is $\binom n2-E_d(n)$. We improve the dimension thresholds in three previous notes. We cite them as

* [P, initial intervals](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/080fa7f799b1175244035c5e0b420d3363dfcc2d/PROOF.md)
* [Q, closing the gap](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/53e4931c7755e2304bf5337aa522d48296177271/PROOF.md)
* [R, six almost full bases](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/d59418974b958297b3cb400dcc80f74b0c9d3668/PROOF.md).

They rely on [Angaisb_, d665kx, cited here as A](https://github.com/Angais/erdos-lean/blob/f1356aa2a2509d75e9e70e586bbc0bf85c4fab8a/notes/1085/README.md).

**Theorem.** For odd $d$ at or above the indicated threshold, $E_d(n)=Ln-Cd+A_0$ in the following ranges.

| $L$ | $C$ | $A_0$ | $n$ | new threshold | previous threshold |
|---|---|---|---|---|---|
| 12 | 45 | 19 | $6d-2$ to $7d-3$ | 19 | 21 |
| 13 | 52 | 22 | $7d-3$ to $8d-4$ | 21 | 23 |
| 16 | 76 | 34 | $8d-4$ to $9d-5$ | 25 | 27 |
| 17 | 85 | 39 | $9d-5$ to $10d-6$ | 25 | 29 |
| 18 | 95 | 45 | $10d-5$ | 25 | 29 |
| 19 | 105 | 50 | $10d-4$ | 27 | 31 |
| 20 | 115 | 54 | $10d-4$ to $11d-7$ | 29 | 33 |
| 21 | 126 | 61 | $11d-7$ to $12d-10$ | 31 | 35 |
| 22 | 138 | 71 | $12d-9$ | 31 | 35 |
| 23 | 150 | 80 | $12d-8$ | 31 | 35 |

Also $E_d(6d-3)=27d-16$ from odd dimension 19 and $E_d(12d-7)=126d-80$ from odd dimension 31. Thus for **every odd $d\ge31$** the full interval $6d-3\le n\le12d-7$ is covered. The question beyond these intervals remains open.

The new work concerns only the transfer from spherical to unrestricted point sets. In §§1–3 we prove that in each newly included dimension and for the corresponding $L$, every set with maximum exceptional degree at most $L-1$ that is not contained in a sphere of radius $1/\sqrt2$ satisfies
$$
 Ln-e < S_0=Cd-A_0,
$$
where $e$ counts exceptional pairs. The argument includes a short finite integer check. We already know the constructions and the spherical bounds from [P–R].

## 1. Refining the estimate for heavy rows

Use the notation of [P, §§9–10]. Let $M_{ij}=1-\|x_i-x_j\|^2$. The rank $r$ is at most $R=d+2$, each row has at most $L$ nonzero entries, and any three or fewer columns are independent by [A, §3]. Each index has weight $w_i=L-1-\deg(i)$ with $\deg(i)$ the exceptional degree. Thus its row has $L-w_i$ nonzero entries. Choose a row basis $B$ greedily in decreasing order of weight and put $D=\sum_i w_i$, $W=\sum_{i\in B} w_i$. In particular $2(Ln-e)=(L+1)n+D$. Let $p$ count columns of support one on $B$, and let $z$ sum the excess of each column support over two, taking zero for smaller sizes. For a putative counterexample with score at least $S_0$, [P, (4)–(5)] gives
$$
\begin{aligned}
 W+(L+1)z&\le H=\left\lfloor\frac{(L+1)(L^2-L-1)R-(4L-6)S_0}{L-3}\right\rfloor,\\
 (2L-3)n+(L-2)W+(L-3)z&\le(L^2-L-1)R.
\end{aligned} \tag{1}
$$

For a nonempty weight threshold set $I=\{i:w_i\ge t\}$, $1\le t\le L-1$, put $s=|I|$ and $b=\operatorname{rank}M[I,:]=|I\cap B|$. The principal submatrix $M[I,I]$ has rank at least $b-1$. Indeed if $y$ in its kernel has coordinate sum zero, extend $y$ by zero. Then $0=y^TMy=2\|\sum_i y_ix_i\|^2$, so $My$ is constant and vanishes on $I$, hence everywhere. Imposing this one sum condition costs at most one dimension of the kernel.

Choose $b$ spanning columns on these rows, at least $b-1$ indexed in $I$. Each of these has at most $L-t$ nonzeros. Any outside column has at most $L-1$, since its diagonal is outside $I$. Thus the number $Z$ of retained entries satisfies
$$
 Z\le(L-1)b-(t-1)(b-1).
$$
All row relations are preserved. Let $p_1,p_2$ count rows with one and two entries in this restriction. Each support of size two uses a position without a singleton by independence of triples, so $p_2\le(L-1)(b-p_1)$. Now $Z\ge2s-p_1$ and $Z\ge3s-2p_1-p_2$. Taking $L-3$ times the first inequality plus the second gives
$$
 (2L-3)s\le (L-1)^2 b-(L-2)(t-1)(b-1).
$$
Sum over nonempty thresholds. The sum of $(t-1)(b-1)$ is the sum of $\binom{w_i}2$ on the basis except for one maximum-weight entry. Those remaining weights have sum at least $x=\max(0,W-L+1)$. Pad by zeros to $R-1$ entries. Balancing integers minimizes the sum, so for $x=q(R-1)+h$, $0\le h<R-1$,
$$
 D\le D_*=\left\lfloor\frac{(L-1)^2W-(L-2)((R-1)\binom q2+hq)}{2L-3}\right\rfloor. \tag{2}
$$

A second filter uses $Lr-W=2n-p+z$. At each of the $p$ singleton positions, at most $r-p$ columns of support two can occur. Indeed the partner cannot have a singleton, and a repeated pair together with the singleton would give three dependent columns. Columns with at least three entries contribute at most $3z$ entries in total. Counting the entries at the singleton positions therefore gives $Lp-W\le p+p(r-p)+3z$. In particular
$$
 p\ge p_0=\max(0,2n-LR+W+z),\qquad p(p+L-1-R)\le W+3z. \tag{3}
$$
This last inequality holds with $p_0$ too, by convexity and the value zero at zero.

## 2. Component counts

Form $K=M[B,B]$, invertible by symmetry and the basis property. Join distinct indices of nonzero entries of $K$. A connected component of size $c$ has at least $3c-2$ internal entries counting the diagonal. Thus $m=(c-2)_+$ is at most its contribution to $z$ from the basis columns of that component. In particular $\sum m\le z$. A component of total weight $w$ touches at most
$$
 (L-3)c+2-w\le 2(L-2)+(L-3)m-w
$$
exterior columns, i.e. columns outside the basis with an entry in this component.

Consider exterior columns $v$ supported on at most two basis positions. There are at least $n-r-z$ such columns. As in [P, §10], $T_v=\operatorname{supp}(K^{-1}M[B,v])$ indexes the basis rows used to express row $v$. It has size $u\ge3$ by independence in triples, and is contained in the union of at most two components touched by the column. Let $h_i$ count entries of basis row $i$ in columns whose support on $B$ is at least three. Then
$$
 \sum_{i\in T_v}(w_i+h_i)\ \ge\ (u-1)L-3\binom u2. \tag{4}
$$
To see this count the $Lu-\sum_{i\in T_v}(w_i+h_i)$ entries on these rows in columns of support at most two. A column with just one entry on these rows forces a nonzero in row $v$. For any pair in $T_v$ at most two columns have that exact support. If two occur, their two-entry vectors are independent, so at most one of the two columns can vanish in row $v$. Thus the four entries cost at least one of the at most $L$ nonzeros of row $v$, leaving at most three extra entries per pair. A single such column costs at most two extra entries. This proves (4).

Sort the positive $m$ values in decreasing order. Discard any prefix of this list by omitting from the sum of (4) all $v$ touching any of its components, without changing the matrix or basis. With $z'=z-\sum_{\rm prefix}m$, the remaining components have at most $B'=3z'$ entries in columns of support at least three on $B$. Indeed the omitted components spent at least the subtracted excess on their own internal basis columns, which are zero on remaining components. At least
$$
 V=\max\{0,n-R-z-\sum_{\rm prefix}[2(L-2)+(L-3)m]\}
$$
indices remain. Let $m_1,m_2$ be the two largest remaining excesses, filling missing entries with zero. Then $u\le a=4+m_1+m_2$, and the right side of (4) can be replaced by $F=\max(0,\min(2L-9,(a-1)L-3\binom a2))$ by concavity and nonnegative weights.

For each remaining component let $h$ denote the sum of its $h_i$. The contribution to the sum of the left sides in (4) is at most
$$
 (w+h)(2(L-2)+(L-3)m-w)
 \le 2(L-2)(w+h)+\tfrac14((L-3)m+h)^2
$$
by completing the square. Use $\sum h\le B'$ and $\sum mh\le m_1 B'$. Consequently, for **every** prefix, including the empty one,
$$
 VF\le 2(L-2)(W+B')+
 \left\lfloor\frac{(L-3)^2\sum_{\rm remaining}m^2+2(L-3)m_1 B'+(B')^2}{4}\right\rfloor. \tag{5}
$$

## 3. Integer verification and conclusion

For each of the 17 new pairs $(L,d)$, [check.py](check.py) tries $0\le z\le H/(L+1)$ and $0\le W\le\min(R(L-1),H-(L+1)z)$. Use $n\ge N_W=\lceil(2S_0-D_*)/(L+1)\rceil$ in (1) and (3), dropping impossible pairs and those with $p_0>R$. For each surviving $z$ use the smallest surviving $N_W$ and largest surviving $W$ separately to weaken (5). Every possible list of positive excesses occurs among the integer partitions of totals $0$ through $z$ with $\sum(m+2)\le R$. For each list compute the maximum of left minus right in (5) over all prefixes. The smallest such maximum for each $(L,d)$ is positive, as recorded in [expected.txt](expected.txt). This excludes every nonspherical counterexample under the degree bound.

For general sets delete points of exceptional degree at least $L$ without decreasing the score. The result either satisfies the strict bound just proved or lies on the specified sphere where the corresponding bound follows from [P–R]. The constructions in those notes give equality at the listed sizes. For $6d-3$ use [P, §3] with [A, Theorem 4] valid at $6d-4$ for $d=19$ and the strict nonspherical estimate at slope twelve. For $12d-7$ use [R, §§5–6]. The same restoration argument works since $(12d-9-25)/2>23$ also at $d=31,33$. This proves the theorem. $\square$

The proof, integer check and adversarial reviews are by OpenAI Codex under user direction. No formal certification, human verification or priority is claimed.
