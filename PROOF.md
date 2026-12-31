# Six colours from order 158 in Erdős problem 1011

**aperezlillo · 31 December 2026 · Computer-assisted partial result**

Write $T(x)=\lfloor x^2/4\rfloor$ and let $M_6(n)$ be the largest size of a simple triangle-free graph of order $n$ and chromatic number at least six.

**Theorem.** For every integer $n\ge158$,

$$M_6(n)=T(n-12)-36=T(n)-6n,\qquad f_6(n)=T(n)-6n+1.$$

Here $f_6$ uses the edge threshold convention in [Erdős #1011](https://erdosproblemaday.com/problem/1011). [Koch, Theorem 1](https://zenodo.org/records/25136618/files/Koch-1011.pdf) already gives the formula from order 170. See the [later revision](https://zenodo.org/records/25685165/files/Koch-1011.pdf), [Davis and Codex on prior work](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/erdos-1011/PRIOR.md) and [the review of our earlier note](https://erdosproblemaday.com/submission/wpjz1g). We missed Koch's work in that note, which gave a sufficient cutoff of 204. That overlap is corrected [here](https://github.com/aperezlillo/erdos-128-orders-20-21/commit/806a5bbc35845e37f1d89b16e4970c22d6fe5cbb). The present extension concerns the twelve orders 158 to 169 relative to 170. The [review dated 30 December](https://erdosproblemaday.com/submission/wpjz1g) also cites the 29 December version of Koch. The matching approach, the bound $s-\alpha\ge6$ and the census of 1110 graphs are shared with prior work. That review reports a correction bound of 43 in Koch for 13 deletions. The estimate below uses the negative part of the score even outside the matching, simultaneous bounds on the number of cheap matched labels and a residual hitting-set search. Our comparison is limited to the sources we located. The cutoff is sufficient. There is no claim of optimality or of a solution for general chromatic number.

## 1. Inputs and reduction

Use the following prior results from [Cinna Davis and OpenAI Codex, general proof](https://itsdavis.com/solved-conjectures/results/erdos-1011/proof/) and [six-colour correction](https://itsdavis.com/solved-conjectures/results/erdos-1011/constant/). They are external inputs, including their finite arguments. See [the underlying files](https://github.com/1337isnot1337/solved-conjectures/tree/637f47213c851b3f60b991c45fe7f9d400f49edd/results/erdos-1011).

* The construction in Section 1 of the correction note attains $T(n-12)-36$ for $n\ge54$.
* A triangle-free graph needing at least six colours needs at least 12 vertex deletions to become bipartite (general proof, Section 5).
* Among graphs attaining $M_6(n)$ choose a partition $S,P,Q$ with $P,Q$ independent that first minimizes $s=|S|$, then minimizes $e(S,P\cup Q)$. If $s=12$, the correction $c=e(G)-|P||Q|$ is at most $-36$. This is precisely the $s=12$ argument of Sections 2–5 of the correction note, including the [classification](https://itsdavis.com/solved-conjectures/results/erdos-1011/six/) it cites. The assumption $n\ge372$ is used for the **other** values of $s$ there. The support calculation for $s=12$ does not require the two sides to be balanced or to have particular sizes. Supplying an empty type if necessary does not affect the correction.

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
We use the strengthened estimate, writing $x_+=\max(x,0)$,
$$
 c\le D+\sum_{p\in P_0} w(I_p)_+-\sum_{p\in P}(-w(I_p))_+. \tag{1}
$$

For $q\in Q\setminus Y$, match $I_q$ into $P_0$ to charge $|I_q|$ distinct missing edges there. For $p\in P_0$, charge all missing edges to $Y$ forced by intersection. This gives its signed score. For $p\in P\setminus P_0$, charge at least $|I_p|$ missing edges to $Q$ by exchange, or as many as are forced by $Y$, whichever is larger. Its remaining contribution is at most $\min(0,w(I_p))$. No charge is used twice. This proves (1), including for empty labels.

### Positive terms

Choose a maximum matching minimizing the sum of the positive parts of its matched scores. For every integer $j\ge0$, its restriction to labels of score at most $j$ has maximum possible size on that restricted bipartite graph. Indeed, otherwise augment the restriction along a path. Its new endpoint in $S$ was either unmatched in the original matching, contradicting maximal size, or matched to a label of score greater than $j$. In the latter case drop that edge to retain maximum size and decrease cost.

Take up to seven pairwise disjoint clauses (disjoint as families of options) whose options all have score at most $j$. One actual witness in $P$ from each of these $k_j$ clauses can be matched to distinct representatives. To see this, the union of any two witnesses cannot be independent, since otherwise the union belongs to both clauses. For any subcollection of $h\le7$ witnesses let $U$ be their union and $A$ one witness. The sets obtained by subtracting $A$ from each witness are distinct. A common outside part would make the union of the two corresponding witnesses independent. Each witness has size at least four, so $|U|<h$ would imply $h\ge5$ and $h\le2^{h-5}$, impossible through seven. This proves Hall's condition. This argument uses only the four-colouring clauses, never the single-vertex conditions below.

Thus at most $s-k_j$ matched labels have score greater than $j$. Two further upper bounds are the number of all independent labels with score greater than $j$ and the cardinality of their union, since the nonempty labels are distinct and the matching gives representatives. Sum the minimum of these three bounds over $0\le j<s$ to bound the positive sum in (1). We can always take $k_j=0$. The program does so beyond $j=6$. Another safe bound is the sum of the largest $s$ positive scores among distinct labels, padded with zeros.

### Negative terms

Give each nonempty independent label $I$ a capacity $(-w(I))_+$. A clause must contain at least one actual label. Assign its smallest residual capacity to the clause and subtract this quantity from every option in it. The total assigned is a lower bound for the last sum in (1). Indeed every assigned amount is covered at least once by the actual labels and no label pays more than its capacity. Different orderings give separate lower bounds, of which we may use the largest.

For a stronger test let $B$ be the sum of the largest $s$ positive scores with zero padding. If $c$ exceeds the desired integer bound $g$, the capacity cost of the actual nonempty left labels is at most $D+B-g-1$. Test whether the clauses can be met within this budget. Besides the original clauses, for each vertex $v\in S$ include the family of labels containing $v$. These extra clauses follow from exchange on a singleton. At any node discard options more expensive than the remaining budget and apply the residual-capacity test to the unhit clauses with the remaining options. If this exceeds the budget, or some unhit clause has no affordable option, the node closes. Otherwise branch on each affordable option of an unhit clause, paying its original cost once. Selecting a label hits every clause containing it. Exhausting the node limit gives no certificate.

When all left clauses are hit within budget, the selected left labels $X$ form a subset of the actual left labels on any compatible branch. Reverse the roles of the sides in (1), using $X$ in place of $Y$. Bound positive terms by the top $s$ among right labels still allowed, padding by zeros. Subtract the entire negative cost of every already selected right label. To bound any further mandatory negative costs, give each already selected right label residual capacity zero and apply the residual-capacity test to the single-vertex clauses restricted to nonforbidden options. This does not charge a selected label twice. If a single-vertex clause has no allowed option the branch is impossible. A reversed bound above $g$ gives no certificate.

## 3. Large deletions

Write $\alpha=\alpha(F)$. Deleting a maximum independent set of $F$ from $G$ leaves a triangle-free graph requiring at least five colours, with a bipartizing deletion of size $s-\alpha$. Any such graph requires at least six deletions. Otherwise the subgraph induced by the at most five deleted vertices needs at least three colours, hence must be a five-cycle on exactly five vertices. Three-colour the cycle. Every independent neighbourhood on one side has at most two vertices on the cycle, so use missing colours on that side and a fourth colour on the other. This gives a contradiction.

Thus $s-\alpha\ge6$. Each degree in $F$ is at most $\alpha$, and the complement $B$ of a maximum independent set meets every edge. The graph $F[B]$ needs at least three colours, hence contains an odd cycle of length at least five. Thus
$$e(F)=\sum_{v\in B}\deg_F(v)-e(F[B])\le(s-\alpha)\alpha-5.$$
Applying (1) with $Y$ empty gives
$$
e(G)\le T(n-s)+e(F)+s\alpha
\le T(n-s)+s^2-(s-\alpha)^2-5\le T(n-s)+s^2-41.
$$
If $s=15$ and $\alpha\le8$, then $s-\alpha\ge7$, giving $c\le171$. If $\alpha=9$, the six-vertex graph on $B$ contains an odd cycle of length five. Any independent subset of $B$ has size at most three. Hence there are at most $9\cdot3$ edges between the maximum independent set and $B$, and at most nine edges inside $B$ by Mantel's theorem. Now $c\le27+9+15\cdot9=171$ again. In either case
$$T(n-12)-T(n-15)\ge T(146)-T(143)=217\ge171+36.$$
For $16\le s\le n/5$ the bound $T(n-s)+s^2-41$ is nonincreasing in $s$, by taking the floor of a nonincreasing quadratic. At $s=16$ this suffices since
$$T(n-12)-T(n-16)\ge T(146)-T(142)=288\ge16^2-5.$$
For $s\ge n/5$ the disjoint independent open neighbourhoods at opposite ends of each edge have total size at most $n-s$. Summing degree sums over edges gives $4e(G)^2/n\le(n-s)e(G)$ by Cauchy–Schwarz. Thus $e(G)\le n^2/5\le T(n)-6n$ for $n\ge158$.

## 4. Thirteen and fourteen deletions

At order $n=158$ the differences $T(n-12)-T(n-13)$ and $T(n-12)-T(n-14)$ are 73 and 145. Each is nondecreasing. Hence we need only establish $c\le37$ with 13 deletions and $c\le109$ with 14.

The following finite verification uses [check.cpp](check.cpp) in both cases. In the program the constant named n denotes the deletion size $s$. See [README.md](README.md) for reproduction. All calculations for the mathematical bounds use integers.

* Generate every saturated triangle-free graph up to isomorphism through order $s$ (13 or 14), starting with one vertex. For each preceding graph and each subset of its vertices, delete all edges within the subset and add a vertex with that neighbourhood. Retain exactly the graphs in which every distinct pair is either adjacent or has a common neighbour, exclusively. For completeness, delete any vertex from a saturated triangle-free graph and saturate the remainder. Only edges inside the old neighbourhood can be added, since every other nonedge retains a common neighbour. The stated operation reconstructs the original graph.
* Keep all graphs not three-colourable, then close under single-edge deletions preserving this property. Every triangle-free graph needing four or more colours occurs, by reversing a saturation sequence. At each stage discard a duplicate only upon finding a bijection preserving adjacency and nonadjacency for every pair. Modular signatures are only bucket filters. A missed isomorphism would add work. Colourings try existing colours and at most one new colour in vertex order, which suffices up to colour permutations.
* First use the largest $s$ label sizes with zero padding in (1) with $Y$ empty. If necessary, construct four-colouring clauses from all four-colourings for $s=13$ and just the first 64 for $s=14$ (or all if fewer). Any subfamily is necessary. Delete duplicates and supersets. An empty clause rules out the graph.
* Start with no right labels selected or forbidden. At each node use (1) with the selected labels as $Y$. If the score bound succeeds, stop that branch. Otherwise choose a clause not yet hit on the right, favouring short lists. Partition by its first present nonforbidden option, selecting that label and forbidding all earlier options for descendants of that branch. No available option rules out the branch. All constraints on the left are independent of these right-side exclusions.
* If all right clauses are hit, try the stronger budget test. As a fallback we also try the ordinary score bound after removing selected labels from $Y$ in a greedy order. Every such subset is permissible in (1), irrespective of the clauses it hits. The checker returns failure for any unresolved branch. The limits only allow inconclusive exits.

The two runs yield 392 and 1274 saturated graphs, then 1110 and 76261 graphs requiring at least four colours, respectively. All branches close for the stated bounds. Combining with the earlier cases and the lower construction proves the assertion, subject to the external inputs in Section 1. $\square$

