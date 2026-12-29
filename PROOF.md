# More sparse halves, orders 22 to 25

**aperezlillo · 29 December 2026 · computer-assisted partial result on [Erdős #128](https://erdosproblemaday.com/problem/128)**

Write s(k,G) for the minimum number of induced edges in a k-set. The general question asks if every triangle-free simple graph of order n has s(floor(n/2),G) ≤ n²/50. We study exact finite maxima. The [qper74 census](https://github.com/qper74/erdos-128-sparse-halves/blob/dc4c689fb9a9efa390d7d7d37356c3515521cbc4/problems/erdos-128/census.md) already gives upper bounds 9,9,11,11 at these orders. [Michalak](https://github.com/IronCodeTrade/erdos-128-n23/blob/76cf931396edb5f61d0d8aaa770d4d2319da06de/README.md) already reports the exact value 9 at 22. Our earlier [note](https://erdosproblemaday.com/submission/sso0m8) concerns different orders.

## Order 23, a lower bound of 8

Use the twelve open-neighbourhood masks (bit zero first) and multiplicities in check.py. Each vertex becomes an independent class and each edge a complete bipartite graph. Direct verification on the expanded graph checks symmetry, simplicity, triangle-freeness and all 1,352,078 eleven-sets. There are 171 minimizing sets, each with eight edges, and together they cover every edge. Thus deleting any edge strictly decreases this minimum.

## Census method

Adding edges can only increase the minimum, so it suffices to generate graphs maximal under edge addition subject to triangle-freeness. Every nonedge then has a common neighbour. In a maximal graph of order n+1 choose a vertex of minimum degree d, breaking ties in favour of maximum sum of degrees of its neighbours. Remove it and complete to maximality on the remaining n vertices. Only edges within its former neighbourhood S can be added, since all other nonedges retain a common neighbour. The parent therefore inherits any fixed lower bound on s(k,G) once n ≥ k.

Conversely, from a parent remove all edges within S and add a new vertex adjacent precisely to S. In fast.cpp, Extend tries each d from 1 to the parent minimum degree plus one. Each old vertex can gain at most one neighbour, hence all vertices of degree below d are forced into S. Forced vertices must be independent in the parent since each must gain one in total. Partial choices only lose more old internal edges as they grow. Thus the degree tests are necessary. S must dominate all remaining vertices so that each has a two-step path to the new vertex. At each step, the closed neighbourhood of the first undominated vertex must meet the remaining choices. We branch on its first available chosen member, excluding earlier alternatives only. When domination is complete we choose any remaining members in increasing order.

For maximality the only further pairs to check are nonedges between S and its exterior, whose common neighbour must be exterior. Internal pairs now see the new vertex and pairs outside S keep their old common neighbours. The tie test implements the stated removal convention. To deduplicate, colour refinement only filters candidates. Discard requires an explicit bijection preserving all adjacency bits on earlier pairs. Identical unused rows are interchangeable by transposition.

The next paragraph documents an optional exploration of unrestricted graphs only. The restricted results below use **no sparse-set pruning** when generating templates. No upper bound depends on completing the unrestricted search.

When exploring unrestricted graphs with the eleven-set threshold, a graph is rejected if some such set has at most eight edges. The search removes r vertices to cover at least e(G)−8 edges, updating the degrees after each choice. At a node it considers candidates in nonincreasing current degree, skipping previous choices on later branches. The sum of the top r candidate degrees upper bounds possible coverage. The variable slack stores this sum minus the goal. After excluding a candidate we replace its degree by the next degree outside the top r (tracked by low and spare). A successful search is always checked directly for set size and cost before pruning. The witness cache tests that same condition on later children with the same parent. A missed witness would retain extra graphs, not discard an eligible one. Integer masks fit in 32 bits for the orders used. Hash arithmetic wraps modulo 2⁶⁴ and never decides equality alone.

## A restricted sharp result at orders 24 and 25

Consider graphs admitting a homomorphism to a triangle-free graph on at most 14 vertices. They are subgraphs of blow-ups on the nonempty image classes. The same homomorphism restricts to any 24 of 25 vertices. The subset sought has size twelve at both orders. We claim the maximum in this class is 10 at both orders.

For the upper bound complete the template to maximality and merge identical open neighbourhoods, summing multiplicities. Such twins are nonadjacent. Deleting one keeps maximality since its twin replaces it as a common neighbour. The one-class case is edgeless. For any template on 2 through 14 vertices we need only consider positive multiplicities summing to 24 and giving expanded maximum degree ≤ 10. Indeed a vertex of degree at least 12 supplies twelve independent neighbours. With degree eleven, take its eleven independent neighbours. If no other vertex can be added at cost ≤ 10, all thirteen remaining vertices see all eleven and are thus independent.

The program small.cpp generates the unpruned maximal templates, skips twins, and distributes the remaining 24 minus the template order as nonnegative increments, enforcing the degree cap after each increment. For each assignment it seeks twelve vertices costing at most ten. It suffices to select whole classes and at most one partially filled class. With two partially filled classes, fixing their total makes the edge cost affine or concave quadratic in the transferred amount, so moving to an endpoint does not increase cost. The routine complete takes full classes in increasing order and tries the balance from every unselected class, including skipped lower indices. Each contribution equals the number taken times the weight of the neighbouring full classes so far.

For sharpness take the balanced fivefold blow-up of the pentagon. By the same transfer argument it suffices to consider counts 5,5,2,0,0 in any order. The full classes are adjacent or the partial class sees at least one full class. Ten is attained when classes 0,2 are full and class 3 is partial. Delete a vertex in an empty class for the example of order 24. The exact unrestricted values for 24 and 25 are not asserted here.

For order 24 the last column of counts24.txt is zero throughout. The third column sums to 40,540,925 assignments of weights to labelled representatives, without factoring out the remaining symmetries.

## The same class at 22 and 23, and a one-vertex extension gap

Repeat the template calculation with 22 vertices, eleven to select and target cost at most eight. It suffices to check expanded degree at most nine. Eleven neighbours are independent. If there are ten neighbours and every remaining vertex sees at least nine of them, those twelve remaining vertices are pairwise nonadjacent by intersection, again giving an independent eleven. Otherwise add a remaining vertex of cost at most eight. The other steps are unchanged.

Among 7,729,539 tested assignments, counts22.txt gives exactly one survivor. Its compressed open neighbourhoods and sizes in vertex order 0 through 8 are

```
336 360 416 146 41 22 131 76 7
  3   2   3   2  3  2   2  3 2
```

The check.py program expands this graph F of 82 edges. Of all 705,432 eleven-sets, 132 have minimum cost nine and together cover every edge. Every proper spanning subgraph therefore has a smaller minimum. This proves uniqueness up to isomorphism at order 22 within the class, even before completion. A homomorphism need not be onto the original template since we first restrict to its image.

In fact **any** triangle-free extension of F by one vertex x has an eleven-set of cost at most six. In cyclic order modulo four call the size-three classes 0,2,4,7 the classes A₀,A₁,A₂,A₃. Call the size-two classes 8,5,3,6 the classes B₀,B₁,B₂,B₃ and call class 1 the class C. The edges of the base are exactly those between opposite A classes, from each Bᵢ to Aᵢ and Aᵢ₊₁, and from C to every B class.

**An elementary check of F itself.** Suppose eleven vertices include a from the A classes, b from the B classes and z from C. Put u = max(0,a−6). The opposite A pairs contribute at least 3u since xy ≥ 3(x+y−3) for 0 ≤ x,y ≤ 3. Sort the four individual costs from the B classes into the chosen A vertices. They have the form p,q,a−q,a−p because opposite pairs of costs sum to a. Here p ≥ u, and p+q ≥ a−3 since two distinct consecutive-pair sums miss at most one class. The b cheapest costs with each value repeated twice therefore have sum at least entry b of the following list, indexed from zero.

    L = (0, u, 2u, u+a−3, 2a−6, 2a−3+u, 2a+2u, 3a+u, 4a)

Substituting a = 11−b−z into 3u + L[b] + bz gives the following lower bounds, in order of increasing b.

    z=0    15 16 15 13 11  9 10 12 12
    z=1    12 13 12 11 10 12 14 16 16
    z=2     9 10  9  9 12 15 18 20 20

Take all of A₀,A₁, one vertex of A₂, and all of B₂ and C. This costs 3+2+4=9 and uses every edge type. The square symmetries act on the A positions and on the corresponding B sides. With arbitrary permutations inside classes they are transitive on each edge type, proving coverage.

**The extension bound.** The neighbourhood of x is independent, so among the A classes it meets at most two consecutive ones. Choose two consecutive classes Aᵢ and Aᵢ₊₁ that it misses. These together with Bᵢ₊₂ and C give ten vertices with only the four edges between Bᵢ₊₂ and C. The new vertex meets at most one of those last two classes, adding at most two edges as required.

For a separate check, enlarge the neighbourhood of x to a maximal independent set of F. Such a set includes every twin of any member, so is a union of classes. The thirteen possible masks are checked by requiring precisely the classes outside the mask to have a neighbour in it. For each mask the verifier exhibits a cost of four or six by minimizing over all ten-vertex occupancy vectors of internal cost at most eight and adding their intersection size with the mask. The eleven vertices are the ten chosen plus x. Reducing the neighbourhood of x only helps. The bound six is sharp for such extensions. For support mask 7 the minimum with x is six since the omitted occupancy vectors have cost above eight even before adding x, and the minimum without x is nine.

Hence the order-23 maximum is eight even among triangle-free graphs G on 23 vertices for which there exists a vertex x with G−x in the class. If that deletion leaves a minimum below nine we are done, and if not we have F and the stronger extension gap. The lower example itself maps to a triangle-free graph on twelve vertices (also verified by its positive blow-up). In particular a triangle-free graph of order 23 attaining eight cannot contain an induced F.

## Odd orders allow a larger template

For 25 vertices too, a triangle-free graph with some deletion mapping to a triangle-free graph of order at most 14 has a twelve-set of cost at most ten, simply by using that deletion. Thus **at both odd orders the sharp values hold for all graphs mapping to a triangle-free graph on at most 15 vertices**. Indeed, if the image uses 15 vertices, one fibre is a singleton since the order is less than 30. Delete that vertex to reduce the image size. If it uses fewer, any deletion works. Both lower examples already use at most 14 classes.
