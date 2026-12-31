# A finite approximation with a proven error for Erdős #1066

**aperezlillo · 31 December 2026**

For positive integers $m$, let $g(m)$ be the minimum independence number of the graph joining pairs at distance one in a set of $m$ planar points separated by at least one. Put $g(0)=0$ and $\lambda=\inf_{m\ge1}g(m)/m$. Disjoint union at large distance gives subadditivity, so this is also the limit. For integers $M\ge2$ write $a_M=\min_{1\le m\le M}g(m)/m$. We prove
$$
(1-M^{-1/2})^2 a_M\le\lambda\le a_M,\qquad
0\le g(n)-\lambda n\le\tfrac65\sqrt n.\tag{1}
$$
This gives an effective rate, without identifying a numerical value for $\lambda$. The argument uses the shifting idea from geometric approximation algorithms and the classical plane packing bound. We give the periodic density calculation for completeness.

## The local size bound

Tile by regular hexagons of inradius $\sqrt M/2$, of area $M\sqrt3/2$. In each tile use only the open concentric core of inradius $(\sqrt M-1)/2$. Distinct cores are separated by more than one for each pair of their points, since the closed radius-$1/2$ disks around points of a core lie strictly inside the tile.

Any separated configuration in one core can be translated periodically into all cores. There can therefore be at most $M$ sites in one core. Indeed, the Voronoi cells of the repeated configuration are bounded polygons containing radius-$1/2$ disks. In a sufficiently large period quotient the diagram is a cell decomposition of the torus. Thus $V-E+F=0$ and $3V\le2E$, giving mean polygon side count $2E/F\le6$. One can take a sufficiently large quotient because periodicity bounds all cell diameters. The empty configuration needs no argument.

A cell with $k$ sides has area at least $k\tan(\pi/k)/4$. Move the supporting lines inward to tangency with its disk. The gaps between consecutive outward normals sum to $2\pi$ and are less than $\pi$ because the polygon is bounded. The new polygon has area $\tfrac14\sum_i\tan(\theta_i/2)$ for those gaps $\theta_i$. Apply convexity of tangent on $(0,\pi/2)$. The function $x\tan(\pi/x)$ is decreasing and convex for $x\ge3$ by differentiation, so the mean area is at least $6\tan(\pi/6)/4=\sqrt3/2$. This proves the claimed size bound.

## Lower bound on the limit and an algorithm

Translate the tiling uniformly over a fundamental parallelogram. Any fixed point survives in a core with probability $(1-M^{-1/2})^2$ by area. For some shift at least this fraction of the finite input survives. In each nonempty core we may independently take at least the fraction $a_M$ of its points. The resulting union is independent. This proves the lower bound in (1). The upper bound follows from the definition.

The endpoints can in principle be computed without a catalog of realizable penny graphs. For each $1\le m\le M$, enumerate labeled simple graphs $H$ and retain those for which the real polynomial constraints
$$
(x_i-x_j)^2+(y_i-y_j)^2\ge1\quad(i<j),\qquad
(x_i-x_j)^2+(y_i-y_j)^2=1\quad(ij\in E(H))
$$
are feasible. This finite feasibility test is decidable by quantifier elimination over real closed fields. Extra contacts are harmless. Every retained graph has independence number at least $g(m)$ because adding its extra contacts cannot increase that number. The contact graph of a minimizing configuration also occurs, so the minimum is exactly $g(m)$. For $M=t^2$ with integer $t\ge2$, both endpoints are rational and their difference is at most $(2/t-1/t^2)/3$, using a single equilateral triangle for $t\ge2$. The computation is prohibitively large. No numerical evaluation of this approximation is claimed.

## Uniform bound at every order

Use the [classical bounds](https://math.nyu.edu/~pach/publications/coincikk.pdf) $1/4\le\lambda\le6/19$ and $g(n)\le\lceil6n/19\rceil$. For $1\le n<225$,
$$
g(n)-\lambda n\le(6/19-1/4)n+18/19\le\tfrac65\sqrt n.
$$
For the last inequality check the endpoints of $1\le\sqrt n\le15$ by convexity after moving the right side to the left.

For $n\ge225$ choose $m\le n$ attaining $a_n$ and write $n=km+r$, $0\le r<m$. Then $r<n/2$. By subadditivity, the first part of (1) and induction,
$$
g(n)-\lambda n\le
(n-r)\lambda\left((1-1/\sqrt n)^{-2}-1\right)+\tfrac65\sqrt r.
$$
After division by $\sqrt n-\sqrt r$ the coefficient needed for the first term is at most
$$
(1+1/\sqrt2)\frac{6}{19}\frac{2-1/15}{(1-1/15)^2}<\tfrac65.
$$
Here $(2-x)/(1-x)^2$ increases on $[0,1)$, completing the induction. Using the same recurrence for a limsup, or summing it until the remainder is below any fixed cutoff, also gives
$$
\limsup_{n\to\infty}\frac{g(n)-\lambda n}{\sqrt n}\le(2+\sqrt2)\lambda.
$$
Indeed, above the cutoff the coefficient after division by each decrease in square root is bounded by $(1+1/\sqrt2)\lambda(2-x)/(1-x)^2$ with $x$ the inverse square root of the cutoff. The decreases telescope and the terminal cost is bounded in terms of the cutoff. First let $n$ and then the cutoff go to infinity.
