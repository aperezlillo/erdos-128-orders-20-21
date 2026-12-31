# A shorter six-colour threshold for Erdős problem 1011

**Priority correction · 31 December 2026.** The range 204–371 was already covered by [Bennet Luis Koch, Theorem 1, 12 December](https://zenodo.org/records/25136618/files/Koch-1011.pdf), which gives the formula from order 170. See also [the 27 December revision](https://zenodo.org/records/25685165/files/Koch-1011.pdf) and [the comparison by Davis and Codex](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/erdos-1011/PRIOR.md). We missed this in our initial comparison to the bound 372. The separate contribution here is a reproducible argument that forces up to seven witnesses from disjoint colouring clauses into a maximum matching, resulting in a correction at most 60 in the 13-deletion case. We make no priority claim for the method. The proof still uses the earlier Davis–Codex computation for 12 deletions. Thanks to the [external review](https://erdosproblemaday.com/submission/wpjz1g) for identifying the overlap.

**aperezlillo · 29 December 2026 · Computer-assisted partial result**

Write $T(x)=\lfloor x^2/4\rfloor$ and let $M_6(n)$ be the largest size of a simple triangle-free graph of order $n$ and chromatic number at least six.

**Theorem.** For every integer $n\ge204$,

$$M_6(n)=T(n-12)-36=T(n)-6n,\qquad f_6(n)=T(n)-6n+1.$$

Here $f_6$ uses the edge threshold convention in [Erdős #1011](https://erdosproblemaday.com/problem/1011). This note gives an alternative proof in the indicated range. The cutoff is sufficient. There is no claim of optimality or of a solution for general chromatic number.

## 1. Inputs and reduction

Use the following prior results from [Cinna Davis and OpenAI Codex, general proof](https://itsdavis.com/solved-conjectures/results/erdos-1011/proof/) and [six-colour correction](https://itsdavis.com/solved-conjectures/results/erdos-1011/constant/). They are external inputs, including their finite arguments. See [the underlying files](https://github.com/1337isnot1337/solved-conjectures/tree/637f47213c851b3f60b991c45fe7f9d400f49edd/results/erdos-1011).

* The construction in Section 1 of the correction note attains $T(n-12)-36$ for $n\ge54$.
* A triangle-free graph needing at least six colours needs at least 12 vertex deletions to become bipartite (general proof, Section 5).
* Among graphs attaining $M_6(n)$ choose a partition $S,P,Q$ with $P,Q$ independent that first minimizes $s=|S|$, then minimizes $e(S,P\cup Q)$. If $s=12$, the correction $c=e(G)-|P||Q|$ is at most $-36$. This is precisely the $s=12$ argument of Sections 2–5 of the correction note, including the classification it cites. The assumption $n\ge372$ is used for the **other** values of $s$ there. The support calculation for $s=12$ does not require the two sides to be balanced or to have particular sizes. Supplying an empty type if necessary does not affect the correction.

Keep this choice of $G,S,P,Q$. Let $F=G[S]$. Since $P,Q$ are independent, $\chi(F)\ge4$. For an independent $I\subseteq S$, replacing its neighbours in $P$ by $I$ gives another independent set disjoint from $Q$. Minimality of $s$ implies $|N_P(I)|\ge|I|$ and similarly $|N_Q(I)|\ge|I|$.

For $v\in P\cup Q$ write $I_v=N(v)\cap S$, an independent set in $F$. All cross edges between disjoint labels are present by maximality, and intersecting labels forbid a cross edge. Nonempty labels on the same side are distinct. Indeed, duplicates are twins. Replace one duplicate in $P$ by a vertex joined precisely to $Q$. Deleting the twin does not decrease chromatic number. Its replacement keeps the graph triangle-free and recovers at least the lost edges by $|N_Q(I_v)|\ge |I_v|$. This contradicts either maximality or the tie-break on incidences. These are the exchange and support reductions of Davis and Codex.

For **each** proper four-colouring of $F$, each side has a label meeting all four colour classes. Otherwise colour one side using missing colours and the other with a fifth colour. Call the family of all independent sets meeting all four classes of one such colouring a clause. Each side must hit every clause. This necessary condition is also from the correction note.

## 2. A score bound for any partial choice of labels

Take any maximum matching between $S$ and $P$ and denote its endpoints on the latter side by $P_0$. Every independent $I\subseteq S$ matches into $P$ by the exchange bound and Hall's theorem. In fact it matches into $P_0$. To see this, augment a matching of $I$ into $P$ to a maximum one without losing any matched vertex. In its symmetric difference with the original maximum matching, any endpoint in $P$ outside $P_0$ lies on an even alternating path to a vertex in $P_0$ (an odd path would augment one of the maximum matchings). Switching these paths preserves every matched vertex in $S$ and gives the assertion.

Fix **any** $Y\subseteq Q$ and define
$$
D=e(F)+\sum_{q\in Y}|I_q|,\qquad
w(I)=|I|-|\{q\in Y:I\cap I_q\ne\varnothing\}|.
$$
Then
$$
c\le D+\sum_{p\in P_0}w(I_p). \tag{1}
$$

For $q\in Q\setminus Y$, match $I_q$ into $P_0$ to charge $|I_q|$ distinct missing edges there. For $p\in P\setminus P_0$ charge $|I_p|$ missing edges to $Q$ by exchange. Finally use every forced missing edge in $P_0\times Y$. These three sets of charges are disjoint. Subtracting them from the product of the part sizes and adding the incidences proves (1). Its empty-$Y$ case is the previous matching bound. Varying $Y$ lets us exploit clauses while retaining a bound with at most $s$ scores.

## 3. Large deletions

Write $\alpha=\alpha(F)$. Deleting a maximum independent set of $F$ from $G$ leaves a triangle-free graph requiring at least five colours, with a bipartizing deletion of size $s-\alpha$. Any such graph requires at least six deletions. Otherwise the subgraph induced by the at most five deleted vertices needs at least three colours, hence must be a five-cycle on exactly five vertices. Three-colour the cycle. Every independent neighbourhood on one side has at most two vertices on the cycle, so use missing colours on that side and a fourth colour on the other. This gives a contradiction.

Thus $s-\alpha\ge6$. Each degree in $F$ is at most $\alpha$, and the complement $B$ of a maximum independent set meets every edge. The graph $F[B]$ needs at least three colours, hence contains an odd cycle of length at least five. Thus
$$e(F)=\sum_{v\in B}\deg_F(v)-e(F[B])\le(s-\alpha)\alpha-5.$$
Applying (1) with $Y$ empty gives
$$
e(G)\le T(n-s)+e(F)+s\alpha
\le T(n-s)+s^2-(s-\alpha)^2-5\le T(n-s)+s^2-41.
$$
For $14\le s\le n/5$ the last expression is nonincreasing in $s$, by taking the floor of a nonincreasing quadratic. At $s=14$ this suffices since $T(n-12)-T(n-14)=n-13\ge191=14^2-5$.

For $s\ge n/5$, the disjoint independent open neighbourhoods at opposite ends of each edge have total size at most $n-s$. Summing degree sums over edges gives $4e(G)^2/n\le(n-s)e(G)$ by Cauchy–Schwarz. Thus $e(G)\le n^2/5\le T(n)-6n$ for $n\ge204$.

## 4. Thirteen deletions

We prove $c\le60$ with the finite check below. This suffices since
$$T(n-12)-T(n-13)=\lfloor(n-12)/2\rfloor\ge96=36+60.$$

Fix $F$ on 13 vertices and a partial choice $Y$ of nonempty labels on $Q$. Compute (1) over all nonempty independent sets of $F$. We use either of two upper bounds for the sum in (1).

1. For each positive integer $j\le13$ count the sets of score at least $j$ and the vertices in their union. Take the smaller of these two numbers, and sum over $j$. Indeed the corresponding labels in $P_0$ are distinct and have distinct representatives given by the matching. Dropping negative scores only raises this bound.
2. Choose $k\le7$ clauses that are pairwise disjoint **as families of options**. Choose one actual witness in $P$ per clause. Their labels have distinct representatives, as proved below. Thus a maximum matching can be chosen to include all these witnesses, by augmentation. For this matching use the sum of the $k$ separate maximum scores in the clauses, plus the largest $13-k$ positive scores among all distinct labels (pad with zeros if necessary). Even allowing the forced labels again in this latter list gives a valid upper bound. The matching can depend on the bound being tested.

**Representatives lemma.** The union of any two of the chosen labels cannot be independent. If it were, the union itself would belong to both clauses. For any subcollection of $t\le7$ labels, let $U$ be their union and let $A$ be one of them. All have size at least four. Their intersections with $U\setminus A$ are distinct, since two labels agreeing there have independent union (the common outside part has no edge to either inside part). If $|U|<t$, this is immediately impossible for $t\le4$. For $t=5,6,7$ it gives $t\le2^{t-5}$, impossible in each case. Hall's theorem applies.

## 5. Exhaustive check

[check.cpp](check.cpp) uses finite sets and integer comparisons. Run as specified in [README.md](README.md).

* Generate every saturated triangle-free graph up to isomorphism through order 13, starting with one vertex. For each preceding graph and each subset of its vertices, delete all edges within the subset and add a vertex with that neighbourhood. Retain exactly the graphs in which every distinct pair is either adjacent or has a common neighbour, exclusively. For completeness, delete any vertex from a saturated triangle-free graph and saturate the remainder. Only edges inside the old neighbourhood can be added, since every other nonedge retains a common neighbour. The stated operation reconstructs the original graph.
* Keep all graphs not three-colourable, then close under single-edge deletions preserving this property. Every triangle-free graph needing four or more colours occurs, by reversing a saturation sequence. At each stage discard a duplicate only upon finding a bijection preserving adjacency and nonadjacency for every pair. Modular signatures are only bucket filters. A missed isomorphism would add work. Colourings try existing colours and at most one new colour in vertex order, which suffices up to colour permutations.
* Work with $\alpha\le7$ by Section 3. Form all clauses by enumerating the four-colourings and the nonempty independent sets. Discard graphs with an empty clause as impossible. For each remaining graph start with $Y$ empty. Close a node if (1) with either upper bound is at most 60. The second test greedily tries disjoint clauses of least maximum score. Any such choice is sound.
* Otherwise pick one clause not hit by $Y$ and try **every** option as a new member of $Y$. Every actual right side extending $Y$ occurs in at least one branch. Selection of the clause uses a bounded lookahead solely for ordering. If the selection fails or any child remains inconclusive, the program fails. Each branch adds a distinct option. The tests on $P$ use the whole list of clauses, independent of which have been hit on $Q$.

The generation gives 392 saturated graphs of order 13, then 1,110 graphs requiring at least four colours. All satisfy the independence bound. Exactly 332 have no empty clause. All their searches close with $c\le60$. Combining the cases proves the asserted interval, subject to the stated earlier inputs. $\square$
