# Rainbow cycles with two spare colours

**aperezlillo · 31 December 2026**

## Result

A balanced colouring of $K_n$, where $n=mt+1$, gives every vertex exactly $t$ neighbours of each of $m$ colours. A rainbow copy has distinct edge colours. All graphs are simple. We count labelled copies, so dividing by $2k$ converts the cycle counts below to unlabelled counts.

**Theorem.** Fix $m\ge5$ and $3\le k\le m-2$. In every balanced colouring, as $t\to\infty$, the number of rainbow $C_k$ is

* $\Omega_m(n^k)$ if $k\le m-3$ or $m$ is not a power of two,
* $\Omega_m(n^{k-1})$ if $k=m-2$ and $m$ is a power of two.

The second order of magnitude is sharp, by Daniel Seijo's [Remark 3](https://github.com/palmentropyc/erdos-811/blob/908025c4f06d005302c82bd12f58899817e54975/PROOF.md). For $m\ge7$ and $3\le k\le m-3$ the first bound has a rooted version. Between any two prescribed vertices there are $\Omega_m(n^{k-1})$ rainbow paths of length $k$, allowing equal endpoints to mean a simple cycle rooted there.

**Consequence for [Erdős #811](https://erdosproblemaday.com/problem/811).** Every graph with $m$ edges and exactly one cycle in total, of length $k\le m-2$ has the rainbow property. After embedding the cycle, add the other vertices in reverse order of stripping leaves and isolated vertices. Each new edge has $t$ choices at the already placed endpoint in any one unused colour. The number of vertices to avoid is bounded independently of $t$. This result leaves the cases with zero or one spare colour outside its scope, as well as the general classification.

The proof first bounds the average squared norm of the endpoint distribution of walks that omit some colours. If the two halves of a cycle cannot be joined often, almost every two-colour walk from a typical vertex must end in a single block of size about $t$. This forces the addition table of a binary vector space, up to a small exceptional set. Finally the exact degree constraints force sufficiently many errors in that table to recover the second bound.

## 1. A bound for the average squared norm

Write $M$ for the palette and use the counting measure divided by $t$ on the vertices, so that $\int 1=n/t=m+1/t$. For $a\in M$ let

$$
(T_a f)(y)=\frac1t\sum_{x\colon c(xy)=a} f(x).
$$

Each $T_a$ preserves constants and integrals, takes nonnegative functions to nonnegative functions and contracts the squared norm $\|f\|^2=\int f^2$, by averaging and regularity. For $f\ge0$, at every vertex $\sum_a T_a f\le\int f$.

Fix a root $u$. For $A\subseteq M$, let $f_A$ be $t$ times the endpoint distribution of a random walk from $u$ that uses the colours of $A$ once each in uniformly random order and takes each step uniformly among its $t$ options. Repeated vertices are allowed. Thus $f_\varnothing=t\mathbf 1_{\{u\}}$ and $f_A$ is the average over the orders of the corresponding products of $T_a$ acting on $f_\varnothing$. Always $\int f_A=1$. If $A\ne\varnothing$ then $0\le f_A\le1$, since the first step produces an indicator.

For **every** $D\subseteq M$ we have pointwise

$$
\sum_{a\notin D}f_{D\cup\{a\}}\le 1. \tag{1}
$$

To see this, fix the order of $D$ and a slot in it for the additional colour $a$. The density just before the slot has integral one. Summing over $a\notin D$ gives a function at most one immediately after that step. The remaining operators preserve this bound. Average over orders and slots.

Put $d_\ell=\mathbb E_{|A|=\ell}\|f_A\|^2$ for a uniform set $A$. Then

$$
1=d_1\ge d_2\ge\dots\ge d_m.
$$

Indeed $f_A$ is an average over last colours $a$ of $T_a f_{A\setminus\{a\}}$. Apply convexity of the squared norm, contraction and uniformity after deletion.

For $1\le\ell<s\le\lceil m/2\rceil$ and a uniform $s$-set $S$, write

$$
P_S=\frac1N\sum_{A\subseteq S,\ |A|=\ell} f_A,
\qquad N=\binom{s}{\ell},\qquad r=s-\ell.
$$

**Lemma.** $\mathbb E\|P_S\|^2\le 1/s$. If $r,\ell\ge2$ there is a strict gap depending only on $m$. If $r=1$, we have the refined bound

$$
\mathbb E\|P_S\|^2\le
\frac{1}{s}\left(d_{s-1}+\frac{s-1}{m-s+1}(1-d_{s-1})\right). \tag{2}
$$

**Proof.** Independently sample $A,B$ uniformly among the $\ell$-subsets of $S$. The desired expectation is $\mathbb E\langle f_A,f_B\rangle$. Put $j=|B\setminus A|$. Conditional on $j$, the ordered pair is uniform over all pairs with this difference size in the whole palette by permutation symmetry.

For $j=0$ the conditional expectation is $d_\ell$. For $j=1$, fix $A$ and $D=A\cap B$. In (1) the sum includes the term $f_A$. The other $m-\ell$ terms average to the conditional mean of $f_B$. Taking the inner product with $f_A$ and averaging over $A,D$ gives at most $(1-d_\ell)/(m-\ell)$.

For $j\ge2$, mark a uniform element of $B\setminus A$. Given $A$ and the rest of $B$, the marked colour is uniform among the $m-\ell-j+1$ colours outside their union. By (1) the mean inner product is at most $1/(m-\ell-j+1)\le1/s$, since $\ell+j\le s$ and $2s\le m+1$.

The probabilities for $j=0,1$ are $1/N$ and $\ell r/N$. For $r=1$ these are the only cases and give (2). For $\ell=1$ the $s$ possible first neighbourhoods are disjoint, giving $\|P_S\|^2=1/s$. If $\ell,r\ge2$, the contribution from $j=0,1$ is at most

$$
\frac1N\left(d_\ell+\ell r\frac{1-d_\ell}{m-\ell}\right)
<\frac{1+\ell r}{Ns}.
$$

Check the strict inequality at $d_\ell=0$ using $m-\ell\ge s$, and at $d_\ell=1$ using $1+\ell r-s=(\ell-1)(r-1)>0$. This proves the claimed gap by linearity and the finiteness of the parameters for fixed $m$. $\square$

## 2. Joining two halves

Split $M=S\sqcup T$ uniformly with $s=|S|=\lceil m/2\rceil$ and $s'=|T|=\lfloor m/2\rfloor$. Use lengths $\ell,\ell'$ satisfying $1\le\ell<s$, $1\le\ell'<s'$, $\ell+\ell'=k$. Form $P_S$ at a root $u$ with length $\ell$ and $P'_T$ at a root $v$ with length $\ell'$. By Cauchy–Schwarz and the lemma,

$$
\frac{m^2}{m+1/t}
\le \mathbb E\|sP_S+s'P'_T\|^2
\le m+2ss'\mathbb E\langle P_S,P'_T\rangle.
\tag{3}
$$

The first inequality uses the integral $m$ of the function inside the norm. Any strict gap in the lemma saves a positive constant from the right hand side.

The mean inner product equals $t$ times the probability that the two independent walks conditional on the split end at the same vertex. Reversing the second walk concatenates them into a rainbow walk from $u$ to $v$. Each specified concatenation occurs with probability at most $t^{-k}$ since the walk steps are uniform given the colour orders. Thus a mean inner product bounded below by a positive constant gives $\Omega_m(t^{k-1})$ such walks. At most $O_m(n^{k-2})$ violate the vertex restrictions, since one of the $k-1$ internal vertices is then determined by another position.

For $m\ge7$, $3\le k\le m-3$, take $\ell=\min(s-2,k-1)$ and $\ell'=k-\ell$. Then $\ell\ge2$, $s-\ell\ge2$, and the other length is admissible. The strict gap in the lemma and (3) prove the rooted bound. Summing with $u=v$ gives the cycle count. For the one remaining case $m=6$, $k=3$, at most $nm\binom t2$ triangles have a same-colour pair of edges, a proportion at most $3(t-1)/(mt-1)$ of all triangles.

Now let $k=m-2$, $\ell=s-1$, $\ell'=s'-1$. Suppose along some sequence with $t\to\infty$ there are $o(t^k)$ labelled rainbow cycles. There is a set of all but $o(t)$ roots $u$ with $o(t^{k-1})$ cycles rooted there, uniformly, by averaging and discarding roots above the square root of the normalized global count. At each such root set $v=u$. The mean inner product is $o(1)$ by the preceding walk count. Thus in (3) the first side's squared-norm bound $\mathbb E\|P_S\|^2\le1/s$ must be attained up to $o(1)$. Since $s-1<m-s+1$ and $s\ge3$, (2) forces $d_{s-1}=1-o(1)$ and hence $d_2=1-o(1)$.

For these roots and every pair of different colours $a,b$, the function $f=f_{\{a,b\}}$ satisfies $\int f(1-f)=o(1)$ uniformly, since the number of pairs is fixed. With $B_{ab}(u)=\{y:f(y)\ge1/2\}$, the pointwise bound $|f-\mathbf 1_{B_{ab}(u)}|\le2f(1-f)$ shows that

$$
|B_{ab}(u)|=(1+o(1))t,
\qquad
\text{all but }o(t^2)\text{ walks of order }a,b\text{ from }u
\text{ end in }B_{ab}(u). \tag{4}
$$

The same holds for order $b,a$, since both orders contribute nonnegatively to the density $f$.

## 3. From two steps to a group

Fix one root $u$ satisfying (4). Let $A_i$ be its $t$ neighbours of colour $i$, and for $i\ne b$ set $B_{ib}=B_{ib}(u)$. The ordered edges of colour $b$ from $A_i$ almost all end in $B_{ib}$ by (4). By (4) the set of ordered edges of colour $b$ starting in $A_i$ differs from $A_i\times B_{ib}$ by $o(t^2)$ pairs.

For fixed $i$, the $B_{ib}$ for $b\ne i$ have pairwise intersections of size $o(t)$, since the corresponding edge sets are disjoint. Define $B_{ii}$ to be the complement of their union. It has size $(1+o(1))t$. The same product approximation holds in colour $i$ by taking complements in $A_i\times V$, with at most $t$ diagonal pairs to ignore.

We claim that for every $i,b$ there is some $j$ for which $B_{ib}$ differs from $A_j$ by $o(t)$ points. Pick $j$ maximizing $|A_j\cap B_{ib}|$, which is at least $t/(2m)$ for large $t$. Almost all of $A_i\times(A_j\cap B_{ib})$ has colour $b$, in the sense of $o(t^2)$ exceptions. By symmetry and the product approximation from $A_j$, this forces $|A_i\setminus B_{jb}|=o(t)$. Now $A_j\times A_i$ has colour $b$ up to $o(t^2)$ exceptions. Applying symmetry once more gives $|A_j\setminus B_{ib}|=o(t)$, proving the claim by the sizes.

Thus colour $b$ maps each class $i$ to a unique class $\pi_b(i)$ with an almost complete block. Symmetry gives $\pi_b^2=1$, and the $m$ images of each $i$ under the different colours are distinct. Discarding $o(t)$ vertices, we may assume that every remaining vertex in $A_i$ has $t-o(t)$ neighbours of colour $b$ in $A_{\pi_b(i)}$, uniformly for all $i,b$. This follows by the same averaging as in Section 2, applied to the $o(t^2)$ wrong ordered pairs. Call these remaining vertices good, also discarding the original root $u$ and the exceptional roots from (4).

For a good vertex $x\in A_i$ and $a\ne b$, all but $o(t^2)$ walks in colour order $a,b$ from $x$ end in $A_{\pi_b\pi_a(i)}$. Indeed all but $o(t)$ first steps enter good vertices in the required class. Each final vertex receives at most $t$ of the walks, and only $o(t^2)$ walks end outside $B_{ab}(x)$ by (4). Consequently this endpoint set contains all but $o(t)$ points of $A_{\pi_b\pi_a(i)}$. The reversed order gives the same conclusion for $A_{\pi_a\pi_b(i)}$. By (4) these classes must coincide. Since every class has good vertices, the permutations commute.

The group generated by the $\pi_b$ is abelian of exponent dividing two, and transitive since the images of one point cover all classes. An element fixing one class fixes every class by commutativity, hence is the identity. Thus the group acts regularly, has order $m$ and consists exactly of our $m$ permutations. This requires $m=2^d$, proving the first bound in the remaining non-power-of-two case.

Identify this group with $F=\mathbb F_2^d$, the colours with its elements and the classes with elements of $F$ via the action on a fixed class. Then $\pi_b(i)=i+b$. Write $G_i$ for the good vertices in class $i$. They have size $t-o(t)$ each, and a good vertex of label $i$ sees all but $o(t)$ vertices of $G_j$ in colour $i+j$, uniformly in both labels and the vertex.

## 4. Correcting exceptional vertices and counting forced defects

In this section $m=2^d\ge8$ and $k=m-2$. Assume for contradiction that there are $o(t^{k-1})$ labelled rainbow cycles. This certainly meets the hypothesis used to obtain the structure in Section 3.

We use the following observation. Given distinct good endpoints of labels $i,j$ and an ordered word of $L\ge2$ distinct colours summing to $i+j$, there are $\Omega_m(t^{L-1})$ simple paths between them following that word, with internal vertices good, even avoiding any prescribed bounded set of other vertices. Successive partial sums starting at $i$ prescribe the labels. Choose the first $L-2$ internal vertices greedily. At the final internal vertex satisfy both adjacent colours. Each choice has $t-o(t)$ options, since at most two neighbourhood constraints apply. We only need words of length at most $m$.

For any vertex $x$, a neighbour in $G_i$ joined in colour $a$ suggests the label $i+a$ for $x$. We claim that every $x$ has a label $\lambda(x)$ agreed on by all but $o(t)$ of its neighbours, uniformly in $x$. If this failed, pass to a subsequence and vertices $x$ such that a positive fraction of neighbours disagree with every possible label. Pass further so that for every $a,i$ the counts of neighbours in $G_i$ of colour $a$, divided by $t$, converge. For each $a$ the limits sum to one over $i$. There must be two positive entries $(a,i),(b,j)$ with $a\ne b$ and $i+a\ne j+b$. Otherwise comparison with any other colour shows that all positive entries suggest the same label, contrary to the choice of $x$.

Choose $y\in G_i$ and $z\in G_j$ joined to $x$ in colours $a,b$ respectively, in at least $c t^2$ ways along this subsequence, for some $c>0$ depending on the two positive limits. Set $w=i+j+a+b\ne0$. The $m/2$ disjoint pairs $\{c,c+w\}$ partition the palette, so one such pair avoids both $a,b$. Omit it. Since the sum of all elements of $F$ is zero, the remaining $m-4$ colours after also removing $a,b$ sum to $i+j$. In a fixed order they give $\Omega_m(t^{m-5})$ paths from $y$ to $z$ avoiding $x$. Closing through $x$ gives at least a positive constant times $t^{m-3}=t^{k-1}$ labelled cycles, a contradiction.

This proves the claim. On good vertices keep their old labels, which already satisfy it. Now every vertex of label $i$ sees all but $o(t)$ points of each $G_j$ in colour $i+j$. The path observation therefore applies to **arbitrary** distinct endpoints with their new labels, keeping all internal vertices good.

Call an edge $xy$ defective if its colour $a$ differs from $\lambda(x)+\lambda(y)$. The largest label class has at least $t+1$ vertices, and all classes have size $t+o(t)$. Each vertex outside the largest class has only $t$ incident edges of the colour required towards that class. Hence at least one such edge is defective, giving $\Omega_m(t)$ distinct defective edges.

For each of them choose one orientation $xy$. Put $w=\lambda(x)+\lambda(y)+a\ne0$ and omit a pair of colours summing to $w$ that avoids $a$. After removing $a$ as well, the remaining $m-3$ colours sum to $\lambda(x)+\lambda(y)$. They give $\Omega_m(t^{m-4})$ simple paths from $x$ to $y$ in a fixed order. With $xy$ as the designated closing edge these paths yield $\Omega_m(t^{m-3})$ labelled rainbow cycles over all defects. This is the final contradiction. $\square$

## 5. A separation for cycles

In the terminology of [6l5uar, Paper IV, v3.0.0](https://github.com/6l5uar/erdos-811/blob/c06cc90bc2577b842463f2507fb01ed2b753f43b/paper/erdos811_asymptotic_laws_and_phase_transitions.tex), let $m_0(H)$ be the least palette size from which existence holds at every larger or equal fixed palette size, for sufficiently large admissible orders. Define $m_0^+(H)$ similarly for a lower bound of order $n^{v(H)}$. For every $d\ge3$ and $k=2^d-2$ we obtain

$$
m_0(C_k)\le 2^d < 2^d+1=m_0^+(C_k).
$$

Indeed the theorem gives existence at $m=2^d$ and positive density for each $m\ge2^d+1$. For clarity we recall the matching upper example at $m=2^d$ from Daniel Seijo's Remark 3, which credits 6l5uar for the balanced binary construction.

Use classes of size $t$ indexed by the binary group $F$, and one extra vertex, for even $t\ge m$. The edge between ordinary vertices of labels $i,j$ receives colour $i+j$, and the extra vertex sees class $i$ in colour $i$. For each nonzero $i$, recolour one perfect matching between classes $i$ and $0$ to colour $0$. Inside class $0$, recolour one perfect matching to each nonzero colour, using disjoint matchings from a one-factorization of $K_t$. Such a factorization is obtained by labelling the vertices by an extra symbol and the residues modulo $t-1$. At residue $a$ pair it with the extra symbol and pair $a+x$ with $a-x$ for $1\le x\le(t-2)/2$.

In nonzero classes this replaces the one surplus edge of colour $i$ by the missing edge of colour zero at each vertex. In class zero the changes between classes and within the class cancel colour by colour. The extra vertex is balanced throughout. A cycle using only ordinary vertices and unchanged edges has colour sum zero. A rainbow cycle of length $m-2$ cannot have this sum, since the two omitted colours are distinct and the full palette sums to zero. Hence every such copy uses the extra vertex or one of $O_m(t)$ recoloured edges, giving $O_m(n^{k-1})$ copies on this infinite sequence.

The scope remark after the repair-edge construction in Paper IV leaves the universal existence question for this cycle family open. The bound above addresses that subquestion. It does not determine the least existence threshold or address the separate Domino question.
