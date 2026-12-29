# Eight blue terms against arbitrary packings of open half-unit disks

**aperezlillo · Companion result on Erdős #188**

**Theorem.** Let $C$ be any set of points of the plane with pairwise distances at least $2$. If the red set is contained in the union of the **open** disks of radius $1/2$ centered at the points of $C$, there is an all-blue, eight-term unit-step arithmetic progression.

No periodicity or regularity of the center set beyond separation is assumed. The distinction between open and closed disks matters in our argument. The theorem does not cover arbitrary red sets avoiding distance one.

We may enlarge the red set to the full union $R$ of the open disks. It is still unit-distance-free. Suppose for contradiction that this union meets every eight-term progression. Take a sequence of axis-parallel squares of side $L\to\infty$ with a limiting center density $\delta$, i.e., $\#(C\cap S_L)/L^2\to\delta$. Such a subsequence exists by separation. The number of centers within any fixed distance of the boundary is $O(L)$, by the disjoint unit disks around centers. Thus the red area fraction tends to $p=\pi\delta/4$.

## 1. The progression constraint forces $\delta>0.273$

Take the translation-invariant mean extending a cluster point of area averages along these squares, as in [the main proof](PROOF.md). For $0<r<1$, two red points at distance $r$ must lie in the same disk. Thus the correlation in any such direction equals

$$
f(r)=p\,H(r),\qquad
H(r)=\frac4\pi\int_r^1\sqrt{1-s^2}\,ds
\ \ge\ \frac{8}{3\pi}\sqrt{(1+r)(1-r)^3}.
$$

Indeed $H$ is the normalized overlap area of two radius-$1/2$ disks by slicing their intersection. The lower bound replaces $1+s$ by $1+r$ in the square root. Boundary errors in the area average vanish by the same separation estimate.

Use (2) and (3) of the main proof with $b=0$, keeping the contributions of the four positive extra coefficients instead of discarding them. With $A_r$ their values at $r=0.79,0.81,0.85,0.99$ and $\beta=\sum_r A_r H(r)$,

$$
19999960\le 2p(48990000-\beta).
$$

Hence $2\cdot19999960\le\pi\delta(48990000-\beta)$. The lower bound for $H$ above, rounded down as specified in Section 4, gives $\delta>273/1000$.

For this application the spectral representation also follows from classical Bochner theory without the rigidity theorem. Along the squares, the covariograms $|S_L\cap R\cap(R-z)|/L^2$ are locally equicontinuous in $z$ by the disk boundary strips, of area $O(|h|)$ per disk under translation by $h$, and the $O(L^2)$ relevant centers on bounded translation ranges. Take a subsequential limit uniformly on compact sets. The limit is positive definite by taking the Gram matrices of the finitely many translated indicators on $S_L$ and using the vanishing boundary-to-area ratios. Average over rotations to obtain a continuous radial positive definite function on the real plane. Its value at the origin in the spatial variable is $p$. Ordinary Bochner representation and angular averaging now give the required Bessel integral. To obtain (2) directly, integrate (1) over translations in $S_L$ and over rotations. The bounded potential difference contributes $O(1/L)$ after normalization, and there are no all-blue eight-term rows. The uniform convergence gives (2) in the limit.

## 2. A necessary angular inequality at every center

Fix $c\in C$ and a unit vector $u$. Consider the points $c+ju$ at **half-integer** offsets $j\in\mathbb Z+1/2$. The four points with $|j|=1/2,3/2$ are blue by openness and center separation. There must be a nearest red point on each side, at offsets $a,-b$ with $a,b\ge 5/2$. They satisfy $a+b\le 8$, since otherwise at least eight consecutive terms between them are blue. Thus the sum of the weights $(11/2-|j|)_+$ over red terms is at least $11-a-b\ge3$.

Define a radial function $W$ on $r\ge2$ which vanishes for $r\ge5$. For $2\le r<5$ put $k=\lfloor r\rfloor+1/2$ and

$$
W(r)=(11/2-k)\,2\arccos\left(\frac{r^2+k^2-1/4}{2rk}\right).
$$

A center $c'\ne c$ at distance $r$ can cover a term of strictly positive weight only when $|r-k|<1/2$, and the weight then is $11/2-k$. For positive offsets the angular measure of covered directions is the displayed double arccosine by the cosine rule. Negative offsets have the same angular measure. At integer $r$ there is no contribution. Integrating the weight inequality over all directions and dividing by two yields

$$
\sum_{c'\in C\setminus\{c\}} W(|c-c'|)\ge3\pi . \tag{4}
$$

## 3. A Fourier upper bound incompatible with (4)

Let $V_0,\ldots,V_{13}$ be the 14 integers in [disks.py](disks.py). For $L_j(x)=\sum_{i=0}^j\binom ji(-x)^i/i!$ set

$$
P(s)=10^{-6}\sum_{j=0}^{13}V_j L_j(2s),\qquad
Q(s)=10^{-6}\sum_{j=0}^{13}(-1)^j V_j L_j(2s).
$$

The radial Schwartz function $F(x)=e^{-|x|^2}P(|x|^2)$ has Fourier transform

$$
\widehat F(\xi)=\pi e^{-\pi^2|\xi|^2}Q(\pi^2|\xi|^2)
$$

in the $e^{-2\pi i x\cdot\xi}$ convention. For example, sum the Laguerre generating function with weights $z^j$ for $z$ near zero. The Gaussian on the spatial side is $(1-z)^{-1}\exp(-|x|^2(1+z)/(1-z))$. Its transform is the corresponding Gaussian with factor $\pi$, argument $\pi\xi$ and $z$ replaced by $-z$, giving the identity coefficient by coefficient.

The exact certificate in Section 4 proves

$$
F(x)\ge W(|x|)\quad(|x|\ge2),\qquad Q(s)<0\quad(s\ge0),\qquad
3\pi+P(0)>\frac{273}{1000}\pi Q(0). \tag{5}
$$

Take the $N$ centers of $S_L$ and periodically repeat them with square period $T=L+3$. Distances between different copies are at least three, so all off-diagonal terms of the periodized interaction are nonnegative. By (4) and the $O(L)$ centers within 5 of the square boundary, the sum over ordered pairs per period, including the zero displacement, is at least

$$
N(P(0)+3\pi)-O(L).
$$

By Poisson summation the same sum is

$$
T^{-2}\sum_{m\in\mathbb Z^2}\widehat F(m/T)
\left|\sum_{c\in C\cap S_L}e^{2\pi i m\cdot c/T}\right|^2
\le \pi Q(0)N^2/T^2 .
$$

Divide by $N$ and pass to the limit, using $\delta>0.273$. This gives $P(0)+3\pi\le\delta\pi Q(0)$ in contradiction with (5), since $Q(0)<0$. $\square$

## 4. Checking the auxiliary polynomials

Run both check.py and disks.py. The second program checks (5) with integer and rational operations as follows.

* Store the coefficients of $P,Q$ multiplied by $10^6\cdot13!$. The routine shift computes the coefficients of $d^{13}A((a+t)/d)$ for a stored polynomial $A$. This is an ordinary Taylor shift by repeated additions, with the initial scaling by powers of $d$. For $t\in[0,b-a]$, retaining only the negative nonconstant contributions at $b-a$ gives a lower bound. After rescaling, use this test for $-Q$ on $[0,25]$ by bisection. Above 25 all shifted coefficients of $-Q$ and $P$ are positive.
* For a radial interval $[l,h]$ inside one of $[2,3],[3,4],[4,5]$, use $k$ from its interior. With $z(r)=(1/4-(r-k)^2)/(4rk)$, we have $W(r)=4(11/2-k)\arcsin\sqrt{z(r)}$. Bound $z$ above by using the smallest $|r-k|$ in the numerator and $l$ in the denominator. The inequality $\arcsin x\le x/\sqrt{1-x^2}$ follows by integrating its increasing derivative. Thus it suffices to check a positive lower bound for $P$ on $[l^2,h^2]$ and compare its square to $16(11/2-k)^2e^{2h^2}z/(1-z)$ using the upper bound for $z$. The exponential $e^{h^2}$ is bounded above by summing through degree 99 and doubling the degree-100 term, since $h^2\le25$. Each division in Horner evaluation is rounded upwards. The program bisects until the comparison is strict.
* For the center-density comparisons use $3.14<\pi<22/7$. Round $\sqrt{(1+r)(1-r)^3}$ down to a multiple of $10^{-5}$ by integer comparisons in Section 1. Use the lower bound for $\pi$ on both sides of the last inequality in (5), since $3-0.273Q(0)>0$.

All subdivisions are certified by inequalities on whole intervals. There is no floating-point tolerance.
