# A strict asymptotic gap for zero-one chains

**aperezlillo · 31 December 2026 · Supplement to [Four arbitrary parallel lines](PROOF.md)**

Use the notation of the accompanying note. Let $\gamma=(2-\sqrt2)/16$. The unrestricted gaps on the four supports give a zero-one array, whereas the sharpness example of §5 of that note is fractional.

**Theorem.** There is an absolute $\epsilon>0$ such that every zero-one array satisfying the two chain constraints, with $A+B+C+D=n$ sufficiently large, has
$W\le(\gamma-\epsilon)n^2$.

This gives a strict improvement for four arbitrary parallel supports, but does not quantify the improvement or reach $1/28$.

## 1. Saturation forces a constant central density

Suppose along a sequence $n\to\infty$ we have $W/n^2\to\gamma$. The product inequality (1) of the companion note requires $(A+B)/n,(C+D)/n\to1/2$. As before assume $A\ge B$. Since $W\le AB$ we have $A,B=\Omega(n)$. Thus the error in (2) is bounded. The proof of (2) works for all positive aspect ratios, with its displayed error. Equality at leading order forces $r/(a+b)\to1/\sqrt2$, hence $A/n,B/n\to1/4$. Put $t=n/8$. The scaled array rectangle tends to $[-1,1]^2$ when all coordinates are divided by $t$. Write

$$
 \Omega=\{(x,y): |x|<1,\ |y|<1,\ |x|+|y|<\sqrt2\}.
$$

Let $w_{ij}\in\{0,1\}$ be the array entries. Rows and columns are indexed by coordinates increasing to the right and upwards. Define two longest-path functions by the recurrences

$$
 P_{ij}=w_{ij}+\max(P_{i-1,j},P_{i,j-1}),\qquad
 Q_{ij}=w_{ij}+\max(Q_{i-1,j},Q_{i,j+1})
$$

with missing predecessors assigned zero. We have $0\le P\le C$, $0\le Q\le D$ by the two chain constraints. If an edge points from a predecessor cell to its successor, define its slack as the increment of the respective function minus the weight in the successor. All slacks are nonnegative integers.

**Claim.** In every closed rectangle inside $\Omega$ the sum of all internal slacks of either recurrence is $o(t^2)$.

To prove this, use the unscaled functions $F,G$ of the companion note. For $P$, give the edge arriving from the west the decrease of $G$ up the west side of its target cell, and the edge arriving from the south the increase of $G$ along the south side. Allow inflows at the outer boundary and matching outflows at the opposite boundary. Both incoming and outgoing totals at each cell equal $G(\mathrm{SE})-G(\mathrm{NW})=w_G(R)$. The total boundary inflow is the oscillation $\lambda$ by telescoping. Multiplying the recurrence increments by their edge weights and summing cancels all interior terms. The result is a sum of boundary outflows times the terminal values, at most $\lambda C$. Therefore the weighted slack is bounded by

$$
 \lambda C - \sum_R w(R)w_G(R).
$$

For $Q$, use the increases of $F$ up the west side and along the north side. The analogous bound is $\lambda D-\sum_R w(R)w_F(R)$. The two nonnegative bounds add to at most $\lambda(C+D)-W+O(1)=o(t^2)$ by the cell estimates of §4 and the assumed equality at leading order.

On each compact subrectangle inside $\Omega$, the four quantities $F_x,F_y,G_x,-G_y$ are bounded below by a common positive constant for all large orders. Indeed the formulas are invariant under simultaneous scaling of coordinates and side lengths for these derivatives, and depend continuously on the scaled parameters there. At $a=b=1$ the inequalities $(V_0)_x\ge |(U_0)_x|$ and $(U_0)_y\ge |(V_0)_y|$ are strict in the interior. For instance if $f'(x)>0$ strictness follows by decreasing $y$ below $r-x$, and otherwise by $g(y)<g(1)$ in the first quadrant. Reflection gives the other quadrants and continuity gives the same strict inequalities on the axes directly from the formulas. Thus every internal edge under consideration has weight bounded away from zero, proving the claim.

Regard the entries $w_{ij},P_{ij}/t,Q_{ij}/t$ as functions constant on cells in the scaled coordinates, extended by zero to a fixed larger square. Pass to a subsequence converging weak-star in $L^\infty$ to $\rho,P_*,Q_*$, respectively. Such a subsequence exists by boundedness and separability of $L^1$. The density $\rho$ is in $[0,1]$ and vanishes outside $[-1,1]^2$ up to null sets. In $\Omega$ we have, in distributions,

$$
 \partial_x P_*=\partial_y P_*=\partial_x Q_*=-\partial_y Q_*=\rho .
 \tag{6}
$$

For example, the backwards horizontal difference quotient of the scaled $P$ is the cell weight plus its incoming horizontal slack. On every compact subrectangle the slack term tends to zero in $L^1$ by the claim, since each cell has area $1/t^2$. Against smooth test functions the difference quotient converges in distributions to the corresponding derivative by shifting the test function. The other three identities follow the same way, using a downward difference for $Q$.

Commuting the two derivatives of $P_*$ gives $\partial_x\rho=\partial_y\rho$ and commuting those of $Q_*$ gives $\partial_x\rho=-\partial_y\rho$. Therefore $\rho$ is constant almost everywhere in the connected open set $\Omega$, say $\rho=u$. Also $P_*=u(x+y)+c_1$ and $Q_*=u(x-y)+c_2$ there.

## 2. Integrality forces three possible densities

In a fixed closed rectangle $K$ of positive area strictly inside $\Omega$, the scaled $P,Q$ converge uniformly to the just obtained affine functions, using their respective monotonicities. To justify this, enclose each evaluation point between two small axis-parallel squares lying respectively below and above it in the appropriate coordinate order. The averages on these squares converge to the averages of the affine limit by weak-star convergence. This gives convergence at each point. A finite sufficiently fine mesh in a slightly larger rectangle then gives uniform convergence by the same monotone bounds and continuity of the limit.

Take a rectangle of cell centers tending to $K$ and interpolate the values $(P/t,Q/t)$ piecewise affinely on the elementary squares between centers, using the diagonal from northwest to southeast. Denote the two interpolants by $p_t,q_t$. We have

$$
 \int -\det D(p_t,q_t) \longrightarrow 2u^2 |K|.
 \tag{7}
$$

Indeed by summing the signed area identity on the triangles, the left side equals $-\oint p_t\,dq_t$ around the rectangle counterclockwise. The total variations of $q_t$ on the four sides are uniformly bounded by monotonicity and boundedness. Thus the first factor can be replaced by its affine limit at a cost tending to zero. Integration by parts on the closed boundary then permits replacement of the second factor as well, since the first limit is affine. The limiting integral is the signed area for (6), with the indicated minus sign.

The negative determinant is nonnegative on every triangle, since $p_t$ increases along both coordinate directions and $q_t$ increases to the right and decreases upwards. These signs follow from the two axis-parallel edges of each triangle. All but $o(t^2)$ elementary squares have zero slack on all four sides in both recurrences, by the claim and integrality. Write the four cell weights at the corners of such a square as $a,b,c,d$ in the order SW, SE, NW, NE. The two paths from SW to NE for $P$ yield $b=c$. The two paths from NW to SE for $Q$ give $a=d$.

On the southwest triangle the negative determinant equals $b(a+c)$, because the two gradient vectors are $(b,c)$ and $(b,-a)$. On the northeast triangle it is $d(b+d)$, from $(d,d)$ and $(d,-b)$. Hence the mean negative determinant on the square equals $(a+b)^2/2=2m^2$, where $m=(a+b)/2$ is the average weight on its four corners. Since $m\in\{0,1/2,1\}$,

$$
 2m^2\ge m,\qquad 2m^2\ge 3m-1 .
$$

The average of these corner means over the squares tends to $u$. This follows by counting each interior center four times and using weak-star convergence on $K$, with a boundary strip of vanishing area. Removing the exceptional squares changes the averages of bounded quantities by $o(1)$. Their contributions to the determinant can be dropped for a lower bound. Combining with (7) gives

$$
 2u^2\ge u,\qquad 2u^2\ge 3u-1.
$$

It follows that $u$ is zero, one half, or one.

## 3. Excluding all three densities

The area of $\Omega$ is $L=4-2(2-\sqrt2)^2=8(\sqrt2-1)$. The total limiting mass is $M=64\gamma=4(2-\sqrt2)$. We have $4-L<M<L$. Thus $u=0$ and $u=1$ are impossible. If $u=1/2$, the identity $M=L/2+(4-L)$ forces $\rho=1$ almost everywhere in all four outside triangles.

This last option uses too much of the available chain length. To see it, pass to limits $C/t\to c$ and $D/t\to d$ by another subsequence, so $c+d=4$. Throughout the open square, without requiring equality of the slacks outside $\Omega$, the same difference-quotient argument gives $\partial_xP_*,\partial_yP_*\ge\rho$ in distributions. Smooth both sides by a nonnegative compactly supported mollifier of radius $\eta$. Along the diagonal from $(-1+2\eta,-1+2\eta)$ to $(1-2\eta,1-2\eta)$ the derivative in the parameter $s$ at $(s,s)$ of the smoothed $P_*$ is at least twice the smoothed density. The smoothed $P_*$ takes values in $[0,c]$. Letting $\eta\downarrow0$, the smoothed density tends to $1/2$ for $|s|<1/\sqrt2$ and to one for $1/\sqrt2<|s|<1$, since the density is locally constant almost everywhere around each of these points. Integration yields

$$
 c\ge 2\left(\frac{\sqrt2}2+2-\sqrt2\right)=4-\sqrt2.
$$

Using $Q_*$ along $(s,-s)$ gives the same lower bound for $d$. This contradicts $c+d=4$. No zero-one sequence attains the fractional leading constant, so the claimed fixed gap exists.
