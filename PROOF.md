# Four arbitrary parallel lines in the orchard problem

**aperezlillo · 31 December 2026 · Additional partial result on Erdős #669**

Let $n$ distinct points lie on four distinct parallel lines in the real plane. There is no assumption on spacing along the lines or on the four offsets. Let $T$ count the lines meeting every one of the four supporting lines in a selected point.

**Theorem.** For all such configurations,

$$
 T\le \frac{2-\sqrt 2}{16}\,n^2+5.
$$

The number of lines containing exactly four points, or at least four, is at most the right side plus four. The arithmetic-column construction in the [companion note](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/2ac4cfaf08f3590d2b0a49de7214a24101c850cb/PROOF.md) gives $\lfloor n^2/28+1/2\rfloor$ transversals from $n=42$ onward. This leaves a factor $7(2-\sqrt2)/4<1.026$ between leading constants. The present note does not determine the sharp constant or establish existence of the normalized limit for arbitrary gaps. It gives the optimal leading constant for a fractional relaxation using just the order constraints described below. The [supplement](INTEGRAL.md) proves that the limsup for binary arrays is strictly smaller, without giving a numerical improvement.

## 1. An order relaxation

Rotate the supports to vertical lines, ordered from left to right. A transversal is determined by its heights on the first and third lines. If their selected heights in increasing order have cardinalities $A,B$, index these pairs by cells of an $A$-by-$B$ rectangular array. The height on the second line is a linear combination with two positive coefficients. The height on the fourth is a linear combination with a negative first coefficient and a positive second coefficient. Write $C,D$ for the cardinalities on the second and fourth lines.

Place a one at a cell if both other heights occur, zero otherwise. For any chain of cells weakly increasing in both indices, the ones give distinct second heights. For a chain with one index weakly increasing and the other weakly decreasing, the ones give distinct fourth heights. Consequently the following relaxation includes all transversal patterns. Give cells weights in $[0,1]$ so that every chain of the first kind has total weight at most $C$, and every chain of the second kind has total weight at most $D$. Write $W$ for their sum. We prove the stronger bound

$$
 W\le\frac{2-\sqrt2}{4}(A+B)(C+D)+5. \tag{1}
$$

The case of empty supports is trivial. By interchanging the two array axes suppose $A\ge B>0$. Put $a=A/2$, $b=B/2$. By summing along the $B$ rows we have $W\le B\min(C,D)\le b(C+D)$. This proves (1) if $b/a\le\sqrt2-1$. For every positive aspect ratio we shall prove

$$
 W\le(a+b-r)(C+D)+
 \frac b{2(r-a)}+\frac a{2(r-b)},\qquad r=\sqrt{a^2+b^2}. \tag{2}
$$

Indeed $r\ge(a+b)/\sqrt2$ and the two error terms add to $(r+a)/(2b)+(r+b)/(2a)<5$ when $\sqrt2-1<b/a\le1$.

## 2. Two monotone functions

Tile $[-a,a]\times[-b,b]$ by the array of closed unit cells. We seek a function $F$ increasing in both coordinates, and a function $G$ increasing in the first coordinate and decreasing in the second. All monotonicity here is weak. Write $w_F(R)$ for the oscillation of $F$ on a cell $R$, and similarly for $G$.

For a real value strictly between the minimum and maximum of $F$ on a cell, mark that cell. At a fixed value no two marked cells are **strictly** increasing in both indices. Indeed the northeast corner of the earlier cell would be coordinatewise below the southwest corner of the later one. Thus all marked cells form a chain of the second kind, sorting ties in the first index by decreasing second index. The corresponding statement for $G$ uses the first kind of chain. Integrating over the values gives, for weights $w(R)$,

$$
 \sum_R w(R)(w_F(R)+w_G(R))
 \le D\operatorname{osc}(F)+C\operatorname{osc}(G). \tag{3}
$$

We construct $F,G$ of oscillation $\lambda$ each, where $\lambda=a+b-r$, with the sum of their oscillations on each cell at least one up to summable errors.

## 3. Construction in the first quadrant

Define $f(0)=g(0)=0$ and for $0\le x\le a$, $0\le y\le b$ put

$$
 f'(x)=\frac{[b^2-(r-x)^2]_+}{2x(r-x)^2},\qquad
 g'(y)=\frac{[a^2-(r-y)^2]_+}{2y(r-y)^2},
$$

using zero at the origins. Thus $f$ vanishes through $r-b$ and $g$ through $r-a$. On $r-b\le x\le a$ set

$$
 k(x)=\frac{b^2-(r-x)^2}{2x(r-x)}.
$$

By $r^2=a^2+b^2$,

$$
 1-k(x)=\frac{a^2-x^2}{2x(r-x)},\qquad
 k'(x)=\frac{k(x)}{r-x}+\frac{1-k(x)}x=f'(x)+g'(r-x).
$$

Thus $k$ increases from zero to one. In particular $f'$ and, by symmetry, $g'$ are nondecreasing. Integrating the last identity gives $p+q=1$ for $p=g(b), q=f(a)$, and

$$
 k(x)=p+f(x)-g(r-x). \tag{4}
$$

First define on the whole quadrant of the rectangle

$$
 V_0(x,y)=x(p-g(y))+\int_0^x f(u)\,du,\qquad
 U_0(x,y)=y(q-f(x))+\int_0^y g(v)\,dv .
$$

Use $V=V_0,U=U_0$ when $x+y\le r$. There

$$
 (V_0)_x=p+f(x)-g(y)\ge y f'(x)=|(U_0)_x|.
$$

For $x\le r-b$ this follows from $p\ge g(y)$. Otherwise the two sides agree at $y=r-x$ by (4), and decreasing $y$ can only help. The symmetric inequality is $(U_0)_y\ge |(V_0)_y|$. Also $(V_0)_x+(U_0)_y=1$.

On $x+y=r$ the two inequalities are equalities. Along this segment, parametrized by $x$, the derivatives of $V_0,U_0$ are respectively $1,-1$. At $(a,r-a)$ we have $U_0=0$ and

$$
 V_0= a-\int_0^a x f'(x)\,dx=a-(r-b)=\lambda,
$$

since the integral equals $[b^2/(r-x)-x]_{r-b}^a/2=r-b$. The formula

$$
 V=\frac{\lambda+x-y-a+b}{2},\qquad U=\lambda-V
 \quad(x+y\ge r)
$$

therefore fits continuously and satisfies the same derivative inequalities.

Extend both $V,V_0$ oddly in $x$ and evenly in $y$, and both $U,U_0$ evenly in $x$ and oddly in $y$. Then

$$
 F=(V+U)/2,\qquad G=(V-U)/2
$$

have the required monotonicities by the derivative inequalities on each piece and continuity across their boundaries. Their oscillations are $\lambda$ each by evaluating opposite corners of the rectangle.

## 4. Discretization

For a cell $R=I\times J$ with center $(x,y)$, reflect about the axes to assume $x,y\ge0$. This preserves the sum of the two oscillations, since a reflection interchanges $F,G$ up to signs. Denote the four corners by NE, NW, SE, SW. The sum is

$$
 F(\mathrm{NE})-F(\mathrm{SW})+
 G(\mathrm{SE})-G(\mathrm{NW}). \tag{5}
$$

If $x+y>r$, the center has both coordinates positive. A positive center coordinate is at least $1/2$ since $A,B$ are integers. The corners SE and NW are therefore in the first quadrant with coordinate sum $x+y>r$. The outer formula gives $G(\mathrm{SE})-G(\mathrm{NW})=1$, which suffices.

Suppose $x+y\le r$. In (5) we may replace $V,U$ by $V_0,U_0$ for a lower bound. To check this when $x,y>0$, only NE can be outside the inner region. In the outer region of the first quadrant $(V_0+U_0)_y=q+g(y)-f(x)-xg'(y)\le0$, by comparing to equality at $x=r-y$. Thus $V_0+U_0\le\lambda=V+U$ there. When $x=0$ and $y>0$, the additional possible outside corner is NW, and $-G(\mathrm{NW})=F(\mathrm{NE})$ by reflection. When $y=0$ and $x>0$ the additional term is $G(\mathrm{SE})=F(\mathrm{NE})$. If both vanish all four terms agree by symmetry. This proves the replacement in every case.

Put $f_e(t)=f(|t|)$ and $g_e(t)=g(|t|)$. For a unit interval $I=[u,u+1]$ and a function $h$ write

$$
 E_I(h)=\tfrac12(h(u)+h(u+1))-\int_I h(t)\,dt .
$$

Inserting $V_0,U_0$ into (5) and grouping differences along the two horizontal and the two vertical sides gives exactly

$$
 1-E_I(f_e)-E_J(g_e).
$$

Both even functions are convex. For either such function,
$0\le E_I(h)\le(h'(u+1)-h'(u))/8$. Integrate the derivative against $t-u-1/2$ and bound it by the endpoint derivatives on the two halves. These errors telescope in each coordinate. Since $f'(a)=1/(r-a)$ and $g'(b)=1/(r-b)$, the sum of all errors is at most

$$
 \frac{2B f'(a)+2A g'(b)}8
 =\frac b{2(r-a)}+\frac a{2(r-b)}.
$$

Using $0\le w(R)\le1$ with (3) proves (2). Finally $(A+B)(C+D)\le n^2/4$ proves the theorem.

## 5. Sharpness for the relaxation

Take $A=B=C=D=2t$ with $t$ a positive integer. Give each cell centered in $|x|+|y|\le\sqrt2\,t$ weight $2t/(2\sqrt2\,t+1)$, and all other cells weight zero. Along a chain of the first kind the sum of center coordinates increases by at least one per step, and along a chain of the second kind their difference increases by at least one after choosing its orientation. Each chain therefore has at most $2\sqrt2\,t+1$ positive entries. This assignment is feasible.

The number of centers in the clipped square is its area up to $O(t)$ by a unit-width boundary estimate. The area is $4t^2-2(2-\sqrt2)^2t^2$. Multiplying by the weight and dividing by $(8t)^2$ gives the limiting ratio $(2-\sqrt2)/16$. Consequently a proof reaching $1/28$ for arbitrary parallel supports must exploit additional information, such as integrality or the actual linear relations among levels.
