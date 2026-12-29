# Erdős #614. Counting optimizers and describing near-optimizers in two bands

**aperezlillo · 29 December 2026 · partial result, AI-assisted**

For a simple graph G on n vertices require every k+2 vertices to induce maximum degree at least k. The problem asks for the least edge count f(n,k). In the complement H this means forbidding a **good** set (one inducing minimum degree at least two) of size k+2. The reduction is attributed to Tang and Ma. Throughout put

    k ≥ 500,    p = k+1,    n = p+q,    1 ≤ q < ceil(3k/2) − 1,
    B = binom(p,2) + q.

The extremal values below are known or previously claimed. Our proposed contributions are a uniform description down to B−k/2 edges in H and exact counts of all labelled optimizers. The proof does not depend on the earlier extremal results.

## Theorem

Suppose e(H) ≥ B−k/2. Then H avoids good (p+1)-sets if and only if it has this description.

* There is a p-set W missing at most k/2+1 internal edges. Contract W to a root z, discarding internal edges but retaining as a label on each root incidence its original endpoint in W. The resulting graph R is simple and has **at most one cycle in total**. The graph need not be connected.
* If the cycle avoids z, its length is at least k and differs from k+2. If the cycle contains z, its length is at least k+1. At length k+1 its two root labels must coincide or be nonadjacent in H[W]. At length k+2 its two root labels must differ.

W is unique, specifically the vertex set left after repeatedly deleting vertices of degree less than floor(k/10). At equality in the extremal problem W is complete. For q < k, max e(H) = B and the extremal R are exactly trees. For q ≥ k, max e(H) = B+1 and the extremal R are exactly connected unicyclic graphs subject to the stated label and length rules. In either case f(n,k) = binom(n,2) − max e(H).

## Proof of stability

Let D = floor(k/10). Delete vertices of degree less than D until no such vertex remains and call the remaining set W. Its definition does not depend on the order since deletions spare every induced subgraph of minimum degree at least D. Write w = |W|.

First w ≤ p. Otherwise sample p+1 vertices of W uniformly. Conditional on the inclusion of v, fix D of its neighbours in W. If v has degree at most one in the sample, some D−1 of them are missed. For any specified D−1, the probability of missing them is at most ((w−1−p)/(w−1))^(D−1) by sampling without replacement. This is at most (3/5)^(D−1) since n ≤ 5k/2. The expected number of bad vertices is at most (p+1)D(3/5)^(D−1) < 1 (use p+1 ≤ 11D and D ≥ 50). This would give a forbidden set.

Also w > 3k/4, since

    k²/2 ≤ e(H) ≤ w²/2 + (n−w)D ≤ w²/2 + (5k/2−w)k/10.

On [0,3k/4] the convex right side is strictly below k²/2 at both ends.

Starting with S = W, contract S as above, temporarily allowing parallel edges. While there is a cycle of length at most D−2 (including length two from parallel edges), add its vertices other than the contracted root to S. Each added vertex has two supporting neighbours in the enlarged S, using the cycle edges lifted back to H. Mark every endpoint in W used for such support. At most two vertices of W are marked per step.

**S can never exceed p.** At the first step crossing p there have been at most p−w+1 steps, and the overshoot above p+1 is at most D−3. There are enough unmarked vertices in W to delete the overshoot since w−2(p−w+1) > k/4−4 ≥ D. Vertices left in W retain degree at least two, and every added vertex keeps both supports. This contradicts avoidance.

At termination the contraction J is simple with girth ≥ D−1. It has at most 5k/2 vertices. We claim its average degree is less than 12/5. Otherwise peel vertices of degree at most one, keeping average degree a ≥ 12/5 in the nonempty remainder. Put r = floor((D−2)/2). From a fixed start, walks of length r without immediate reversal are simple and have distinct endpoints since 2r < D−1. For completeness, on the remainder with N vertices choose a uniformly random directed edge and then continue uniformly without immediate reversals. Each traversed directed edge is uniform by induction. The expected negative logarithm of the walk probability is

    log(Na) + (r−1) sum_v deg(v) log(deg(v)−1)/(Na)
        ≥ log(Na) + (r−1) log(a−1),

by convexity of x log(x−1) on [2,∞). By concavity of log the same expectation is at most log of the number of walks (apply it to reciprocal probability), at most log(N²). Thus N ≥ a(a−1)^(r−1) > 5k/2, a contradiction. For the last inequality use (7/5)^r > 25(D+1) for D=50,51 and increase D by twos.

Set d=p−w. There are at most binom(w,2)+( |S|−w )D edges in S by the original deletion order. Remaining edges are precisely those of J. Hence

    e(H) ≤ B − d((p+w−1)/2 − D) + (6/5−1)(n−|S|) + 6/5.

If d ≥ 1, the loss per unit exceeds 0.775k and n−|S| < 1.75k. For d ≥ 2 this already contradicts the hypothesis. For d=1 the loss is at least 0.9k, again a contradiction. Therefore w=p, S=W, J=R. The number μ of missing edges in W satisfies

    μ ≤ k/2 + q/5 + 6/5 < k−2.

**Long cycles.** Every pair of vertices of W has a common neighbour there since at most μ of the p−2 candidates are blocked. A triangle exists by taking an adjacent pair. Every subset of size 3 ≤ h < p can be enlarged by one vertex with two neighbours inside, since otherwise at least (h−1)(p−h) ≥ p−2 edges would be missing.

A cycle avoiding z with length s ≤ k−1 would give a forbidden set by adjoining a triangle from W grown to p+1−s vertices. For a cycle through z with s ≤ k−1 non-root vertices the same argument works. With equal labels start with a triangle through the label (it has neighbours). With distinct labels start with the two labels and a common neighbour. Each label gets one further neighbour from the lifted cycle, so they need not be adjacent. Grow to p+1−s vertices as above. This proves both lower bounds on lengths.

Two cycles of girth at least k require at least ceil(3k/2) vertices if vertex-disjoint or meeting at a single vertex (as k ≥ 4). If they meet at least twice, they contain three internally disjoint paths joining the same two endpoints, by taking a segment outside the first cycle between successive visits to it. Each pair of paths totals at least k edges, so their union has at least ceil(3k/2)−1 vertices. The latter bound needs care: our assumption gives q+1 ≤ ceil(3k/2)−1. In case of equality R consists entirely of those paths, possibly with extra edges. The root lies on at least two of the three cycles, each of which must have length ≥ k+1. Thus the paths total at least ceil((3k+2)/2) edges, impossible. Consequently R has at most one cycle, e(R) ≤ q+1 and μ ≤ k/2+1.

The remaining restrictions follow immediately. An off-root (k+2)-cycle itself is forbidden. A root cycle of length k+1 with distinct adjacent labels closes through their edge to give k+2 good vertices. A root cycle of length k+2 with coinciding labels already gives such a set.

Conversely, any forbidden set must use vertices outside W. If it avoids W, it must be precisely the unique off-root cycle, since deleting leaves removes no vertex of a good set. If it meets W, project onto R, including z. Every chosen non-root vertex must have degree at least two in the projection. Thus the projection contains the cycle, and besides it only the path connecting z to it (including z alone if isolated from the cycle). Indeed, tree components disjoint from z and branches off the path or cycle have an unprotected leaf. For an off-root cycle there are at most two selected vertices of W, with at most one incident edge to the selected outside vertices in total, insufficient. For a root cycle of length k+1 exactly two W vertices are needed and they must be distinct adjacent labels. For length k+2 exactly one is needed and the labels must coincide. Longer root cycles already use too many vertices. This proves sufficiency. W in any such description survives D-peeling, so by w ≤ p it is unique.

Finally q < k leaves no room for a cycle, and q ≥ k permits a k-cycle outside the root attached by one edge, plus leaves if necessary. The forest and unicyclic edge bounds give the stated extremal claims.

## Number of labelled minimizers G on a fixed n-set

Multiply each count below by binom(n,p) for W. Taking complements is bijective. When q < k the count per W is p n^(q−1) by weighted Prüfer codes, giving weight p to each root occurrence as an edge endpoint.

When q ≥ k sum these contributions over cycle lengths L.

1. For k ≤ L ≤ q, L ≠ k+2 (off-root):

       binom(q,L) (L−1)! / 2 · p L n^(q−L).

2. For k+1 ≤ L ≤ q+1 (through root):

       binom(q,L−1) (L−1)! / 2 · A(L) (p+L−1) n^(q−L),

   where A(k+1)=p, A(k+2)=p(p−1), and A(L)=p² thereafter. At L=q+1 the last two factors (p+L−1)n^(q−L) cancel to one.

To see this, choose the cycle vertices and an undirected cycle, and label its root edges in A(L) ways when applicable. To attach the remaining vertices, give z weight p and every other vertex weight one. The total weight is n. Forests rooted at the cycle vertices, one root per tree, have edge weights equal to the products of endpoint weights. Contract all cycle vertices into one vertex of weight equal to their total weight. This gives a tree, and expanding each incident edge independently sums to that weight. By Prüfer codes the total is the product of all contracted-tree vertex weights times n to the power of the contracted order minus two, including the trivial order-one case by cancellation. This counts precisely the unrestricted remaining root labels. Uniqueness of W and of the cycle prevents overcounting.
