# The best finite cuts of the 410-site penny packing

**aperezlillo · 31 December 2026 · partial result on Erdős #1066**

Let $g(n)$ be the minimum independence number of a contact graph of $n$ points in the plane separated by at least one, with edges at distance one. Put $\lambda=\lim g(n)/n$, $\rho=64/205$ and
$$
K=\frac{2}{205}\sqrt{\frac{112\cdot120}{410}}=0.05585780178\ldots.
$$

We use Adrián Castro Puertas's [410-site packing](https://github.com/acastro98/research/blob/df3f942090d604492b25c6c21803ce98794f61ca/mathematics/combinatorics/penny-graphs-410/v1/main.tex), including its geometry, local maxima and marked interiors. The assignment argument is due to [Tom de Groot](https://hexagonmath.org/2612.02197v1). We optimize cuts through individual blocks. A **patch** consists of any finite nonempty set of their blocks in this infinite packing, taking all their interiors and exactly the shared sites with both incident blocks present. The blocks here are the individual $X,Y,G,C,B,L$ and their half-turns. They need not be taken in whole cells or form a connected set.

## Results

1. The smallest patch satisfying $\alpha/N<69/221$ has **6,402,338 points** and independence number **1,998,920**. The first strict square of full cells in Castro Puertas's paper has 7,921,054 points. The comparison ratio is de Groot's earlier upper bound.
2. Every patch satisfies $\alpha\ge\rho N+K\sqrt N-O(1)$, with the coefficient sharp along a sequence. For arbitrary $n$,
   $$
   g(n)\le \rho n+K\sqrt n+7/4.
   $$
   The last bound allows a bounded amount of padding. The earlier square sequence gives coefficient $4\rho/\sqrt{410}=0.06167287\ldots$ on its own orders.
3. [A separate argument](LIMIT.md) gives a finite approximation to $\lambda$ with a certified error and $g(n)=\lambda n+O(\sqrt n)$.

These results do not lower $\rho$ as an upper bound on the limit. The two optimality statements concern the patch class just defined.

## The graph of blocks

Write $P$ for a block of type $X,Y$ or their turns and $Q$ for one of type $G,C$ or their turns. In the following descriptions a link means one shared site. The data are Tables 1–4 and Lemma 2 of Castro Puertas. Every retained block contributes its own number of marked interiors to $\alpha$, exactly. Indeed, the marks remain independent and are never deleted. For the upper bound, assign each selected shared site to one of its two blocks whose designated interior is absent. Those two interiors touch, so this is always possible. The assigned set in each block is independent after the artificial edges to the designated interiors are included. The local maxima equal the numbers of marks.

| Block | Interiors | Marks |
|---|---:|---:|
| $P$ | 30 | 10 |
| $Q$ | 37 | 12 |
| $B,L$ or their turns | 31 | 10 |

Index the cells by $(i,j)$, for translations $iU+jV$. For each fixed $i$, the vertical levels in increasing order are
$$
(G',C')_j,\ (X',Y')_j,\ (X,Y)_j,\ (G,C)_j,\ (G',C')_{j+1},\ldots.
$$
Each pair has a rung. Between each two consecutive levels the two links form a perfect matching. Thus at fixed $i$ there are two disjoint vertical paths when rungs are ignored, both with repeating word $QQPP$ up to phase.

For each fixed $P$ level, the rungs and horizontal connections form one doubly infinite path along $i$. A horizontal connection joins $X_i$ to $Y_{i+1}$ via $B_i,L_i$, or $X'_i$ to $Y'_{i-1}$ via the primed pair. Contract these two intermediate blocks out of the path for counting. These descriptions list all links, directly from Table 3. In particular any one vertical path and any one horizontal path have at most one $P$ in common.

## Exact bookkeeping

Let $p,q$ count retained $P,Q$ blocks. Let $T$ count nonempty runs of retained vertices along the vertical paths, and $R$ runs along the horizontal paths on the retained $P$ vertices, counting a connection only if both intermediate blocks are retained. Write $a,b$ for the numbers of $P,Q$ vertices missing their rung partners. Call a pair of intermediate blocks complete if both and their two endpoints are present. First omit every intermediate block outside complete pairs. These omissions change none of $p,q,T,R,a,b$.

The vertical link count is $p+q-T$. The rung counts are $(p-a)/2$ and $(q-b)/2$. There are $p-R-(p-a)/2$ complete pairs. Each adds 65 sites including three links, and 20 marks. Moreover
$$
p\le TR,\qquad z:=p+2T-q\ge0.
$$
The first follows by intersecting runs. For the second, a segment of the repeating word has at most two more $Q$ than $P$. Equality in a segment requires the whole word $QQ(PPQQ)^j$ for some $j\ge0$, with an even number of $P$.

Summing gives
$$
N=\tfrac{205}2p+76T-65R+32a-\tfrac12 b-\tfrac{77}2 z,\qquad
\alpha=20p+12q+10a-20R.
$$
Put $D=205\alpha-64N$ and $F=69N-221\alpha$. Then
$$
D=56T+60R+2a+32b+4z,\qquad
2F=p-120T-130R-4a-69b-9z,\tag{1}
$$
$$
N=205F+12376T+13260R+442a+7072b+884z.\tag{2}
$$
Each omitted part of a connection, when restored, adds $s\in\{1,2\}$ intermediate blocks and at most $s$ links. Thus it adds at most $32s$ sites and exactly $10s$ marks. It decreases $F$ by at least $2s$ and increases $D$ by at least $2s$. In particular the smallest positive-$F$ patch has no such parts.

## The first strict improvement

For $F\ge1$, (1) requires
$$
TR\ge120T+130R+2.
$$
So $T>130$ and $R\ge\lceil(120T+2)/(T-130)\rceil$. By (2) we only need pairs with $12376T+13260R+205\le6,402,338$. The following exhaustive integer loop gives just $(259,241)$ and $(258,242)$.

```python
for t in range(131, 6402338 // 12376 + 1):
    r = (120*t + 2 + t-131) // (t-130)
    while 12376*t + 13260*r + 205 <= 6402338:
        print(t, r)
        r += 1
```

For $(259,241)$, $p\ge62412$ and $TR=62419$. At least $259-7=252$ vertical runs would have to contain exactly 241 retained $P$ vertices each. Every such run has positive contribution to $z$ by parity, impossible by (1).

For $(258,242)$, a strict improvement on the asserted size would require $F=1$ and $a=b=z=0$ by (2). Here $p=62422$. Complete rungs imply both vertical paths in each column have identical occupancy level by level. Since $z=0$, each of their paired runs contains an even number of $P$ vertices. Hence $4\mid p$, a contradiction.

## Constructions

For positive integers $c,r,m$ with $c+r-1\le m\le cr$, choose $c$ nonincreasing positive column heights $h_i$ with $h_1=r$ and sum $m$. Starting at a common $QQ$ level, keep both vertical paths in column $i$ for the word $QQ(PPQQ)^{h_i}$. Keep precisely the complete horizontal connections between consecutive retained $P$ pairs in the same level. Then
$$
T=2c,\quad R=2r,\quad p=4m,\quad a=b=z=0.
$$
In fact every occupied $P$ level is an initial interval of columns, and the two members of each pair are joined. Thus
$$
N=410m+152c-130r,\qquad \alpha=128m+48c-40r,\qquad D=112c+120r.\tag{3}
$$
Take $c=129$, $r=121$, $m=15606$ by lowering just the last height to 118. This gives the claimed values with $F=2$.

## Sharp boundary coefficient and padding

For any patch, even with $s$ intermediate blocks in incomplete connections, (1) and the restoration estimates show
$$
N\le\tfrac{205}2 TR+76T+32(a+s)\le
\frac{205}{8\cdot56\cdot60}D^2+16D.
$$
Here $D\ge56T+60R+2(a+s)$, and we used the arithmetic-geometric mean inequality. Solving this quadratic gives $D/205\ge K\sqrt N-O(1)$.

For $m\ge1$ put $c=\min(m,\lceil\sqrt{15m/14}\rceil)$, $r=\lceil m/c\rceil$. These choices satisfy $r\le c$ and $c+r-1\le m\le cr$ (use $(c-1)(m-c)\ge0$). Hence $N_m\ge410m$, and
$$
D\le2\sqrt{112\cdot120m}+232.
$$
For $m\ge2$ use $c\ge\sqrt{15m/14}$ to bound $r$, and $m=1$ is direct. This proves sharpness.

### A uniform bound by varying cuts at fixed width

For $n\ge994$ put $x=\sqrt{15n/(14\cdot410)}$, so $205K\sqrt n=224x$. Take the nearest integer $c$ to $x$ (round a tie upwards). Now vary $m\ge c$ at this fixed width, with $r=\lceil m/c\rceil$. As above $c+r-1\le m\le cr$. The initial order in (3) is $562c-130\le n$. Indeed $c\ge2$, for $c=2$ use $n\ge994$ and for $c\ge3$ use $n\ge (14\cdot410/15)(c-1/2)^2$. The orders increase with gaps either 280 or 410. Choose the largest $m$ with $N\le n$.

Then $r\le c+1$. Otherwise $m\ge c(c+1)+1$ gives
$$
 N\ge410c^2+432c+150>(14\cdot410/15)(c+1/2)^2\ge n .
$$
Thus $m\le(n+86)/410$ by (3). Using $r\le m/c+1-1/c$ gives
$$
 D-224x\le \frac{112(c-x)^2}{c}+120+\frac{120(86/410-1)}c<120 .
$$
For $432\le n<994$ instead take width one, using $m=1$ for $n<712$ and $m=2$ otherwise. These orders are 432 and 712 with $D=232,352$ respectively. In these two intervals we only need $D-224x<120$. Defining $x$ as above, this follows by evaluating at 432 and 712 respectively, since $x$ is increasing.

Set $u=n-N$. On each of the $2r$ occupied horizontal levels the retained $P$ blocks form one interval with two free ends. At each end add zero, one or both consecutive intermediate blocks outwards, without including the next $P$ block. These extensions are disjoint, and each new block adds 31 interiors and one link, hence 32 sites and ten marks. Take $\lfloor u/32\rfloor$ such blocks. This is possible since $u\le409$, and $8r\ge16$ for $r\ge2$. For $r=1$ we have $u\le279$ because the next gap is 280, so at most eight suffice. This adds at most 24 to $D$.

Fill the remaining $0\le v\le31$ sites in distant groups using the [Chung–Graham–Pach construction described by Pach and Tóth](https://math.nyu.edu/~pach/publications/coincikk.pdf). It gives $g(v)\le\lceil6v/19\rceil$ using groups of 19, triangles and at most one final singleton or pair. Thus
$$
 205g(n)-64n-205K\sqrt n\le120+24+
 \max_{0\le v\le31}(205\lceil6v/19\rceil-64v)=350<205\cdot7/4 .
$$
For $0\le n<432$ use the same classical bound directly. Then $205g(n)-64n-205K\sqrt n\le(14n+3690)/19-205K\sqrt n$, a convex function below $205\cdot7/4$ at both 0 and 432. This proves the claimed all-order estimate. $\square$

The mathematical work, code, tests and adversarial reviews are by OpenAI Codex under user direction. No formal certification, human verification or priority is claimed.
