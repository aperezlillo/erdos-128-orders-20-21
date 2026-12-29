# A density obstruction at length eight for Erdős problem 188

**aperezlillo · 29 December 2026 · Partial result**

Let $R$ be any set in the Euclidean plane containing no two points at distance one. Color its points red and the rest blue. For $|u|=1$ write

$$
B_u=\{x:x,x+u,\ldots,x+7u\text{ are all blue}\}.
$$

Let $m$ be **any translation-invariant mean** on the plane, meaning a positive normalized linear functional on bounded real functions invariant under all translations. Write $m(A)=m(1_A)$. Such means exist by amenability of abelian groups. Neither $R$ nor the $B_u$ need be measurable.

**Theorem.** For some unit direction $u$ with real algebraic coordinates,

$$
49m(R)+100m(B_u)>10.
$$

In particular, if $m(R)\le 1/5$, then $m(B_u)>1/500$ for some direction. If there are no blue eight-term unit progressions anywhere, then **every** invariant mean gives $m(R)>10/49$. Five pairwise disjoint sets each avoiding unit distance and meeting every such progression are therefore impossible, since they would have total mass greater than one in the same mean. For measurable $R$ avoiding such blue progressions, this also gives a uniform lower density greater than $10/49$ over large disks, even with moving centers. Indeed, take any sequence of disks of radii tending to infinity realizing the lower limit of area fractions. The normalized integrals on bounded measurable functions have a cluster point invariant under translations by the boundary-to-area estimate. Extend that mean positively to all bounded functions by a norm-preserving Hahn–Banach extension fixing the constant one, and average the extensions over translations using an invariant mean. The measurable values are unchanged.

The question asks for the least achievable avoidance length. This result constrains the length-eight case. It does not show that length eight is attainable or impossible.

## 1. Invariant probabilities and the spectral input

Put $E=\overline{\mathbb Q}\subset\mathbb C$, regarded as a countable discrete additive group, and $K=\{z\in E: |z|=1\}$. Define finite-dimensional distributions of binary variables $(X_z)_{z\in E}$ by evaluating the red indicators at $x+uz$ for an entire finite configuration, averaging first in $x$ using $m$, then in $u$ using an invariant mean on the abelian group $K$. These consistent finite probability tables define a Borel probability law on $\{0,1\}^E$. Translation invariance of $m$ and the invariance of the second mean give invariance under translations in $E$ and rotations in $K$. Almost surely there is no red unit pair, since the forbidden events are countably many and each has probability zero.

Write $p=\mathbb E X_0=m(R)$, and $b$ for the probability of eight blue terms starting at zero in direction one. Then $b$ is the $K$-mean of $m(B_u)$. It suffices to show $49p+100b>10$.

The function $f(z)=\mathbb E(X_0 X_z)$ is positive definite by the Gram matrix identity for translates, $K$-invariant, nonnegative, with $f(0)=p$ and $f(1)=0$. For $z\ne0$ it satisfies

$$
f(z)=\int_{[0,\infty)} J_0(t|z|)\,d\mu(t),\qquad \mu([0,\infty))\le p,
\qquad
J_0(x)=\frac{1}{2\pi}\int_0^{2\pi}\cos(x\cos s)\,ds.
$$

Here is the sole nonclassical spectral input. By Bochner's theorem on the discrete group $E$, the representing measure on its compact dual has mass $p$ and is $K$-invariant by uniqueness. The ordinary characters $z\mapsto e^{i\xi\cdot z}$ form a Borel subset, since their parametrization is continuous and injective and $\mathbb R^2$ is a countable union of compact sets. On its complement, if the mass is positive, normalize the restriction and apply [OpenAI, *The Euclidean plane is not five-colorable*, Theorem 2.3, rigidity of wild character laws](https://github.com/openai/math/blob/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/spectral.tex). This part is a multiple of Haar measure, contributing zero away from the origin. On the ordinary part, the measure on frequencies is invariant under the dense rotation subgroup $K$, hence under all rotations by continuity against bounded continuous tests. Angular averaging gives the formula with $\mu$ the pushforward under $\xi\mapsto|\xi|$. No continuity of the original coloring is used.

## 2. The local certificate

Take an 18-point triangular strip. For $i=0,\ldots,17$ put $z_i=(i\bmod 9)+\lfloor i/9\rfloor e^{i_{\rm im}\pi/3}$, where $i_{\rm im}^2=-1$ denotes the imaginary unit. A word $x$ is the vector of red indicators here. Let $L(x)$ and $H(x)$ be its first and last eight columns respectively, in row-major order. Let $e(x)$ be the number of all-blue rows across those two 8-column subwords, between zero and four.

The 23 pairs in order are $(0,0)$, $(0,j)$ for $2\le j\le8$, $(0,j)$ for $10\le j\le17$, and $(9,j)$ for $2\le j\le8$. Write $c_{ij}$ for the corresponding integers in COEFF in [check.py](check.py). Set

$$
F(x)=\sum_{(i,j)} c_{ij}\big(x_i x_j+x_{17-i}x_{17-j}\big).
$$

For every word containing no red unit pair we certify

$$
F(x)+48000000e(x)\ge19999960+V(H(x))-V(L(x)). \tag{1}
$$

To check this, form a directed edge $L(x)\to H(x)$ of weight $F(x)+48000000e(x)-19999960$ for each such word. The verifier enumerates all $2^{18}$ masks and retains 1,278 edges on 595 vertices. Starting every integer potential at zero it repeatedly lowers the head value to the tail value plus the edge weight whenever the former is larger. It finishes by directly verifying the inequalities on every edge. Thus (1) is a finite integer certificate, independent of how the coefficients were found.

By translation invariance the potential terms cancel in expectation, and $\mathbb E e=4b$. The reversal of the strip preserves all distances and is a half-turn followed by a translation. Consequently

$$
19999960\le 2\sum c_{ij} f(z_i-z_j)+192000000 b. \tag{2}
$$

## 3. Spectral certificate

For positive integer $d$, put $r_d=\sqrt d/100$. Collect coefficients $w_d$ by adding $c_{ij}$ at $d=10000|z_i-z_j|^2$ for the pairs with $i\ne j$. Additionally add the following five weights.

| $d$ | Weight |
|---|---:|
| $100^2$ | −119526327 |
| $79^2$ | 3136671 |
| $81^2$ | 15844135 |
| $85^2$ | 10582084 |
| $99^2$ | 61961481 |

The only negative additional coefficient multiplies $f(1)=0$. The other four multiply nonnegative correlations. With $C=c_{00}=34555986$ the kernel verified below is

$$
Q(t)=C+\sum_d w_d J_0(r_d t)<48990000\qquad(t\ge0). \tag{3}
$$

Hence, using the bound on the mass of $\mu$ and $48990000>C$,

$$
\sum c_{ij}f(z_i-z_j)
\le Cp+\int (Q(t)-C)\,d\mu(t)\le48990000p .
$$

Equation (2) now gives $19999960\le97980000p+192000000b$. Since $20\cdot48990000 <49\cdot19999960$ and $192000000<10\cdot19999960$, this proves the strict inequality in the theorem.

## 4. Verification of (3) on the continuum

All numerical checks use integer arithmetic. Differentiating the angular integral and integrating by parts gives $J_0''+J_0'/x+J_0=0$ on $x>0$, with $J_0(0)=1$, $J_0'(0)=0$ and $|J_0''|\le1/2$.

**Tail.** For $y(x)=\sqrt x J_0(x)$ we have $y''+(1+1/(4x^2))y=0$. Thus $y'^2+(1+1/(4x^2))y^2$ is nonincreasing. At $x=1$ it is less than one, since $3/4\le J_0(1)\le 49/64$ and $-1/2\le J_0'(1)\le-7/16$ by alternating Taylor series for the integral. Therefore $|J_0(x)|\le 1/\sqrt x$ for $x\ge1$. For $t\ge900$ each $r_dt>1$, and the code bounds

$$
Q(t)\le C+\frac{1}{30}\sum_d |w_d|r_d^{-1/2}
$$

by rounding each $r_d^{-1/2}$ upwards to a multiple of $1/100$ using fourth powers.

**Grid.** On $0\le t\le900$ the spacing is $1/64$. Since $|Q''|\le\sum_d |w_d|d/20000$, linear interpolation adds at most this bound divided by $8\cdot64^2$ to the maximum at the grid nodes. We now explain how all node errors are bounded at once.

For each $d$ change variables to $v=8t$ and put $\omega=r_d/8$, so $\omega^2=d/640000$ and $1/\omega\le11$. On each interval $v=m+u$, $m=0,\ldots,7199$, $0\le u\le1$, the code produces a degree-26 polynomial $P(u)=\sum a_j u^j/10^{32}$ with integer $a_j$. The first two coefficients carry the value and derivative at the preceding right endpoint, starting with 1 and 0 as normalized values. Thus these piecewise polynomials are continuously differentiable. The recurrence for later coefficients aims at a small ODE residual. Its accuracy need not be assumed.

Write $D=640000$, $S=10^{32}$. With absent coefficients zero, the coefficient of $u^j$ in $DS((m+u)P''+P'+\omega^2(m+u)P)$ is exactly

$$
R_j=D\left(m(j+1)(j+2)a_{j+2}+(j+1)^2a_{j+1}\right)+d(ma_j+a_{j-1}).
$$

The verifier recomputes these integers through degree 27. For $m\ge1$, dividing by $m+u\ge1$ bounds the absolute differential residual $|P''+P'/(m+u)+\omega^2P|$ by $\sum_j|R_j|/(DS)$. At $m=0$ the constant residual coefficient vanishes, so the same bound follows by canceling $u$ before bounding.

Indeed, put $e=P-J_0(\omega v)$ on each interval, with the local argument of $P$ understood. If $e''+e'/v+\omega^2e=\rho$ then

$$
\frac{d}{dv}\left(e^2+(e'/\omega)^2\right)
= -\frac{2(e')^2}{v\omega^2}+\frac{2e'\rho}{\omega^2}.
$$

It follows that the square root of the energy grows at rate at most $|\rho|/\omega$ (one may first add a positive constant under the square root and let it decrease to zero). Integrate from positive $v$ and pass to zero using the exact initial data. Thus the absolute error of the weighted sum is at most $11\,\mathrm{total}/(DS)$ at every node, where total sums $|w_d|\sum_j |R_j|$ over all intervals and indices.

The grid evaluation uses the **combined** polynomial $SC+\sum_d w_d\sum_j a_j u^j$, Horner evaluation at $u=0,1/8,\ldots,7/8$ with each division rounded upwards, and the final right endpoint. All arguments are nonnegative, so the rounding gives upper bounds regardless of coefficient signs. The last integer comparison adds the residual and interpolation allowances and tests the result against (3). This verifies the continuum inequality without relying on floating-point evaluations or an optimizer. $\square$
