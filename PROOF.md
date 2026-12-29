# A sharp lattice-window constant for Erdős problem 1087

**aperezlillo · Partial result**

Let $D(P)$ count unordered four-element subsets of a finite planar set $P$ with a repeated distance among the six pairs. In particular, two pairs sharing a point count. Let $f(n)$ be the maximum of $D(P)$ over all planar sets of $n$ points.

**Theorem.** Fix any full planar lattice $L$ and compact convex body $K$ with interior. Put $P=L\cap tK$, $n=|P|$. As $t\to\infty$,

$$
D(P)= c(L,K)n^3\log n+O_{L,K}(n^3),
\qquad
c(L,K)\le \frac{3\sqrt3}{\pi}\left(\frac38-\frac{2}{3\pi^2}\right)=:c_*.
$$

The logarithm is natural. Equality in the coefficient bound holds exactly for a triangular lattice up to similarity and a disk. Consequently $f(n)\ge c_* n^3\log n-O(n^3)$ for all sufficiently large $n$, with $c_*=0.5085224148\ldots$. The theorem does not bound $f(n)$ from above.

## 1. Two continuous integrals

Scaling the lattice and the body separately only rescales the plane and reparametrizes $t$. Normalize each to covolume or area one respectively. Then $n=t^2+O_{L,K}(t)$ by counting boundary cells. Write $w=1_K$. For rotations $R$ about the origin define

$$
A(R)=\int w(c)w(c+x)w(c+Rx)\,dc\,dx,
$$

$$
B(R)=\int w(c)w(c+x)w(d)w(d+Rx)\,dc\,dd\,dx.
$$

All variables here are planar and the integrals are over their whole spaces. Write $\langle\cdot\rangle$ for normalized angular average. Both functions are Lipschitz. Indeed, $x$ is bounded by the diameter of $K$, and changing $R$ by an angle $\delta$ changes the last factor only when its argument lies within $O_K(|\delta|)$ of the boundary. This strip has area $O_K(|\delta|)$ by convexity, and the remaining variables range over bounded regions.

We will prove

$$
c(L,K)=C_L\left(\tfrac12\langle A\rangle+\tfrac18\langle B\rangle\right).
$$

## 2. Rotations of lattice vectors

Call $L$ rational up to scale if the squared length form in a lattice basis is a real multiple of a rational form. Otherwise its three coefficients span a space of dimension at least two over the rationals. Expanding in a rational vector-space basis of this span gives at least two independent quadratic forms with rational coefficients. If lattice vectors $x,y$ have equal length, each of these forms takes the same value at $x,y$. For fixed $x\ne0$, one can choose a form $Q$ independent of squared length. Then $y$ lies on the zero set of the nonzero homogeneous quadratic $Q(y)-Q(x)|y|^2/|x|^2$, hence on at most two lines through zero, and on a fixed circle. Thus there are at most four choices. This case will give $C_L=0$.

In the rational case identify the plane with the complex numbers. Up to similarity the lattice has basis $1,\omega/a$, where
$$
\omega=(b+i\sqrt\Delta)/2,\qquad \Delta=4ac-b^2>0,
$$
and the primitive integral length form up to scale is $aX^2+bXY+cY^2$, $a>0$. Multiplication by $\omega$ has matrix
$\left(\begin{smallmatrix}0&-c\\a&b\end{smallmatrix}\right)$ in this basis. For rational $u,v$, multiplication by $u+v\omega$ has integral matrix precisely when $u,v$ are integers, since $\gcd(a,b,c)=1$.

The rotation taking one nonzero lattice vector to another of equal length is a unit-modulus element $r$ of $\mathbb Q(i\sqrt\Delta)$. Conversely each such element acts by a rational matrix, so some nonzero lattice vector maps into the lattice. These rotations are parametrized by

$$
r=z/\bar z,\qquad z=x+y\omega,\qquad x,y\in\mathbb Z,\quad \gcd(x,y)=1
$$

with just the identification $(x,y)\sim(-x,-y)$. Indeed take initially $z=1+r$ or, for $r=-1$, $z=i\sqrt\Delta$, then clear denominators and divide by the common factor. Two parameters for the same rotation differ by a real element of this field, hence a rational factor.

For the matrix $R$ of such a rotation in lattice coordinates let $M_R=L\cap R^{-1}L$ and $h_R=[L:M_R]$. Then $h_R$ is the least positive integer $h$ with $hR$ integral. To see this, for this least denominator the entries of $hR$ have gcd one (a common prime would divide its determinant $h^2$, hence $h$). Its Smith form is $\operatorname{diag}(1,h^2)$, so imposing $hR v\equiv0\pmod h$ on integral coordinates has index $h$.

Write $N=|z|^2=x^2+bxy+ac y^2$, $\ell=2x+by$. Since $r=z^2/N=\ell z/N-1$ and the coordinates of $z$ are coprime,

$$
h_R=N/g,\qquad g=\gcd(N,\ell),\qquad g\mid\Delta.
$$

The last assertion follows from $4N=\ell^2+\Delta y^2$ and $\gcd(y,N)=1$.

## 3. Angular counting with the index cutoff

For fixed Lipschitz $F$ we claim

$$
\sum_{h_R\le H}F(R)=C_L H\langle F\rangle+O_{L,F}(\sqrt H\log(2H)),
\qquad C_L=\frac{\pi}{\zeta(2)\sqrt\Delta}\,\mathbb E g.
$$

Here $g$ on the right is $\gcd(N,\ell,\Delta)$ on uniformly chosen primitive residue pairs modulo $\Delta$ (no prime dividing $\Delta$ divides both entries). In each such class, the cutoff in the $z$-plane is a disk of radius $\sqrt{gH}$, the angle of $R$ is $2\arg z$, and the Jacobian from $(x,y)$ to $z$ is $\sqrt\Delta/2$.

For detail, in any fixed residue class the sum of the angular weight over a disk of radius $U\ge1$, excluding the origin, differs from its integral divided by the residue lattice covolume by $O_{L,F}(U+1)$. Tiling by bounded cells gives this error for boundary cells and cells near zero. In the annulus $j\le |z|<j+1$ the $O_L(j+1)$ cells farther from zero have oscillation $O_{L,F}(1/j)$ for large $j$. To impose coprimality use Möbius inversion over common divisors $m$ coprime to $\Delta$. After dividing by $m$ the class changes by a unit and the radius becomes $U/m$. Only $m\ll_L U$ contribute. The accumulated error is $O_{L,F}(U\log(2U))$ and extending the main sum in $m^{-2}$ to infinity costs $O_{L,F}(U)$. Thus each primitive class has planar coordinate density
$$
\Delta^{-2}\prod_{p\nmid\Delta}(1-p^{-2})
=\frac{1}{\zeta(2)\,\#\{\text{primitive classes}\}}.
$$
Summing the disk integrals and dividing by two for the sign proves the claim. Partial summation gives

$$
\sum_{h_R\le H}\frac{F(R)}{h_R}
=C_L\langle F\rangle\log H+O_{L,F}(1).
$$

### Maximizing the arithmetic factor

The Chinese remainder theorem splits $\mathbb E g$ into local factors. For $p^v\parallel\Delta$ odd, $1\le e\le v$, divisibility of $g$ by $p^e$ is equivalent to $\ell\equiv0\pmod{p^e}$. The coordinate $y$ must be a unit and $x$ is then determined modulo $p^e$. Among primitive pairs the probability is $p^{1-e}/(p+1)$. Summing these probabilities weighted by $p^e-p^{e-1}$ and adding one gives the factor
$$
1+v(p-1)/(p+1).
$$

For even $\Delta$, $b$ is even. Set $X=x+by/2$, $d=\Delta/4$, $v=v_2(d)$. Then $N=X^2+dy^2$, $\ell=2X$. Modulo two exactly one of the three primitive pairs in $(X,y)$ gives even norm. For $2\le e\le v+2$, divisibility by $2^e$ requires $2^{e-1}\mid X$, hence $y$ odd and $2^e\mid X^2$. Thus it is possible exactly for $e\le v$, when the probability is $2^{2-e}/3$. The factor at two is
$$
4/3+(2/3)\max(v-1,0).
$$

Divide each factor by the square root of the corresponding prime power in $\Delta$. For odd $p$ the resulting ratio is decreasing in $v\ge1$, since the ratio of successive numerators is at most $(3p-1)/(2p)<\sqrt p$. Its value at $v=1$ is $2\sqrt p/(p+1)\le\sqrt3/2$. For two the ratio is at most $2/3$ by the displayed formula (for $v\ge1$, $v+1\le 2\cdot 2^{v/2}$). Since $\Delta\ge3$, the maximum is attained at $\Delta=3$, realized by the triangular lattice. Thus $C_L\le 3\sqrt3/\pi$.

## 4. Counting ordered witnesses

Let $T$ count ordered triples $(c,p,q)$ in $P$ with $|p-c|=|q-c|>0$, allowing $p=q$. Let $E$ count ordered quadruples $(c,p,d,q)$ in $P$ with $|p-c|=|q-d|>0$, allowing coincidences between the two pairs. For irrational length form up to scale the four-choice bound gives $T=O(n^2)$ and $E=O(n^3)$.

In the rational case, each witness has a unique rotation $R$ carrying its first displacement $x$ to its second. In the original covolume-one normalization, $M_R$ has covolume $h_R$. Its shortest nonzero vector has length comparable to $\sqrt{h_R}$ with constants depending on $L$. Indeed $M_R$ is stable under multiplication by $\omega$, which commutes with $R$. For $v\in M_R\setminus\{0\}$ the parallelogram of $v,\omega v$ has area $|\operatorname{Im}\omega|\,|v|^2\ge h_R$. The opposite bound for a shortest vector follows by disk packing. Such a vector is primitive in $M_R$ and extends to a basis. Subtract a multiple of it from the second vector to reduce the parallel component to at most half the first length. The perpendicular component is $h_R/|v|$. Thus a fundamental cell has diameter $O_L(\sqrt{h_R})$.

Consequently only $h_R\le H=C_{L,K}'t^2$ can occur, since $|x|\le t\operatorname{diam}K$. For each such rotation the domain of the integral $A$ or $B$ dilated by $t$ is counted in the product lattice with $x\in M_R$ and the other variables in $L$. In dimension $m=4$ or $6$ this gives
$$
\frac{t^m}{h_R}F(R)+O_{L,K}\left(\frac{t^{m-1}}{\sqrt{h_R}}\right),
\qquad (m,F)=(4,A)\text{ or }(6,B).
$$
Indeed the domains are convex, uniformly bounded before dilation, and contain a common ball about a point with $x=0$ and all base points in the interior. A boundary strip of thickness $s=O_{L,K}(\sqrt{h_R})=O_{L,K}(t)$ therefore has volume $O_{L,K}(t^{m-1}s)$ by comparison with inner and outer homothetic copies centered at that point. Divide by the cell volume $h_R$. Removing $x=0$ costs $O_{L,K}(t^{m-2})$ per rotation, absorbed in the error.

The counting estimate of Section 3 with $F=1$ gives $\sum_{h_R\le H}h_R^{-1/2}=O_L(\sqrt H)$. Summing and using $\log H=\log n+O_{L,K}(1)$ yields
$$
T=C_L\langle A\rangle n^2\log n+O_{L,K}(n^2),\qquad
E=C_L\langle B\rangle n^3\log n+O_{L,K}(n^3).
$$

## 5. From witnesses to distinct four-sets

A witness is an unordered pair of different edges of equal length. Adjacent edges on three distinct vertices yield $(n-3)(T-n(n-1))/2$ incidences with four-sets, by adding an arbitrary fourth point. Disjoint edges yield $E/8+O(n^3)$ incidences after discarding all tuples with a repeated point.

Four-sets with multiple witnesses contribute only $O_{L,K}(n^3)$ excess, since the multiplicity is bounded by 15 and the following cases cover them.

* Two adjacent-edge witnesses on the same triple force an equilateral triangle. There are $O(n^2)$ such triples and at most $n$ choices of a fourth point.
* If an adjacent-edge witness is present and the other witness uses the fourth vertex, fix the first triple in $O(T)$ ways. The fourth vertex lies on a circle with prescribed center and radius or a perpendicular bisector line. A circle of radius at most $t\operatorname{diam} K$ or a line inside $tK$ contains $O_{L,K}(1+t)$ lattice points by minimum separation. This costs $O_{L,K}(n^{5/2}\log n)$.
* Two distinct disjoint-edge matchings force the fourth point onto two circles of different centers once three vertices are fixed. There are at most two choices.

Hence $D(P)=nT/2+E/8+O_{L,K}(n^3)$ as required.

## 6. Maximizing the window factor

Let $K^*$ be the equal-area centered disk. Both integrals are maximized at $K^*$ for each $R$. In $A$ put $u=c+x$, so the third argument is $Ru+(I-R)c$. For $R\ne I$, the changes of variables $v=Ru$, $s=(I-R)c$ are similarities. Apply the Riesz rearrangement inequality to the three indicator functions of the transformed sets at $v,s,v+s$. Their rearrangements are precisely the corresponding transformed disks, with the same Jacobian. At $R=I$ the integral is area squared. In $B$ put $u=c+x$, then rotate $u,c$ together by $R$. The four factors now have arguments $Rc,Ru,d,d+Ru-Rc$ with the first two indicators of $RK$. The Brascamp–Lieb–Luttinger rearrangement inequality for scalar linear combinations of planar variables gives the disk bound.

For evaluation first use a disk of radius one, area $\pi$. Its overlap area at separation $s\in[0,2]$ is
$$
J(s)=2\arccos(s/2)-(s/2)\sqrt{4-s^2}.
$$
Thus $J(2\sin v)=\pi-2v-\sin(2v)$ on $[0,\pi/2]$. For fixed $c$, the two conditions on $x$ in $A$ cut disks with center separation $2|c|\,|\sin(\theta/2)|$ at rotation angle $\theta$. Averaging gives
$$
\langle A\rangle=4\int_0^{\pi/2}\int_0^1 rJ(2r\sin v)\,dr\,dv
=4\int_0^1 \sqrt{1-u^2}J(2u)\,du
=\pi^2/2.
$$
The second step uses $u=r\sin v$, integrating $\csc^2 v$ from $\arcsin u$ to $\pi/2$. The last step uses $u=\sin v$ and integrates $4\cos^2 v\,(\pi-2v-\sin(2v))$. Likewise
$$
\langle B\rangle=2\pi\int_0^2 sJ(s)^2\,ds
=2\pi\int_0^\pi \sin u\,(\pi-u-\sin u)^2\,du
=\pi^3-16\pi/3,
$$
using $s=2\sin(u/2)$. Scaling to area one divides these values by $\pi^2$ and $\pi^3$ respectively. This proves the claimed coefficient. For arbitrary large integer $n$, take the triangular lattice and area-one disk with $t=\sqrt n-C$ for a sufficiently large fixed $C$. Its point count is at most $n$ and differs from $n$ by $O(\sqrt n)$. Adding arbitrary distinct points preserves all old four-sets and gives the stated lower bound.

## 7. Equality and an independent normalization check

The prime-power bounds in Section 3 force $\Delta=3$ in the equality case. Then $b$ is odd and multiplication by $\omega-(b-1)/2=e^{i\pi/3}$ preserves the lattice. For a shortest vector $v$, it and its $60^\circ$ rotation generate the lattice. Otherwise subtracting nearest-integer combinations of this pair from a vector in another coset gives a nonzero lattice vector of length at most $\sqrt3\,|v|/2$.

Since the deficits in both rearrangements are continuous and nonnegative, equality also forces equality in the rearrangement for $A$ at every angle. At $\theta=\pi/3$ the three sets $RK,(I-R)K,K$ have the same area, so their rearranged radii satisfy the strict triangle inequalities. [Burchard's equality theorem, Theorem 1](https://www.math.utoronto.ca/almut/preprints/riesz.pdf), makes them translates of the same ellipse up to null sets. Taking closures of the interiors removes the null-set qualification for convex bodies. Thus the centered ellipse is invariant under a rotation by $60^\circ$ and must be a disk. Conversely translating the window does not change $A$ or $B$. $\square$

For clarity there is a discrepancy with the coefficient in [Lu and Meng, Appendix B, Theorem B.3](https://cdm.ucalgary.ca/article/download/76744/58629/272969). For the square lattice and a disk of radius $\sqrt N$ they display $4\pi^2-8\pi+16$ as the coefficient of $N^3\log N$ in the ordered second distance energy. Sections 3–6 above give $4\pi^2-64/3$ instead, because $C_L=4/\pi$ and $n=\pi N+O(\sqrt N)$. We give a separate check that uses no angular equidistribution.

For each nonzero displacement of squared length $m\le4N$, the number of ordered pairs with that displacement is $NJ(\sqrt{m/N})+O(\sqrt N)$ uniformly. Tile the overlap of the two disks by unit cells, using the boundary length bound for the error. Let $r_2(m)$ count the integer displacements of that squared length. Then the ordered energy for positive distances is

$$
E=N^2\sum_{1\le m\le4N}r_2(m)^2 J(\sqrt{m/N})^2+O(N^{5/2}\log N).
$$

Indeed the squared error and cross term are bounded in total by $O(N^{3/2}\sum_{m\le4N}r_2(m)^2)$. By their Lemma B.1, $\sum_{1\le m\le u}r_2(m)^2\sim4u\log u$. Applying this to each interval of a fixed subdivision of $[0,4]$ after scaling by $N$, then using continuity of the weight and refining the subdivision, yields

$$
\lim_{N\to\infty}\frac{E}{N^3\log N}
=4\int_0^4 J(\sqrt s)^2\,ds
=\frac{4}{\pi}\left(\pi^3-16\pi/3\right).
$$

The last step is the unit-radius $B$ integral from Section 6. Including zero distances adds only $n^2$. The four-set result does not rely on Theorem B.3.
