# Exact unit distances through 13d − 11 points in odd dimensions

**aperezlillo · 31 December 2026 · Partial result on [Erdős #1085](https://erdosproblemaday.com/problem/1085)**

Let $E_d(n)$ be the minimum number of unordered pairs at distance different from one among $n$ distinct points in $\mathbb R^d$, so the maximum number of unit distances is $\binom n2-E_d(n)$. Short distances are allowed.

**Theorem.** For odd $d\ge33$,
$$
 E_d(n)=24n-162d+88,\qquad 12d-8\le n\le13d-11.
$$
This holds on the sphere of radius $1/\sqrt2$ for all odd $d\ge3$. The interval overlaps our previous exact results in its first two sizes and adds $d-4$ sizes for each odd $d\ge33$. Together the results cover $6d-3\le n\le13d-11$ in these dimensions. We also obtain

* $E_{25}(246)=85\cdot25-26$,
* $E_{29}(n)=21n-126\cdot29+61$ for $312\le n\le338$,
* $E_{29}(339)=126\cdot29-127$.

This does not determine the maximum for general $n,d$. We use earlier notes

* [P, initial intervals](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/080fa7f799b1175244035c5e0b420d3363dfcc2d/PROOF.md)
* [Q, closing the gap](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/53e4931c7755e2304bf5337aa522d48296177271/PROOF.md)
* [R, six almost full bases](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/d59418974b958297b3cb400dcc80f74b0c9d3668/PROOF.md)
* [D, lower dimension thresholds](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/eaae4f624e42c00cafe1e2cae1be361d32602194/PROOF.md).

They build on [Angaisb_, d665kx](https://github.com/Angais/erdos-lean/blob/f1356aa2a2509d75e9e70e586bbc0bf85c4fab8a/notes/1085/README.md).

## 1. Spherical upper bound on the number of unit distances

After centering the sphere, exceptional pairs (distance different from one) are exactly nonorthogonal pairs. Write $e$ for their number. For a point missing its antipode, add that antipode if it has at most 23 exceptional neighbors, and delete the original point otherwise. This does not decrease $24n-e$ and terminates with antipodal pairs only. On the resulting $b$ distinct lines through zero, let $a$ count nonorthogonal pairs of lines. The score is $47b-4a$.

Deleting a line with at least twelve nonorthogonal neighbors strictly increases this expression. Once all degrees are at most eleven, the [size proposition](SIZE.md), including a computer-assisted case in dimension three, gives $b\le6d-3$. Write $j=6d-b$. For $j=3$, [R, §4, (3)] gives $a\ge30d-13$ and hence score at most $162d-89$. For $j=4$, [Q, §§1–3] gives $a\ge30d-25$, hence score at most $162d-88$. For $j\ge5$, [P, (3)] gives $a\ge30d-10j+14$, hence score at most $162d-56-7j$. This proves $e\ge24n-162d+88$.

For attainment take fourteen lines in a three-space, the thirteen nonzero directions of $\{-1,0,1\}^3$ and $(2,1,1)$. Take both orientations scaled to radius $1/\sqrt2$. Among the fourteen lines there are 26 perpendicular pairs, so this block contributes $14+4(91-26)=274$ exceptions. In each of $(d-3)/2$ orthogonal planes complementary to this block take six disjoint quarter-turn orbits on the same sphere. These 24 points contribute $\binom{24}2-24=252$ exceptions per plane. This gives $12d-8$ points and $126d-104$ exceptions. Add up to two points per plane from a fresh orbit, perpendicular to each other when both are used. Each costs exactly 24 exceptions because its perpendiculars within that plane belong to its own orbit. This supplies every required size.

## 2. Transfer to unrestricted point sets

For slopes $L=19,21,22,24$ delete points of exceptional degree at least $L$ until none remains. This cannot decrease $Ln-e$. For spherical remainders we have the needed bounds from [P, §9], [Q, §§4–5] and §1 above, with constructions in those same sections. For nonspherical remainders we show $Ln-e<S=Cd-A$ in the following cases.

| $L$ | $C$ | $A$ | odd $d$ tested |
|---|---|---|---|
| 19 | 105 | 50 | 25 |
| 21 | 126 | 61 | 29 |
| 22 | 138 | 71 | 29 |
| 24 | 162 | 88 | 33 to 43 |

For $L=24,d\ge45$ the basic bound $13775(d+2)/90<162d-88$ of [P, §§9–10] suffices.

Suppose $Ln-e\ge S$. We use exactly the setup and filters (1)–(3) of [D, §1]. The symmetric matrix $M_{ij}=1-\|x_i-x_j\|^2$ has rank $r\le R=d+2$ and every three or fewer columns independent. A row has $L-w_i$ nonzeros. Take a greedy row basis $B$ of largest weights first, with total weight $W$. Write $z$ for the sum of positive excesses over two of column supports on $B$. The filters in [D] supply upper bounds on $W+(L+1)z$ and $W$ and a lower bound on $n$. We next give a different component count.

As in [D, §2], join distinct basis positions with nonzero entry in $K=M[B,B]$, which is invertible. Let $g_i$ be the degree there and let
$$
 z_0=\sum_{i\in B}(g_i-1)_+ .
$$
This is exactly the part of $z$ spent by basis columns. A component of size $c$ spends at least $m=(c-2)_+$ by the spanning tree bound. Call exterior columns (indices outside $B$) ordinary if their support on $B$ is at most two. Let $h_i$ count entries of row $i$ in the other exterior columns, so $\sum h_i\le3(z-z_0)$. Put
$$
 a=L-2,\qquad t_i=w_i+(g_i-1)_++h_i .
$$
Here $a$ is local notation unrelated to §1. We get $\sum t_i\le W+3z-2\sum m$. Row $i$ has exactly $a-t_i+\mathbf1_{g_i=0}$ entries in ordinary columns, by removing its diagonal and the $g_i$ neighbors.

For each ordinary column $v$ let $T_v$ be the support of $K^{-1}M[B,v]$. These are the rows used to express row $v$ in the basis. As in [D], $u=|T_v|$ is at least three, and at most $4+m_1+m_2$ where $m_1,m_2$ are the two largest component excesses, padding with zeros. We claim
$$
 \sum_{i\in T_v}t_i\ge
 \max\left\{(u-1)a-1-3\binom u2,\ (u-2)a-2-2\binom u2\right\}. \tag{1}
$$
Indeed, the ordinary columns contain at least $ua-\sum_{i\in T_v}t_i$ entries on those rows. At most $a+1$ ordinary columns have a nonzero in row $v$, as that row uses at least one entry on $B$ by symmetry. A column touching just one of these rows has a nonzero in row $v$. For a given pair of rows at most two ordinary columns have that pair as support by triple independence. If there are two, at most one vanishes in row $v$, by independence of the two restricted columns. Thus after charging one entry per nonzero of row $v$, each pair adds at most three more entries, proving the first bound. Alternatively charge two entries per nonzero and at most two more per pair for the vanishing columns. This proves the second.

Let $F$ be the minimum of the right side of (1) over that integer range of $u$. The computation checks $F>0$. For a component let $t$ sum the $t_i$ on it and set $y=\min(t,F)$. Each ordinary column touches components whose $y$ sum to at least $F$, since $T_v$ lies in their union. A component touches at most $a(2+m)-t$ ordinary columns, by the row counts above (for an isolated vertex use $a+1\le 2a$). Its contribution is therefore at most
$$
 y(a(2+m)-t)\le 2at+y(am-y).
$$
There are at least $n-R-z$ ordinary columns. Maximizing the last quadratic on integers $0\le y\le F$ gives
$$
 (n-R-z)F\le 2a(W+3z-2\sum m)+
 \sum_m b_m(am-b_m),\qquad b_m=\min(F,\lfloor am/2\rfloor). \tag{2}
$$

## 3. Finite checks

[check.py](check.py) uses the bounds of [D, §1], exactly as described in [D, §3], retaining the smallest surviving lower bound on $n$ and the largest surviving $W$ separately for each $z$. It tries the integer partitions of every total through $z$, discarding lists with $\sum_{m>0}(m+2)>R$. These include every possible list of positive component excesses. The difference of the left and right sides of (2) is strictly positive in every case, a contradiction. See [expected.txt](expected.txt) for the least margins. Together with [ortho16.py](ortho16.py) as described in the [size proposition](SIZE.md), this finishes the computations. $\square$

The proof, code, tests and adversarial reviews are by OpenAI Codex under user direction. No formal certification, human verification or priority is claimed.
