# Cross-free perfect matchings in symmetric designs and Erdős problem 810

**aperezlillo · 29 December 2026 · Partial result**

A perfect matching in a bipartite graph is **cross-free** if no two of its edges lie on a common four-cycle. A perfect B-coloring, in the terminology of [Gyárfás, Sárközy and Wagner](https://doi.org/10.1016/j.disc.2026.115005), partitions the edges of a simple $d$-regular bipartite graph with parts of size $n$ into $d$ perfect matchings so that every four-cycle is rainbow. Equivalently, every one of the matchings is cross-free. Write $f(d)$ for the minimum possible $n$.

**Theorem 1.** Suppose $d\ge 4$, $n=2d-1$, and $A$ is a zero-one matrix of order $n$ whose row and column sums are $d$, with any two distinct rows having scalar product $d/2$. In its bipartite incidence graph any two cross-free perfect matchings have at least one edge in common. More precisely, the relative permutation of any two such matchings consists of odd cycles only, and the number of cycles of each length greater than one is even. Each such length $\ell$ satisfies

$$
\ell < \frac{\pi}{2\arctan(1/\sqrt n)}=O(\sqrt n).
$$

**Corollary.** For every even $d\ge4$ we have $f(d)\ge 2d$. Thus the lower endpoint $2d-1$ allowed in the even-degree bound of Gyárfás, Sárközy and Wagner cannot occur beyond $d=2$. For odd $d\ge3$ the known bound is $2d+1$.

The original [Erdős problem 810](https://erdosproblemaday.com/problem/810) allows arbitrary graphs on $N$ vertices, at most $N$ colors and no perfect matching requirement. It asks for a positive constant edge density as $N$ grows. Neither this question nor superlinearity of $f(d)$ follows from the corollary.

## The equality reduction

Write $J$ for the all-ones matrix. In a perfect B-coloring let $P_i$ denote the permutation matrix of color $i$ and $A=\sum_i P_i$ the biadjacency matrix. The diagonal of $AP_i^\top$ consists of ones. For distinct rows $u,v$, at most one of the two opposite entries $(u,v)$ and $(v,u)$ is one. Otherwise the two matching edges together with these crosses give a forbidden four-cycle. It follows that

$$
AP_i^\top+P_i A^\top\le J+I
$$

entrywise. Row sums give $2d\le n+1$. If $n=2d-1$, equality holds entrywise, so summing over the colors gives

$$
2AA^\top=d(J+I).
$$

This rules out equality for odd $d>1$. For even $d\ge 4$ the hypotheses of Theorem 1 hold and even two colors cannot be disjoint, proving the corollary. The 6-cycle with alternating colors shows $f(2)=3$.

For completeness, for any two distinct rows the colors used by one row on their common columns must be disjoint from those used by the other there. Thus they have at most $\lfloor d/2\rfloor$ common columns. Counting intersections against a fixed row gives $d(d-1)\le(n-1)\lfloor d/2\rfloor$, yielding the stated odd-degree bound.

## Proof of Theorem 1

Permute the columns to make the first matching the identity, and let $P$ denote the second matching in these coordinates. The same row-sum saturation applied separately to the two matchings gives

$$
A+A^\top=J+I,\qquad AP^\top+P A^\top=J+I.
$$

Put $H=2A-J$ and $K=H-I$. Then

$$
K^\top=-K,\qquad HP^\top+P H^\top=2I.
$$

The row intersection hypothesis and the row sums give

$$
HH^\top=4AA^\top-4dJ+nJ=(n+1)I-J,\qquad K^2=J-nI.
$$

**Step 1.** The matrix $P$ has no eigenvalue $-1$. Otherwise a nonzero real vector $x$ with $P^\top x=-x$ would satisfy

$$
2\|x\|^2=x^\top(HP^\top+P H^\top)x=-x^\top(H+H^\top)x=-2\|x\|^2.
$$

So every cycle of $P$ is odd.

**Step 2.** Set $F=(P-I)(P+I)^{-1}$. Since $P^\top=P^{-1}$, the matrix $F$ is real skew-symmetric. Subtracting $H+H^\top=2I$ from the second identity for $H$ gives

$$
(P-I)(I-K)+(I+K)(P^\top-I)=0.
$$

Multiply on the left by $I-F$ and on the right by $I+F$. Using $(I-F)(P-I)=2F$ and $(P^\top-I)(I+F)=-2F$ yields

$$
F(I-K)(I+F)-(I-F)(I+K)F=0,\qquad FK+KF=2F^2.
$$

Consequently $B=K-F$ is skew-symmetric and satisfies

$$
BF=-FB,\qquad B^2=J-nI-F^2.
$$

**Step 3.** Work over $\mathbb C$. For an eigenvalue $\omega\ne1$ of $P$ write $V_\omega$ for its eigenspace and $t=(\omega-1)/(\omega+1)$. Then $V_\omega$ is exactly the $t$-eigenspace of $F$, and $B$ maps it into $V_{\omega^{-1}}$, the $-t$-eigenspace. The vectors in $V_\omega$ sum to zero, so

$$
B^2|_{V_\omega}=-(n+t^2)I.
$$

This scalar is nonzero. Indeed, if $t^2=-n$ then

$$
\omega+\omega^{-1}=-2+\frac{4}{n+1}.
$$

The left side is an algebraic integer because $\omega$ is a root of unity, whereas the right side is rational and nonintegral for $n>3$. Thus $B$ is injective on $V_\omega$.

Moreover $-B^2=B^\top B$ is positive semidefinite, so $n+t^2>0$. For an odd cycle of length $\ell>1$, choose its eigenvalue $\omega=\exp(i\pi(\ell-1)/\ell)$. This gives $t=i\cot(\pi/(2\ell))$, hence $n>\cot^2(\pi/(2\ell))$, proving the claimed length bound.

On $V_\omega$ consider the complex bilinear form $(u,v)\mapsto u^\top Bv$, without conjugation. It is alternating and nondegenerate. In fact if $v\ne0$, then $Bv\ne0$ and $u=\overline{Bv}$ belongs to $V_\omega$ and satisfies $u^\top Bv>0$. Hence $\dim V_\omega$ is even, since any skew-symmetric matrix of odd order has zero determinant.

**Step 4.** For each integer $\ell>1$, the multiplicity of a primitive $\ell$th root of unity as an eigenvalue of $P$ is the number of cycles whose length is divisible by $\ell$. Such multiplicities are even, including zero. Descending in $\ell$ from $n$ to $2$ and subtracting the counts for proper multiples proves that each number of cycles of length $\ell>1$ is even. The odd order $n$ therefore leaves an odd number of fixed points. Each fixed point gives an edge common to both matchings. $\square$
