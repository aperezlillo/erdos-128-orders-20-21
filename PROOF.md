# Seven exceptional parameters for four-cycle versus star Ramsey numbers

**aperezlillo · 31 December 2026 · Partial result on [Erdős #552](https://erdosproblemaday.com/problem/552)**

Write $f(n)=R(C_4,K_{1,n})$. For an odd prime power $q$ set
$$
 t=(q+7)/2,\qquad M=q^2-t,\qquad n=M-q.
$$

**Theorem.** Suppose $q\equiv1\pmod{24}$, the characteristic $p>11$ is outside
$$
 \{13,23,59,83,97,107,241,347,2017\},
$$
and in $F=\mathbb F_q$ the following two conditions hold.

1. The element $2$ is **not** a fourth power.
2. With $y^2=3$, the element $5+3y$ is a nonsquare.

Then $f(n)=M$. In particular the result holds for **every** $q=r^2$ with $r$ a prime power congruent to $5\bmod24$ of characteristic greater than 5. Among rational primes $q$, the hypotheses pick out a set of natural density $1/32$ relative to the primes. No optimality of the exclusions is asserted.

| $q$ | $n$ | $f(n)$ |
| ---: | ---: | ---: |
| 193 | 36,956 | 37,149 |
| 313 | 97,496 | 97,809 |
| 769 | 590,204 | 590,973 |
| 2809 | 7,886,264 | 7,889,073 |
| 10201 | 104,045,096 | 104,055,297 |

**Context.** [Zhang, Chen and Cheng (2017), Theorem 7](https://www.sciencedirect.com/science/article/pii/S107157971630096X) gives the endpoint $2\lceil q/4\rceil$ for even offsets in this range. Here $t$ is two beyond that endpoint. At the same offset [Juan Beltran](https://erdosproblemaday.com/submission/exzh01) obtained individual witnesses and infinitely many examples by lifting fixed configurations, and conjectured the existence of two-line configurations for all odd squares. His families include $q=29^2$, which overlaps ours. [Iban Ameztoy](https://erdosproblemaday.com/submission/1rhdoe) bounded deletions in the two-line method. We meet his $(3q+11)/2$ bound. [Valentín Ayesa](https://erdosproblemaday.com/submission/vfkqek) treated $q\equiv1\bmod8$ with $p>11$ and $2$ a fourth power. That hypothesis is disjoint from ours.

We use the two-line framework. Our contribution is an explicit choice of seven exceptional squared parameters giving thirteen surviving points on one line in the stated class. We do not settle the odd-square conjecture or either general question of #552. Indeed $f(n)=n+\lceil\sqrt n\rceil$ here.

## 1. Reduction to projective lines

All orders in the theorem are $1\bmod 8$, so $t$ is even and $M$ odd. If a $C_4$-free graph on $M$ vertices has minimum degree at least $q$, then at any vertex $v$ the sets $N(u)\setminus\{v\}$ for $u\in N(v)$ are disjoint. Thus
$$
 \deg(v)(q-1)\le M-1<(q+1)(q-1).
$$
The graph would be $q$-regular, contrary to parity. This known argument gives $f(n)\le M$. For the reverse inequality it suffices to construct a $C_4$-free graph on $M-1$ vertices with minimum degree at least $q-1$, since its complement then has maximum degree at most $n-1$.

Work in the projective plane over $F=\mathbb F_q$ with bilinear form
$$
 \langle(X,Y,Z),(X',Y',Z')\rangle=XX'+YY'-ZZ'.
$$
Join distinct perpendicular points. Two points have only one common perpendicular point, hence the graph has no $C_4$. An absolute point (one perpendicular to itself) has degree $q$ and every other point has degree $q+1$.

Choose $c,s\in F^\times$ with $c^2+s^2=1$. Put $h=c^2$, $e_1=(1,0)$ and $e_2=(c,s)$. Let $L_i$ consist of the points $(e_i,u)$, $u\in F$, and $z=(0,0,1)$. Their poles $p_1=(0,1,0)$ and $p_2=(-s,c,0)$ lie outside both lines. Delete $p_1,p_2,z$ and all the remaining points of the two lines except
$$
 E_1=\{(e_1,u):u^2\in R\},\qquad
 E_2=\{(e_2,u):u^2\in B\}.
$$
Our sets of squared parameters are chosen from
$$
 S=\{a\in F:a,\ 1-a\text{ are squares, allowing zero}\}.
$$
Choose $R,D\subseteq S\setminus\{1\}$ and set $B=S\setminus(D\cup\{1\})$. The weight $w(T)$ counts the $u$ with $u^2\in T$, so $w(T)=2|T|-\mathbf1_{0\in T}$ for $T\subseteq S$.

**Sufficient conditions.** The following three checks prove the lower bound.

* $w(D)-w(R)=1$.
* For every $X^2+Y^2=1$ with $Y\ne0$, if $(cX+sY)^2\in D$, then $X^2\in R$.
* For $a\in R\setminus\{0\}$, either $1/a\in R$ or $h/a\in B$. For $b\in B\setminus\{0\}$, either $1/b\in B$ or $h/b\in R$.

Indeed, $-1$ is a square, so $X^2+Y^2=1$ has $q-1$ solutions by factoring over $F$. Two have $Y=0$ and each $X$ occurring among the remaining solutions occurs twice. Thus $w(S\setminus\{1\})=(q-3)/2$. The first check gives $|E_1|+|E_2|=(q-5)/2$. This deletes $2q+3-(q-5)/2=(3q+11)/2$ points from the plane of order $q$, leaving $M-1$.

A survivor off the lines is adjacent to neither pole and loses at most one neighbour from each line. For an absolute point at infinity the two intersections of its polar with the lines coincide at $z$. For a finite absolute point $(X,Y,1)$ off the lines they have parameters $X$ and $cX+sY$. Neither squared parameter equals $1$ because that would put the point on one of the lines. Both belong to $S$ by the orthogonal change of coordinates. The second check ensures that at least one intersection survives. Every absolute point thus loses at most one neighbour.

A survivor $(e_i,u)$ on the lines is nonabsolute. It loses its own pole. If $u=0$, both intersections are $z$, so it loses just one more neighbour. Otherwise its polar meets its own line at parameter $1/u$ and the other at $c/u$. The third check retains at least one of these two points. This proves the claimed minimum degree.

## 2. A symmetric choice of the lines

Take $c=s$ with $c^2=h=1/2$. Such $c$ exists because $8\mid q-1$ (if $\zeta$ has order eight then $(\zeta+\zeta^{-1})^2=2$). For $a=X^2$ and $d=(cX+sY)^2$ with $X^2+Y^2=1$,
$$
 (a-h)^2=d(1-d).
$$
The two possible values $h\pm\sqrt{d(1-d)}$ lie in $S$ whenever $d\in S$, as they are $(\sqrt d\pm\sqrt{1-d})^2/2$ and sum to one. For $d=h$ the two values are $0,1$, of which $1$ cannot occur with $Y\ne0$. For every other $d$ used below, the two values are distinct and avoid $0,1$. Distinct complementary pairs $\{d,1-d\}$ give disjoint pairs of values, since the product determines the pair. We will take $D$ closed under $d\mapsto1-d$, containing $h$ but neither $0$ nor $1$, and $R$ equal to these possible values except $1$. Thus $|R|=|D|$ and $0\in R$. The first two checks hold.

For the third check, inversion preserves $S\setminus\{0,1\}$ since $1-1/b=-(1-b)/b$ and $-1$ is a square.

## 3. Seven parameters

Since $q\equiv1\bmod24$, both $-1$ and $2$ are squares, $-1$ is a fourth power and $3$ is a square (use a primitive twelfth root $\xi$ and $(\xi+\xi^{-1})^2=3$). The roots $y,-y$ give the same condition since $(5+3y)(5-3y)=-2$. Choose $x^2=-2$ and $y^2=3$. The element $x$ is a nonsquare, since otherwise $-2$ would be a fourth power. Take independent signs in
$$
 \begin{aligned}
 D&=\{h,\ h\pm y/4,\ 8\pm4y,\ -7\pm4y\},\\
 R&=\{0,\ 1/4,\ 3/4\}\ \cup \{h\pm x(5\pm3y)\}.
 \end{aligned}
$$
The pair $h\pm y/4$ comes from $1/4$ by the rule of §2, so both entries lie in $S$. They have product $1/16$, and their inverses are $8\mp4y$. The last pair in $D$ consists of the complements of those inverses and has product one. Thus $D\setminus\{h\}$ is closed under inversion and complement. These six values are distinct. Indeed they form the orbit of $u=h+y/4$ under inversion and complement, whose six maps give $u,1-u,1/u,1/(1-u),1-1/u,1-1/(1-u)$. A nonidentity map fixing $u$ would give $u\in\{1/2,2,-1\}$ or $u^2-u+1=0$, all excluded by $(u-h)^2=3/16$ and $p>11$. This orbit avoids $h$, $0$ and $1$. Thus $D\subset S\setminus\{0,1\}$. The formula for $R$ follows by §2 since
$$
 (8+4y)(-7-4y)=-2(5+3y)^2
$$
and analogously with $-y$. The first two checks in §1 follow.

For $b\in B\setminus\{0\}$, only $b=2$ can have $1/b\notin B$, and then $h/b=1/4\in R$. For $a=1/4,3/4$ the value $h/a$ is $2,2/3$, respectively. Both lie in $S$ since $-1,2,3$ are squares. They avoid $D$ since the polynomial $\prod_{d\in D}(T-d)$ evaluates to $-9801/8,-29003/17496$ respectively, with $29003=13\cdot23\cdot97$.

For each remaining nonzero $a\in R$, $2a-1=\pm2x(5\pm3y)$ is a square by the hypotheses. Thus both $1/(2a)$ and $1-1/(2a)$ are squares. For $h/a=1/(2a)$ to be in $D\cup\{1\}$ would require $2a$ to belong to $\{1,2\}\cup (D\setminus\{h\})$, since the latter six values are closed under inversion. To check there are no such coincidences, replace $y$ by $-y$ if needed so that $2a=1\pm2x(5+3y)$. For a candidate $v=2a$ we would have
$$
 P_v(y)=(v-1)^2+8(5+3y)^2=0.
$$
The table gives $P_v(y)P_v(-y)$ by ordinary multiplication with $y^2=3$, changing $y$ in $v$ as well. These rational values are all nonzero modulo the allowed characteristics.

| $v$ | product |
| --- | ---: |
| $1$ | $256$ |
| $2$ | $1089$ |
| $h+y/4$ | $250881/256$ |
| $h-y/4$ | $66561/256$ |
| $8+4y$ | $321$ |
| $8-4y$ | $161601$ |
| $-7+4y$ | $185856$ |
| $-7-4y$ | $1536$ |

This proves $h/a\in B$ in every case and completes the third check.

## 4. Square orders and density

For $q=r^2$ with $r\equiv5\bmod24$ a prime power of characteristic greater than five, the exponent in $r$ is odd and $p\equiv5\bmod24$ since all units modulo 24 square to one. Thus $p\ge29$ and is not excluded. Over $K=\mathbb F_r$, $-1$ is a square and $2,3$ are nonsquares by the prime-field quadratic character criteria. Hence $x^r=-x,y^r=-y$. The respective norms of $x$ and $5+3y$ to $K$ are $2$ and $-2$, both nonsquares. The norm tests the quadratic character since $N(z)^{(r-1)/2}=z^{(q-1)/2}$. This verifies both conditions.

For the prime density put $K_0=\mathbb Q(\zeta_{24})=\mathbb Q(i,\sqrt2,\sqrt3)$, and
$$
 U=\sqrt2,\quad V=5+3\sqrt3,\quad L=K_0(\sqrt U,\sqrt V).
$$
The two square classes are independent. At split primes 73 and 97 the respective root choices $(\sqrt2,\sqrt3)=(32,21),(14,10)$ give quadratic characters of $(U,V)$ equal to $(+,-)$ and $(-,+)$ by modular powering. Signs of the roots do not matter as $-1$ and $-2$ are squares in $K_0$. These reductions rule out each nonempty product being a square in $K_0$, since the entries are units at the indicated primes. Thus $[L:K_0]=4$. Every conjugate of $U$ or $V$ differs from it by a square factor in $K_0$, using $V(5-3\sqrt3)=-2$. Hence $L/\mathbb Q$ is Galois of degree 32, and $\mathrm{Gal}(L/K_0)$ is central. Indeed any lift of a base automorphism sends each square root to itself times an element of $K_0$, so commutes with the independent sign changes.

Away from finitely many primes, splitting in $K_0$ is equivalent to $q\equiv1\bmod24$. For these primes the two sign changes of Frobenius are the two quadratic characters by reduction of the square roots. The hypotheses select exactly the element flipping both, up to finitely many exclusions. Its conjugacy class is a singleton. The [Chebotarev density theorem, Theorem 25.9 and the natural density remark](https://math.mit.edu/classes/18.785/2015fa/LectureNotes25.pdf) gives the claimed $1/32$. $\square$

The mathematics, code and tests were developed using OpenAI Codex under user direction. Separate Codex agents were used for adversarial review. No formal certification, human verification or priority is claimed.
