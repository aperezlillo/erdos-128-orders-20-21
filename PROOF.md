# The order-21 maximum and the order-20 equality cases for Erdős #128

**aperezlillo · 27 December 2026 · Computer-assisted partial result**

Let s(G) denote the minimum edge count induced by exactly ten vertices of a finite simple graph G. At both orders 20 and 21 this is the floor half. We propose the following two results for triangle-free graphs.

1. At order 21 the maximum of s(G) is **6**.
2. At order 20 the maximum is **8**. Up to isomorphism the only graphs attaining 8 are the balanced blow-up of the five-cycle with four vertices per class and the balanced blow-up of the Petersen graph with two per class.

The value 8 at order 20 was already known. The [qper74 census](https://github.com/qper74/erdos-128-sparse-halves/blob/dc4c689fb9a9efa390d7d7d37356c3515521cbc4/problems/erdos-128/census.md) gives the bound through order 25, including s(G) ≤ 8 at order 21, and describes the order-21 example used below in connection with **eleven** vertices. The proposed contributions concern the sharp value at 21 and the exhaustive equality classification at 20. No priority claim is made. Neither the files nor the correctness of that census are needed for these two results.

## Reduction to maximal graphs

Fix b = 6 or 7. Call a graph eligible if every ten vertices induce at least b+1 edges. This property holds vacuously below order ten and is preserved under induced restriction and edge addition. Every triangle-free graph can be completed to a maximal triangle-free graph on its own vertex set. In a triangle-free graph, maximality is equivalent to each nonedge having a common neighbour. We generate exactly the eligible maximal triangle-free graphs up to isomorphism, starting from the singleton.

Take such a graph F of order n+1 and let z be a minimum-degree vertex of degree d. Its neighbourhood S is independent. Complete F−z to a maximal triangle-free graph H. Every original nonedge outside the pairs internal to S retains a common neighbour, so completion adds edges only inside S. Thus H is eligible and has an isomorphic representative in the preceding layer by induction.

Conversely, try S of size d in H, erase the edges inside S and add z adjacent precisely to S. The result is triangle-free. For maximality, S must dominate all vertices outside S and every nonadjacent pair across S and its complement must have a common neighbour outside S. These checks suffice. Nonedges within S share z. Nonedges entirely outside S preserve all common neighbours. The degree of i in S becomes deg_H(i)+1−deg_{H[S]}(i). Outside S it stays unchanged. We require every resulting degree to be at least d, so d ≤ δ(H)+1 and any vertex of degree below d is forced into S. Forced vertices have degree d−1 and hence cannot be adjacent in H. This proves completeness of the inverse step.

## Search and audits

The generator in census.cpp branches over the first available member of S in the closed neighbourhood of an undominated vertex. Once domination holds, it uses all available vertices as choices. Excluding earlier choices in later branches is valid because each solution has a first such member. The degree tests on partial S only get stricter when S grows. In audit mode every parent's resulting list of sets S is compared with a direct scan of all nonempty subsets, testing the completed child's degree and maximality from scratch.

A child fails eligibility if a ten-set costs at most b. The test branches on including or excluding a vertex. The cheapest remaining individual costs into the already chosen set give a lower bound since all additional edges are nonnegative. Every successful rejection supplies a ten-set counted directly, or reuses a saved ten-set after recounting it. Audit mode also checks every ten-set of each retained graph. Integer signature collisions cannot remove distinct graphs. A graph is discarded as a duplicate only after a complete bijection preserving adjacency. Vertex signatures refine degrees by three rounds of unordered neighbour sums. Skipping an unused identical-neighbourhood twin is valid since swapping those two twins is an automorphism.

The key final layer counts are:

| Order | All ten-sets cost ≥ 7 | All ten-sets cost ≥ 8 |
|---:|---:|---:|
| 16 | 14,056 | 8,808 |
| 17 | 50,312 | 15,101 |
| 18 | 102,774 | 2,060 |
| 19 | 19,379 | 2 |
| 20 | 33 | 2 |
| 21 | 0 | 0 |

An empty first column at 21 proves the upper bound 6. The two representatives in the second column at 20 prove the maximal-graph part of the classification after the following checks.

## Sharpness and rigidity

At order 21 start with five independent triples U_i in a cycle, joining consecutive triples completely. Add five independent shadows w_i, each joined to all of U_{i−1} and U_{i+1}, and one apex joined to all shadows. These are all edges. This is a blow-up of the triangle-free Mycielski graph of the pentagon. The independent program witness.py constructs it and checks all 352,716 ten-sets. The minimum is 6, attained 45 times.

At order 20 the two final graphs in audit7.graphs have 60 and 80 edges. The program check.py groups equal open neighbourhoods and finds explicit isomorphisms of the quotients with the Petersen graph (disjointness of two-subsets of a five-set) and the pentagon, respectively. It directly enumerates all 184,756 ten-sets in each graph. The Petersen blow-up has 540 minimum sets of cost 8 and each edge occurs in 72 of them. The pentagon blow-up has 60 minimum sets of cost 8 and each edge occurs in 6 of them. Thus removing even one edge drops the minimum to at most 7. Every extremal triangle-free graph has a maximal completion in this list, so no proper spanning subgraph can be extremal.

## Consequences for larger graphs

### A sharp bound for every uniform expansion of order 21

For any real q between 0 and 1/2, select ten vertices at full weight and one other at weight q in a triangle-free graph on 21 vertices. Count each edge by the product of its endpoint weights. There is a selection of cost at most **6 + 4q**. We give a deduction from the order-21 result above, independent of any external census of eleven-sets.

For any minimum ten-set A, put B = V ∖ A. If every vertex of B sees at least six members of A, then B is independent by pairwise intersection of the neighbourhoods in A, giving a zero-cost selection. Otherwise choose a vertex of B with at most five neighbours in A. If s(G) ≤ 5, use 5 + 5q ≤ 6 + 4q. In the remaining case s(G) = 6 we prove that some ten-set of cost six has an outside vertex with at most four neighbours inside.

Suppose to the contrary that **every** ten-set of cost 6 has each outside vertex adjacent to at least five of its members. Every eleven-set then spans at least nine edges. Indeed, removing a maximum-degree vertex from one with at most eight edges leaves at most six (for seven or eight edges its maximum degree is at least two). Equality at six is impossible since the removed vertex would have degree at most two in the eleven-set. Likewise an eleven-set with exactly nine edges has maximum degree at most two: removing a vertex of degree at least three would leave fewer than six edges or exactly six with a removed vertex of degree three.

Fix A as above. Write the pattern of a vertex in B for its neighbours in A. The endpoints of any edge of B have disjoint patterns of size at least five, so they partition A into two independent five-sets. Group equal patterns together, pairing complementary classes X,Y whenever some edge joins them. Every edge of B runs inside one such pair. Vertices not in an active pair are isolated within B. For a pair X,Y let P be the five vertices in A missed by X. Then X ∪ P is independent, as is Y ∪ (A ∖ P).

- No class of an active pair has size at least four. Five would give an independent ten-set. If one class has size four and neither side is larger, take the resulting independent nine-set and one vertex of B outside the pair. It adds at most five edges.
- Suppose a class X has size three. Another pair is necessary since a lone pair has at most nine edges and attaining nine requires degree three. If two other pairs exist, select one vertex from each on a side seeing at most two members of P. Together with X ∪ P this costs at most four. The same works using two vertices on one side of the only other pair if both its sides have size at least two. Thus there are just two pairs, the other of sizes (p,1) with p ≤ 3. The first must have sizes (3,3). Otherwise there are at most 3·2+3 = 9 edges, with equality forcing degree three. There is an isolated vertex b in B outside both pairs, since 6+p+1 ≤ 10. Take an edge uv from the second pair. Adding u,v to X ∪ P or to Y ∪ (A ∖ P) gives cost exactly 6 in each case, five incidences into the chosen half of A and the edge uv. Thus b sees at least five members of each ten-set. Since b is isolated in B it sees all of A, impossible because A has an edge.
- Now all active classes have size at most two. There must be at least two pairs of sizes (2,2). With no such pair the edge count is at most two thirds the number of vertices. With only one, the other seven vertices can contribute at most four more edges, again fewer than nine altogether. The remaining three vertices must therefore include a third active pair. Take X ∪ P from the first pair. Add two vertices from the same side of the second pair seeing at most two in P each, and one vertex of the third pair seeing at most two in P. This ten-set has cost at most six, hence exactly six. Each added vertex sees exactly two in P. A vertex opposite the last one in the third pair therefore sees three in P and at most one other member of the ten-set. This contradicts the required five.

In a uniform t-fold blow-up set q = floor(t/2)/t. Take the ten full classes and floor(t/2) members of the partially weighted class. The same choice works in every spanning subgraph, giving at most **6t² + 4t floor(t/2)** edges, strictly below (21t)²/50.

The bound is sharp for every positive integer t for the example in witness.py. At a minimum one can move selected mass between any two partial classes until one is empty or full, without increasing the cost, by the concavity argument below. This leaves ten full classes and floor(t/2) vertices in another class. For each fixed ten-set and extra vertex, the normalized cost is affine in q. It is at least 6 at q = 0 and at least 8 at q = 1/2 by the exhaustive minimum of 16 for 2e(T)+|N(x)∩T|. Interpolating gives the matching lower bound 6 + 4q for every such choice.

### Rigidity at order 20 and a deficit bound

For a 20-vertex triangle-free template, either an entire ten-class choice costs at most 7t², or the template is one of the two equality cases. In these two cases, if D edges of the full blow-up are missing, averaging over the minimum ten-sets counted above gives at most **8t²−(2/15)D** for Petersen and **8t²−D/10** for the pentagon. Each deleted edge is counted with the frequency of its template edge. The complete lifts attain 8t²: shift selected mass between any two partially selected classes, keeping its sum fixed. The cost is affine or concave quadratic, so one endpoint does not increase cost and leaves at least one fewer partial class. The total 10t forces all final classes to be full or empty.

These conclusions rely on the template hypothesis. The general sparse-half problem remains open in this work.

## Additional cross-checks

Starting with the 33 stored parents, extension.cpp independently tries all 2²⁰ neighbourhoods on each. For an old ten-set T, its cost in the child is e(T)−e(T∩S). For a nine-set T augmented by the new vertex the cost is e(T)−e(T∩S)+|T∩S|. The program first looks for a certificate using old ten-sets of cost seven or nine-sets of cost at most six. If this fails it scans all nine- and ten-sets. In all 34,603,008 cases it finds cost at most six, even without requiring minimum degree or maximality of the child. This cross-check assumes the list of parents, whose completeness is addressed by the generation proof.

For the order-21 example, the last output of witness.py is the minimum over ten-sets T and outside vertices x of 2e(T)+|N(x)∩T|. It equals 16. This extra computation is not needed for the unweighted result.
