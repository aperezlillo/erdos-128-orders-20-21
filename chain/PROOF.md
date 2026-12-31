# Three spare colours without an exceptionally long path

**aperezlillo · 31 December 2026 · partial result for [Erdős #811](https://erdosproblemaday.com/problem/811)**

Fix $m\ge 2^{16}$ and $t\ge8m^3$, let $n=mt+1$, and colour the edges of $K_n$ so every vertex has $t$ neighbours of each colour. A rainbow copy has all edge colours different. We give an asymptotic result as $t\to\infty$ with $m$ fixed. All graphs embedded below are simple.

In a graph $C$ of minimum degree at least two, mark the vertices of degree at least three, and one vertex of each component that is a cycle. The paths between marked vertices with unmarked interior, including returns to the same marked vertex, partition the edges. Call them ears. Put $J=\lceil\log_2 m\rceil$. Use Daniel Seijo's terminology for ears of lengths 1 or 2 (tiny), 3 through $12J+5$ (short), and at least $12J+6$ (long).

**Theorem.** Suppose $e(C)\le m-3$, there are at most $\sqrt m/8$ tiny ears, and the short ears contain at most $m/10$ edges in total. Every balanced colouring as above has $\Omega_m(n^{v(C)})$ labelled rainbow copies of $C$.

In particular any graph on $m$ edges whose nonempty 2-core satisfies these conditions has the property in #811. Indeed one can add deleted leaves and isolated vertices in reverse order, using any fresh colour on each new edge. A prescribed colour offers $t$ choices at the attachment vertex. Only boundedly many vertices need to be avoided.

**Scope and background.** [Seijo's second note, Theorem 1](https://github.com/palmentropyc/erdos-811-b/blob/628e1e4eb6b04c7844a39844a1b147bf7c81c71b/PROOF.md) gives this conclusion with three spare colours if some ear has at least $6m^{2/3}$ edges. It also gives cases with more spare colours. We remove the extra length condition for three spare colours. We keep his explicit threshold on $t$. His reservations, the method of [e4886h](https://erdosproblemaday.com/submission/e4886h), and the operators of [6l5uar](https://github.com/6l5uar/erdos-811) underlie the proof. Our main step is to close a **collection** of ears simultaneously, using one omission at one end and two at the other across the entire collection. The [earlier single-cycle argument](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/12f64d20fc19ac4064315396621f1909c4598b93/PROOF.md) does not handle this joint constraint.

For example, write $m=2^J$ and take $q=\lfloor(m-3)/(12J+6)\rfloor$ disjoint cycles whose lengths sum to $m-3$ and differ by at most one. Alternatively identify one vertex from each cycle to create a single marked vertex of degree $2q$. In either example attach three leaves. For large $J$ the number of cycles grows like $m/(12J)$ and the longest has length $O(\log m)$. Three is sharp for the stated **density** theorem in the sense that two cannot work in general. With $m=2^d$ and a single cycle of length $m-2$, [Seijo's Remark 3](https://github.com/palmentropyc/erdos-811/blob/908025c4f06d005302c82bd12f58899817e54975/PROOF.md) applies a construction of 6l5uar giving only $O_m(n^{m-3})$ copies. The general existence classification is open.

## 1. Averaging colours without replacement

Use uniform probability measure on the vertices. A walk starts with density $n1_{\{u\}}$ and a colour $a$ acts by
$$
(T_a f)(y)=t^{-1}\sum_{x:\ c(xy)=a} f(x).
$$
These operators are symmetric contractions preserving constants and integrals. Their sum on the mean-zero space is $-I/t$. After one or more specified steps, a walk density has integral one, maximum at most $M=n/t=m+1/t$, and squared norm at most $M$. The notation $T_w$ means applying the letters in walk order.

**Averaging lemma.** Let $U$ be a set of at least $0.802m$ colours. Put $B=\lceil9J/4\rceil$. In a product of contractions on the mean-zero space, suppose $K\le2B$ designated factors are the operators of a uniformly random ordered sample of distinct colours from $U$. The other factors are fixed. The norm of the **average product** is at most $0.26^K$.

To prove this, use the unnormalised sum over injective samples. First sum the first designated position freely over $U$, leaving the other $K-1$ distinct. This places a fixed operator of norm at most $m-|U|+1/t$ in that position. Subtract the $K-1$ disjoint cases of coincidence with another designated position. For each such case first fix the common colour, leaving $K-2$ distinct positions drawn from $U$ minus that colour. The two fixed operators are contractions, with no commutation required.

More precisely, if $a_K(U)$ denotes the supremum of the average norm bound (norm **after** averaging) over all such products, $a_0=1$, the triangle inequality after division by the falling factorial gives
$$
a_K(U)\le
\frac{m-|U|+1/t}{|U|-K+1}a_{K-1}(U)
+\frac{K-1}{|U|-K+1}\max_{a\in U}a_{K-2}(U\setminus\{a\}).
$$
Omit the second term for $K=1$. Along the recursion $|U|-K+1$ never decreases. Initially $2B\le0.0013m$ (use $J\le1+\log_2m$), so this denominator is at least $0.800m$ throughout. Also $m-|U|+1/t\le0.200m$ throughout, since at most $2B$ colours can be lost. The coefficients are at most $0.250$ and $0.0017$. The induction follows from $0.250\cdot0.26+0.0017<0.26^2$.

## 2. A joint distribution for many prescribed ends

Let $q\ge1$ with $q\le m/900$. Take $q$ lists of slots, each with at least $2B+1$ slots, with $p$ slots altogether. Assume throughout this section that
$$
(p,h)=(\lfloor0.08m\rfloor,2)\quad\text{or}\quad
(\lfloor0.116m\rfloor,1).
$$
Choose $p+h$ distinct colours uniformly without replacement from an available palette, labelling the slots and $h$ extra places. Write $D$ for the number of available colours left after all these choices. Assume $D\ge0.918m$ for $h=2$ and $D\ge0.802m$ for $h=1$. Fix an arbitrary start vertex for each list. Repeated starts are allowed.

For a fixed labelling form a mixture of word tuples as follows.

1. Choose $h$ slots uniformly as an unordered subset of the $p-q$ slots that are not first in their lists. Replace their colours by the extra colours in fixed order of the chosen positions. This omits the $h$ original colours.
2. Arrange the lists in a chain. For each link between successive lists, pair $B$ nonfirst slots on each side, using disjoint slots for all links. Use a fixed pairing. Independently swap the two colours of each pair with probability $1/2$.

For each outcome take the product of the $q$ endpoint densities from the given starts, one for each resulting word. Average these products over the mixture to obtain $F$ of integral one on the product of $q$ vertex spaces. The colours initially labelling the slots and extra places are **not** averaged in this definition.

**Joint bound.** There is an initial labelling with
$$
\|F\|_2^2-1\le 0.098\quad(h=2),\qquad
\|F\|_2^2-1\le9.1\quad(h=1).
$$

**Proof.** Square the mixture by drawing two independent outcomes for the same random labelling. The inner product is $\prod_i g_i$, with $g_i$ the inner product of the two walk densities for list $i$. They are nonnegative and at most $M$. We first fix the choices of slots and swaps in both outcomes. We still average over the random injective initial labelling.

If the two sets of omitted slots differ, there is a colour variable used once in just one outcome. Use the least original slot index in the symmetric difference, without looking at the colour values. Root the chain at the list containing its surviving occurrence. Conditional on the other colours, averaging this variable bounds the root factor by $M/D$, where $D$ is the available palette size minus $p+h$. Indeed a uniform step on at least $D$ colours gives density at most $M/D$ at every vertex, and subsequent contractions preserve that pointwise bound by positivity. This variable occurs in no other factor. If the sets agree, root at the first list and use the trivial bound $M$.

Remove the root factor. Process the other lists with parents before children, moving away from the root. On a given link, ignore the slot pairs touched by either omission choice. Write $X$ for the number of remaining pairs swapped in exactly one outcome. Each provides **two distinct colour variables**, each occurring once in the child factor and once in the now removed parent factor, and nowhere else. These $2X$ variables occur after the fixed initial steps. Conditional on all other remaining colour variables they are a uniform injection from a palette of size at least $D$. This remains true successively because marginalising any subset of a uniform injection leaves a uniform injection. The already removed factors have been replaced by bounds independent of the labels. Nonnegativity permits each replacement.

Subtract the constant one from the two densities immediately after their initial steps. Their mean-zero parts have product of norms at most $M$. Move the later operators of one side across the inner product by symmetry. The $2X$ positions are now designated factors of a single product as in Section 1. Consequently the conditional mean of the child factor is at most $1+M(0.26)^{2X}$, including the case $X=0$. This argument averages the whole inner product, even when the variables occur on both sides.

Given the two omitted sets, the $X$ values are independent binomials with respective parameters $B-b_e,1/2$ on the links $e$, where $\sum b_e\le2h\le4$. The root depends on the swaps, but its bound does not, and the product uses every link once regardless of orientation. Thus the multiplier after the root is at most
$$
\prod_e(1+M z^{B-b_e})\le\exp\!\left(M z^B(q+16)\right)<1.0015,\qquad z=0.534 .
$$
Here $(1+0.26^2)/2\le z$. Concentrating all four losses on one link maximizes their additional cost since $z^{-a}+z^{-b}\le1+z^{-a-b}$. Also $z^{-4}<16$, $4^4 z^9<1$ and hence $m^2z^B\le1$. Finally $(1+1/m)(1/900+16/m)<0.00137$ and $e^x\le1/(1-x)$ for $0\le x<1$.

The coincidence probability of the two omitted sets is $1/\binom{p-q}h$. In the first application we require $D\ge0.918m$, in the second $D\ge0.802m$. The expected squared norm is at most
$$
1.0015\left(M/D+M/\binom{p-q}h\right).
$$
For $h=2$ use $p-q-1\ge0.078m$, $M/D\le1.09$. For $h=1$ use $p-q\ge0.114m$, $M/D\le1.25$. Substitution gives the stated bounds, so an appropriate labelling exists. $\square$

## 3. Closing and a simpler reservation for single ears

Choose the two labellings of Section 2 in succession from disjoint colours, for the two sets of prescribed ends. Call the mixtures $F,G$. For each ear, let there be any fixed intervening word of unused colours. All these words together must have distinct colours. Applying their product operator $T$ coordinatewise gives
$$
\langle TF,G\rangle\ge 1-\sqrt{0.098\cdot9.1}>0.05 .
$$
This follows by subtracting constants and using contraction on the product space. Some pair of outcomes therefore gives a product of normalised walk counts exceeding $0.05$. Indeed in each coordinate the inner product equals $n$ times the probability of walking from the first end to the second with the first word, intervening word and reversed second word, by symmetry. **This conclusion holds for every choice of the intervening words after fixing the reservations.**

For individual long ears outside this collection use the simpler argument of Seijo's Lemmas B–C. Here are details so no existence estimate is needed as a black box. Let $p_0=\lceil 3J/2\rceil$, $h_0=\lfloor p_0/2\rfloor$. At one end take $p_0+1$ slots, the first always used, labelling them uniformly with distinct available colours. Average the endpoint density over all ways of skipping $h_0$ of the other slots, keeping the rest in order. With $D_0$ colours left after allocating these slots, the expected squared norm is at most
$$M\left(\binom{p_0}{h_0}^{-1}+1/D_0\right).$$
Indeed in two independent choices of omissions, coincidence costs at most $M$, and otherwise some colour occurs only once, giving the conditional bound $M/D_0$ as at the root above. We have $\binom{p_0}{h_0}\ge2^{p_0}/(p_0+1)\ge10m$, since $2^{J/2}/(1.5J+2.01)$ alone is slightly below 10 at $J=16$ but $p_0+1=25$ there, and for $J\ge17$ the ratio is above 10 and increasing. Whenever $D_0\ge0.59m$ this gives a labelling with squared norm below $1.8$. Use it successively at the two ends. The same closing argument gives a normalised walk count above $0.2$ for some choice of omissions for any intervening word.

**From walks to copies, with an explicit threshold.** For a fixed word of length $\ell_i\ge3$ let $a_i$ be $n/t^{\ell_i}$ times the walk count with the prescribed ends. During successive realisations at most $m(\ell_i-1)t^{\ell_i-2}$ walks are unusable. Indeed for any interior position there are at most $m$ marked, already placed or previously visited vertices to avoid since $v(C)\le e(C)\le m$. Given the prefix, hitting one of these vertices offers at most $m$ choices, and the final step to the prescribed endpoint is forced if it exists. Equal prescribed ends are allowed. A uniform lower bound on the normalised usable count is therefore $(a_i-b_i)_+$ with $b_i=M m(\ell_i-1)/t$.

For the joint closing we have
$$
\mathbb E\prod_i (a_i-b_i)_+\ge
\mathbb E\prod_i a_i-\sum_i b_i\mathbb E\prod_{j\ne i} a_j
$$
by telescoping. The expectation uses independent draws from the two fixed mixtures. Deleting a coordinate replaces $F,G$ by their marginals in the product formula for the inner product, since each single density has integral one. Write $P_i$ for averaging in coordinate $i$ and regarding the result as constant in that coordinate. It is an orthogonal projection commuting with $T$, since all colour operators preserve constants and integrals. Put $E_0=\mathbb E\prod_j a_j$, $E_{-i}=\mathbb E\prod_{j\ne i}a_j$ and $r=\sqrt{0.098\cdot9.1}<0.945$. We have
$$
|E_0-E_{-i}|=|\langle T(I-P_i)F,(I-P_i)G\rangle|\le r,
$$
because each projection onto the orthogonal complement kills constants. In the application below the total length of the joint ears is at most $0.4m$, giving $b_*:=\sum_i b_i\le0.4(1+1/m)/8<0.05001$. Hence the expected product of usable lower bounds is at least $(1-b_*)E_0-b_*r\ge 1-r-b_*>0.004$. Some pair of outcomes attains this bound. For individual closings of length at most $0.2m$, even a normalised count above $0.03$ gives a usable normalised count above $0.004$, since $b_i\le0.2(1+1/m)/8$. Hence in either case there are $\Omega_m(n^{\sum_i(\ell_i-1)})$ ways to realise the required interiors, by multiplying the usable counts successively and using $t/n=1/M$.

## 4. Fitting the reservations into the graph

First place additional marks inside long ears so each resulting long ear has length at most $m/5$ and at least $12J+6$. Indeed $\lfloor m/5\rfloor\ge2(12J+6)$, so one may repeatedly cut off $12J+6$ edges while an ear is too long. Tiny and short ears are unaffected. We use these refined ears and the enlarged set of marks throughout the construction.

Place all marked vertices and all interiors of tiny ears uniformly and injectively. There are at most $\sqrt m/4$ tiny edges. Two edges share a colour with probability at most $t/(n-3)\le2/m$ by revealing all but one endpoint, also for adjacent edges. The union bound leaves at least half the placements rainbow there. Fix any such placement. The used colours will stay unavailable.

We will use the following greedy observation from Seijo's Step 3. For an ear of length $\ell\ge3$, choose any available word of length $\ell-3$. If the set $S$ of colours still available has $\rho\ge0.52m$ members, we can finish with three distinct colours in $S$. To check this let $f$ be the walk density after the prefix, possibly the starting density, and evaluate $H(a,b,c)=(T_c T_b T_a f)(v)$ at the required end. For fixed $a$, $\sum_{b\in S}T_bT_a f$ has integral $\rho$ and maximum at most $M$, as the sum of all colour operators on a probability density is at most $M$. The union of the $S$-neighbourhoods of $v$ has $t\rho$ vertices. It follows that
$$
\sum_{b,c\in S} H(a,b,c)\ge M(2\rho-M).
$$
For each of the three patterns of two equal letters, fix the repeated letter and sum over the remaining letter. The same maximum bound and preservation of upper bounds by later steps give at most $M$ for this sum. Thus some distinct triple has $H\ge M(2\rho-M-3)/\rho^2>0.03$, as needed in Section 3.

If long ears contain fewer than $m/5$ edges altogether, embed all remaining ears by this observation since fewer than $0.301m$ colours are required in all. Otherwise take a minimal initial segment of the long ears, in any fixed order, of total length $A\ge m/5$. By minimality $A<2m/5$. These are the $q$ joint ears. We have
$$
q\le 1+\frac{m}{5(12J+6)}\le m/900 .
$$

Reserve the two families from Section 2 for them. The number of slots excluding the extra places is $p_1=\lfloor0.08m\rfloor$ at the first ends and $p_2=\lfloor0.116m\rfloor$ at the second ends. Give every end at least $2B+1$ slots. This is feasible because
$$
2(2B+1)\le 9J+6\le12J+6,\quad
q(2B+1)\le \frac{(4.5J+3)m}{5(12J+6)}+(4.5J+3)<0.078m.
$$
Here $(4.5J+3)/m<0.0013$ and the coefficient in the first term is at most $0.0766$. Distribute the rest arbitrarily respecting the individual length upper bounds on the sum of the two ends. There is enough room since $p_1+p_2\le0.196m\le A$. After the first reservation, including its two extra places, at least $m-\sqrt m/4-p_1-2\ge0.918m$ colours remain. After both, including all three extra places, at least $0.802m$ remain. Consequently the mixtures can be fixed as claimed.

For each remaining long ear, called ordinary, reserve $2p_0+2$ colours by Section 3, with $p_0+1$ at each end. This is at most $0.26$ times its length since $2p_0+2\le3J+3$. If the short ears have total length $a\le0.1m$, the ordinary ears have total length at most $0.8m-a$. Thus at least
$$
0.802m-0.26(0.8m-a)\ge0.594m
$$
colours are left even at the last ordinary reservation, validating the required $D_0$. After allowing also for all short ears there remain at least $0.594m-0.74a\ge0.52m$. Hence the greedy observation embeds every short ear while leaving all reservations untouched.

Next embed ordinary ears one by one. For length $\ell$ and reservation size $R_0=2p_0+2$, the intervening word needs $\ell-R_0+2h_0$ colours. Just before this step the free count outside all pending reservations is
$$
m-e(C)+ A-(p_1+p_2+3)+
\sum_{\text{pending ordinary }i}(\ell_i-R_0).
$$
It is sufficient since $m-e(C)\ge3$ and $A-p_1-p_2\ge0.004m\ge 2h_0$. After closing each ear release its skipped colours. The count assumes exactly this release.

Finally there are at least $A-p_1-p_2$ free colours, enough to fill all intervening words of the joint ears. Close these simultaneously by Section 3. Every edge now has a distinct colour. For $s$ initially placed vertices we have at least $(n/2)^s/2$ rainbow choices since $s\le m$ and $n\ge2m$. Each individual or joint closing contributes a factor at least $0.004\, n^{\sum_i(\ell_i-1)} M^{-\sum_i\ell_i}$ for its interiors. There are at most $m$ closings and the total length used is at most $m$. Thus for the core we may take the explicit density constant $\tfrac12[500(m+1)]^{-m}$ throughout $t\ge8m^3$. $\square$

The result covers long subdivisions, unions of cycles, and graphs with several cycles through a common vertex under the stated conditions. A large number of very short ears, and the general case with fewer than three spare colours, remain outside this argument. No priority claim or human review is asserted.
