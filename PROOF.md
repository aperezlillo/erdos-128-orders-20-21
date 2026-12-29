# A local extension criterion for Tuza's conjecture

**aperezlillo · 29 December 2026 · Partial result for Erdős #167**

For a finite simple graph write $p$ for the maximum number of edge-disjoint triangles and $c$ for the minimum number of edges meeting all triangles. The question is whether $c\le 2p$ always holds.

## Two consequences

Suppose the edges of $G$ are partitioned into cliques (blocks). An edge of a block is *exposed* if it belongs to a triangle outside that block. Write $W$ for the graph of exposed edges on the vertices of each block. Containment below means ordinary subgraph containment, ignoring isolated vertices.

**Theorem 1.** We have $c(G)\le 2p(G)$ if every block satisfies the corresponding condition in this table.

| Block | Allowed exposure |
|---|---|
| $K_3$ | At most two edges |
| $K_4$ | At most three edges |
| $K_5$ | Neither $K_{1,4}$ nor $K_{2,3}$ occurs in $W$ |
| $K_6$ | Either at most seven edges and maximum degree at most four, or maximum degree at most three and $W\ne K_{3,3}$ up to isomorphism |

Blocks may share vertices. The number of blocks through a vertex and the number of triangles through an exposed edge are unrestricted.

**Theorem 2.** Suppose instead we have only the following blocks.

| Block | Edge count of $W$ | Maximum degree of $W$ |
|---|---:|---:|
| $K_4$ | $\le 3$ | $\le 2$ |
| $K_5$ | $\le 4$ | $\le 3$ |
| $K_6$ | $\le 6$ | $\le 4$ |

Call a triangle external if it does not lie in a block. Let $q$ be the maximum size of a family of external triangles in which no block contributes edges to two members. Then

$$c(G)\le 2p(G)-\lceil q/2\rceil.$$

The inequality $c(G)\le 2p(G)$ also holds if single-edge blocks are allowed in Theorem 2, provided every external triangle uses at most one such edge.

## Local criterion

We give a constructive argument, followed by small finite checks for the two tables. In an edge partition into cliques, any two edges of a triangle in the same block force the third into that block. Thus every external triangle uses three distinct blocks.

Give each exposed edge $e$ a nonnegative rational weight $a_e$ so that every external triangle has weight at most two. Fix a block $B$ and identify $W$ with its edge set. For $S\subseteq W$ define a Boolean value $g(S)$ in descending order of cardinality. Put

$$F(S)= S\cup\{e\in W\setminus S : g(S\cup\{e\})=0\}.$$

Let $g(S)=1$ precisely when

$$|F(S)|+c(B-F(S))\le 2p(B-S)+\sum_{e\in S}a_e. \tag{1}$$

Here subtraction deletes edges. At the top state $S=W$, the set $F(S)$ is just $S$.

**Lemma.** Suppose $g(\varnothing)=1$ in every block. Then $c(G)\le 2p(G)$. More generally, start with any edge-disjoint family $M_0$ of external triangles whose edges in each block form a state of value one. Then

$$c(G)\le 2p(G)-\sum_{T\in M_0}\left(2-\sum_{e\in T}a_e\right).$$

**Proof.** Start with $M=M_0$, using the empty family for the first assertion. In each block let $S$ be the edges used by $M$. As long as an external triangle avoids all the current sets $F(S)$, add it to $M$ and recompute the sets. Its edges avoid all occupied edges. Each of its three blocks undergoes exactly one transition, which by definition preserves value one. All other states stay unchanged. Because $M$ grows, this terminates.

At termination the union of the final sets $F(S)$ hits every external triangle. Complete this cover in each block by a minimum cover of $B-F(S)$. Independently extend $M$ by a maximum packing of $B-S$ in each block. These additions to the packing are edge-disjoint across blocks and avoid $M$. If $C$ and $P$ are the resulting cover and packing, summing (1) gives

$$c(G)\le |C|\le 2|P|-\sum_{T\in M}\left(2-\sum_{e\in T}a_e\right).$$

Each term subtracted is nonnegative. Now use $|P|\le p(G)$ and $M_0\subseteq M$. This proves the lemma.

## Finite verification

Use weight $2/3$ throughout Theorem 1. For Theorem 2 use weight $1/2$ and check both the empty state and every singleton state. A family attaining $q$ therefore gives a valid start, and each of its triangles saves $1/2$. Integrality gives the ceiling. For the last assertion assign weight one to each single-edge block. In such a block the occupied state costs one and the unoccupied state costs zero, so both pass. External triangles have weight at most $1+1/2+1/2=2$.

For completeness here is the entire finite calculation in pseudocode. The companion program implements it using integer masks. The implementation uses increasing numeric order for residual edge sets and decreasing submask order within each exposure set, which respect the same dependencies as the cardinality orders. For each order $n$ enumerate all edge subsets $R$ of $U=E(K_n)$ in increasing size. For the set $D$ of triangles contained in $R$ use $p[R]=c[R]=0$ if $D$ is empty, and otherwise take any $T_0\in D$ and set

$$p[R]=1+\max_{T\in D}p[R\setminus T],\qquad
c[R]=1+\min_{e\in T_0}c[R\setminus\{e\}].$$

The first recurrence chooses one packed triangle and the second chooses a compulsory hit on $T_0$. For each of the two tables perform the following.

```text
for each W contained in U satisfying the row:
    for each S contained in W, largest first:
        F = S
        for each e in W minus S:
            if g[S union {e}] is false:
                add e to F
        g[S] = d * (size(F) + c[U minus F]) <= 2*d*p[U minus S] + a*size(S)
    check g[empty]
    for the second table also check g[{e}] for every e in W
```

Here $(a,d)$ is $(2,3)$ or $(1,2)$ respectively. The largest edge universe has 15 elements. These checks cover all labelled exposure patterns obeying the stated hypotheses, irrespective of how those patterns arise. This proves the theorems by finite computation. Checking a supplied partition and constructing a cover and packing for the first inequality are polynomial-time operations since each block has bounded order. The stronger bound in Theorem 2 does not require finding the optimum $q$ algorithmically.

## A family with a growing saving

Take a Steiner triple system on $n>3$ points, that is, a family of three-point lines with exactly one line through each pair. Take $r\ge 2$ disjoint copies of its point set. For example, take all affine lines in $\mathbb F_3^d$ with $d\ge 2$ and $n=3^d$. Make each copy a complete graph. For every line $L$ of the original system introduce a distinct further vertex $x_L$, joined to the three points of $L$ in each copy. There are no other edges. For every copy and line, take the three corresponding points with $x_L$ as a $K_4$. Each pair of points in one copy specifies a unique line, so these blocks partition the edges. At $x_L$ the neighborhood is a disjoint union of triangles. Consequently just the three point-pairs per block are exposed, as witnessed by points off the line.

For all these systems we have

$$c(G)\le 2p(G)-\lceil r n(n-3)/36\rceil.$$

For a direct proof, in each copy greedily take edge-disjoint external triangles until maximal subject to using at most two edges of each line. These give a valid starting family in the lemma with weight $1/2$. Indeed, for $K_4$ with $W$ a triangle, the state $S=W$ fails (1), since its complement is a star. For two occupied edges $F=W$, the cost is three, and one triangle survives outside $S$, so (1) holds with equality. For one occupied edge $F=S$, the total cost is two since the opposite edge hits every residual triangle, and one triangle survives. At the empty state the cost is two and the packing number is one.

Consider a single copy with $m$ selected triangles. Form a graph $H$ on its points by retaining the unused edges except on lines used twice, where we retain nothing. At most $3m/2$ lines have been used twice, so

$$|E(H)|\ge n(n-1)/2-3m-3m/2.$$

Every triangle of $H$ lies on one line, since a noncollinear triple would be an eligible addition. Each edge has at most one common neighbor for its two ends. Thus $d_H(u)+d_H(v)\le n+1$ on every edge $uv$. Summation and Cauchy–Schwarz give

$$4|E(H)|^2/n\le\sum_v d_H(v)^2\le(n+1)|E(H)|,$$

so $|E(H)|\le n(n+1)/4$. Combining the bounds gives $m\ge n(n-3)/18$. Sum over copies and apply the lemma, saving half a unit per selected triangle.

The minimum degree is at least $\min(3r,n-1)$ and grows without bound if both parameters grow. Simply insisting that each block cover all its exposed edges at a cost of twice its own packing number would fail here, since each $K_4$ has packing number one.

This is a sufficient condition. For instance a single $K_3$ block with all edges exposed fails the empty-state test at weight $2/3$. The criterion makes no assertion about graphs lacking a passing partition.
