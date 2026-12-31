### Fifteen lines in three dimensions

**Lemma.** Among fifteen distinct lines through the origin in $\mathbb R^3$, at most 28 pairs are perpendicular. The bound is sharp.

**Proof.** First, fourteen lines have at most 26 perpendicular pairs. In projective language the collinear case is immediate since each has at most one perpendicular partner. Otherwise let $e$ count perpendicular pairs and $d_i$ be the perpendicular degrees. By Melchior's inequality (see [Q, §1] in the [main proof](PROOF.md)) and the disjoint pair counts on the distinct polar lines containing at least three points,
$$
91\ge3+\sum_{i:d_i\ge3}\left(\binom{d_i}2+d_i-3\right)
\ge3+\sum_i(4d_i-9)=8e-123.
$$
Indeed the difference in a summand for $d_i\ge3$ is $\binom{d_i-3}2$, and $4d_i-9<0$ below three. Thus $e\le26$.

Now take fifteen lines. If the orthogonality graph has $m\ge29$ edges, deleting any vertex gives $d_i\ge m-26\ge3$ for each degree. Regard the lines as points in the real projective plane. They are noncollinear, since in a plane each direction has at most one perpendicular partner. Their fifteen distinct polar lines contain $d_i$ of the points, respectively. By Melchior's inequality and counting pairs, the number $t_2$ of ordinary lines satisfies
$$
3+\sum_i(d_i-3)\le t_2\le105-\sum_i\binom{d_i}{2}.
$$
Using $\binom{d_i}{2}=3d_i-6+\binom{d_i-3}{2}$ gives
$$
8m+\sum_i\binom{d_i-3}{2}\le237.
$$
Thus $m=29$ and the sum is at most five. The only possible degree counts are
$$
(n_3,n_4,n_5,n_6)=(2+f+2g,13-2f-3g,f,g),\qquad f,g\ge0,\quad f+3g\le5.
$$

We finish by a finite check. Two distinct vertices have at most one common neighbour, since the orthogonal complement of two distinct directions has dimension one. In particular there is no four-cycle.

For each triangle, take unit representatives of its three vertices as coordinate axes. Every remaining line has a sign vector in $\{-1,0,1\}^3$, with zeros **exactly** at its neighbours in the triangle. Orient it so the first nonzero sign is positive. For any edge between two remaining vertices, the coordinatewise products of their signs must either all vanish or include both signs, since their scalar product is zero. This condition is necessary for **each** triangle. It uses no numerical approximation.

The accompanying [ortho15.py](ortho15.py) enumerates the graphs and tests this condition as follows.

1. Label a vertex of maximum degree $D$ by 0. Its neighbours $1,\ldots,D$ induce a matching and isolated vertices, since a path of length two there would close a four-cycle through 0. Try all matching sizes $t$, pairing consecutive vertices among $1,\ldots,2t$. Assign degrees from the prescribed counts, sorting within pairs, sorting pairs lexicographically by degree and sorting the unmatched neighbours by degree. These orders can always be obtained by relabelling.
2. Each remaining vertex has at most one neighbour in $N(0)$. Thus the degrees on $N(0)$ determine all edges to the remaining vertices up to relabelling. Assign consecutive groups to these neighbours, then put the unattached group last. Try all remaining degrees in sorted order within each group. Discard a partial graph if $\sum_{j\in N(i)}(d_j-1)>14$ for any current neighbourhood, since in a completion the two-step paths from $i$ without backtracking must have distinct endpoints.
3. Choose a vertex still needing edges and try every subset of the required size among its available nonneighbours. Exclude choices where two of its neighbours, old and new or both new, already have a common neighbour. This excludes exactly the new four-cycles. Recurse until the prescribed degrees are reached.
4. For each completed graph try triangles until one fails the sign condition. For a fixed triangle enumerate the sign vectors recursively, restricting each unassigned neighbour to compatible choices at each step. Count a graph as surviving if no triangle fails, including if there is no triangle.

Running `python3 ortho15.py` with the standard library gives [expected.txt](expected.txt). For $g=0$ and $f=0,1,2,3$ the numbers of graphs checked are $4320,72,36,18$ respectively, with possible isomorphic repetitions. All other degree lists give none. **No graph survives.**

For equality take the thirteen unoriented nonzero directions in $\{-1,0,1\}^3$, which have 24 perpendicular pairs. Add $(2,1,1)$ and $(2,-1,1)$. Each is perpendicular to two of the thirteen directions and the added lines are not perpendicular to each other. $\square$
