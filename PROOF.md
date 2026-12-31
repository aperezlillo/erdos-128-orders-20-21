# Two directions and four exclusions for Erdős problem 616

**aperezlillo · 31 December 2026 · Research draft**

**Claim.** Let $\mathcal F$ be a family of $r$-sets, $r\ge3$, in which every nonempty subfamily on at most $3r-3$ points has nonempty intersection. Then
$$
\tau(\mathcal F)\le\left\lceil\frac{3120r}{15601}\right\rceil .
$$

This is a proposed partial result. The argument builds on the minimum-pair method of Erdős, Hajnal and Tuza, the lists and split symmetry of Davis and collaborators, the pair supports and nested exchanges of López, and the adaptive exclusions and choice of cheap directions of Osorio Oviedo. See README for links and scope. We give all details because the error accounting is essential.

## 1. Parameters

Suppose $\tau>t\ge1$ for an integer $t$, and $3120(r-5t)\le t$. We will derive a contradiction. Each set of at most $t$ points is missed by some edge. We may work with a finite family by taking one edge, branching on its points, taking an edge avoiding all choices so far at each node, and continuing through depth $t$. A transversal of size at most $t$ could follow the branches using its own points, but the next edge at depth $t$ would miss it.

The excess of a list of $n$ edges is $nr$ minus the size of their union. For empty total intersection it is at most $(n-3)r+2$, also with repetitions. Every pair meets since $2r\le3r-3$. Every triple meets since otherwise its three pairwise intersections are disjoint and the excess is at least three. Thus the minimum pair intersection $m$ exceeds $t$. Cover such an intersection by $k=\lceil m/t\rceil$ sets of size $t$ in it and take an edge missing each. Each added edge hits the original union in at least $m+t$ points. Hence $(k-1)r-(k+1)m-kt+3>0$. For $k\ge3$, replacing $m$ by $(k-1)t+1$ and $r$ by $(11t+1)/2$ gives at most $-(k-3)(k-3/2)t+(3-k)/2$. Therefore $k=2$ and $3m+2t\le r+2$. Write
$$
m=t+s,\quad z=r+2-5t=3s+D,\quad u=s+D,\qquad
s\ge1,\ D\ge0,\quad t\ge3120u,
$$
where $u\le r-5t$. A unit is a $t$-set. All decimals below are exact.

When $|A\cap B\cap C|\le t$,
$$
|A\cap(B\cup C)|\le 2t+s+D. \tag{1}
$$
Indeed, a fourth edge missing a unit in $B\cap C$ containing the triple intersection hits $B\cup C$ in at least $2m+t-|B\cap C|$ points. Apply the excess bound.

## 2. Lists and comparison

On $B,C$ with $P=B\cap C$ of size $m+x$, $0\le x\le4D$, put $V=B\cup C$. Pack disjoint $(s+x)$-sets in $P$ outside a specified set of at most $s+4D$ points, until fewer than $s+x$ available points remain. For each take an edge $E$ missing the rest of $P$. The entries are distinct by triple intersection. Their number $N$ satisfies $N\ge (t-4u)/(s+x)$.

Put $l=s+x-|E\cap P|$ and $\lambda=l+(|E\cap B|-m)+(|E\cap C|-m)$. Both are nonnegative. By (1), $l+|E\cap B|-m\le D$ and likewise for $C$. Counting gives
$$
|E\cap V|=2t+s-x+\lambda,\qquad |E\cap(V\setminus P)|=2t-2x+\lambda+l .
$$
For distinct entries $E,F$ the four edges $B,C,E,F$ have empty intersection. Therefore
$$
|(E\cap F)\setminus V|\le D+x-\lambda_E-\lambda_F,\qquad
|E\cap F|\le2t+D-x. \tag{2}
$$
For the latter bound average the two sizes on $V\setminus P$ and use $\lambda\ge l$. For two independent uniform entries, including repetitions, the mean overlap outside $V$ is at most
$$
v(x)=D+4.02x+3.02s . \tag{3}
$$
Indeed the repetition contribution is bounded by $(3t+2s+D+x)/N\le3.02(s+x)$. For different lists the expected overlap outside both defining unions is at most the mean of their two bounds, by $2ab\le a^2+b^2$ applied to point probabilities.

A row $R$ has size $2t-a$ and will have one of two forms.

* Ordinary rows are exact pair intersections of size at most $2t$.
* Trimmed rows are pair intersections trimmed from at most $2t+D$ to $2t$, with at least twelve edges $A$ each missing at most $2D$ of the row and any two of these edges meeting in at most $5D$ points outside it.

For either kind of row we have the **hit bound**
$$
|H\cap R|\ge t-a-D\qquad\text{for every edge }H. \tag{4}
$$
For ordinary rows (4) follows from (1) at one defining edge, subtracting its intersection with $H$, unless the triple has more than $t$ points, when it is immediate. The same proof works when trimming costs at most $D$. This covers every trim used below.

Here is the comparison used below for rows with (4) and $0\le a,b\le200u$:
$$
|R\cap S|\ge t-a-b-s-7D . \tag{5}
$$
We record details. For complementary exclusions on a trimmed row, choose $H,J$ missing respectively a unit and its complement in the row. At most five witnesses $A$ can have $|A\cap H\cap J|>t$, since six would use more than $6t-75D>r$ points in $H$ outside $R$. For each good witness (1) gives $|(A\cap H)\setminus R|\le s+5D$ by subtracting the part of $A$ in $R\cap(H\cup J)$, of size at least $2t-4D$. For an ordinary row, $H$ missing a unit of it gives $|(A\cap H)\setminus R|\le a+s+D$ for both defining edges by (1).

Suppose $|R\cap S|=t-d<t$. First choose $H$ missing a unit of $R$ containing $R\cap S$. The set $S\setminus(R\cup H)$ has size at most $d+D$ by (4). Two good witnesses of $R$ each have at least $d-b-a-s-6D$ points there by (4) for $S$. They overlap there by at most $5D$. Thus $d\le2a+2b+2s+18D$. If either row is ordinary take that one as $R$.

Choose a new edge $H$ missing $R\cap S$ and $d$ further points of $S\setminus R$ selected below. Write $h=|H\cap R|\le t+d$. For ordinary $R$ fix a defining edge $A$ and choose these $d$ points outside $A$ if possible, otherwise using all points outside $A$ first. We claim $|(A\cap H)\setminus R|\le a+s+2D$. If $h\le t$ this follows from (1) on the defining pair and $H$. Otherwise take $J$ missing $t$ of the $h$ points. Then $|A\cap H\cap J|\le d+a+s+D<t$ by the ordinary complementary estimate on $J$. Inside $R$, $H,J$ together cover at least $2t-a-D$ points by (4), proving the claim by (1). If fewer than $d$ points were available outside $A$, $H$ would have at least $t-b-D$ points in $A\setminus R$, impossible. Otherwise (4) gives $|(A\cap H)\setminus R|\ge d-b-2D$ and (5) follows.

If both rows are trimmed, $d\le2s+18D$. From the first choice of $H$ take seven good witnesses of $R$, each meeting $S\setminus R$ in at most $d+s+6D$ points. Choose the $d$ further points outside all seven, possible since $|S\setminus R|=t+d$. For the new $H$ choose $J$ missing a unit of $R$ containing as much of $H\cap R$ as possible. At least one of the seven has triple intersection at most $t$, since six bad witnesses would use more than $6(t-d)-75D>r$ outside the row. The union of $H,J$ covers at least $2t-2D$ of $R$ by (4). Thus $d-2D\le|(A\cap H)\setminus R|\le s+5D$, proving (5).

For a target $R^*$ of size $2t$ supported by $R$, set $j=|R^*\setminus R|$. Then $a\le j$ and $|R\setminus R^*|=j-a$. Hence (4),(5) give target hits at least $t-j-D$ and target intersections at least $t-j-j'-s-7D$.

## 3. Three disjoint units

Start with a minimum pair. In its list with no points forbidden, choose a third edge with $\lambda\le D/2$ by (2). Call the three edges $A_i$, union $U$, common intersection size $q\le s$. With distinct $i,j,k$, put $|A_j\cap A_k|=m+x_i$. Thus $X_0=\sum x_i\le D/2$. Define
$$
G_i=((A_j\cap A_k)\setminus A_i)\cup(A_i\setminus(A_j\cup A_k)),\quad w=D+q-X_0 .
$$
Draw $E_i$ independently from lists on $A_j,A_k$ excluding the common part from the packed sets. By the quartet bound $|E_i\cap U|\le2t+w$. Its mean size $d_i$ on $G_i$ is at most $w+2x_i$ by subtracting the size on $A_j\cup A_k$ and adding at most $s+x_i$.

On $G_k$ write $f_i,f_j$ for inclusion probabilities and $f=(f_i+f_j)/2$, with integrals denoting sums. Then
$$
\int f^2\ge\int f_i f_j\ge t-B_k,\quad
B_k=d_i+d_j-s+(v(x_i)+v(x_j))/2.
$$
This subtracts the overlaps in $G_i,G_j$ and outside $U$ from $m$. In particular
$$
B_k\le 3D+4.02s-2X_0+4.01(x_i+x_j)\le4.02u,\qquad
\sum B_k\le10.01D+12.06s.
$$
Put $e_k=\int f-t$. We have $\sum e_k\le 1.5w$ by summing the sizes in $U$, and $e_k\ge-B_k$. Also $\int_{G_k} f_i\le t+w-d_i+B_j$, subtracting the overlap with $E_k$ in $G_j$. Thus $e_k\le w+4.02u$. Consequently
$$
\sum (e_k)_+\le5.52u
$$
by distinguishing zero, one, two or three positive terms. Take $X_k$ to be a unit on the largest values of $f$ in $G_k$ (the private part alone has at least $t$ points). Its integral of $f$ is at least $\int f^2-(e_k)_+$, by reducing the weights $f$ to mass at most $t$ and using the top $t$ values. Put $R_i^*=X_j\cup X_k$ and $b(E_i)=|R_i^*\setminus E_i|$. Then
$$
\sum_i\mathbb E b(E_i)\le31.06D+35.16s. \tag{6}
$$

For two distinct uniform entries in each list write $a_0=2t-|E\cap F|$ (signed). With independent draws, summing overlaps on the two target regions per list gives at least $6t-2\sum B_k$ by $f_i^2+f_j^2\ge2f_if_j$. On the diagonal the summed size per list in these regions is at most $2t+w$. Removing the diagonal therefore gives
$$
\sum_i \mathbb E a_0\le20.06D+24.16s. \tag{7}
$$
Indeed $N\ge3116$ and each regional signed deficit per list before conditioning is at least $-w$, so the increase per list is at most $(2\sum B_k+3w)/3115$.

Retain a pair if ordinary or if its first entry has at least twelve other entries meeting it in more than $2t$ points. The discarded proportion is below $.004$. For an oversized retained pair trim preferentially keeping target points. To check the witnesses, write $W=E\cap(V\setminus P)$. For a neighbour $F$ meeting $E$ in more than $2t$, at most $D+x-\lambda_E-\lambda_F$ common points are outside $W$ by (2). Thus $|W\setminus F|\le D-x+l_E-\lambda_F$. Adding the outside cost of the defining neighbour shows every such witness misses at most $2D$ of the row. Two witnesses overlap outside by at most $5D$ by (2). Moreover the target avoids $P$ and lies in $V$, so
$$
j\le \tfrac12(b(E)+b(F))+D+s
$$
by using the same estimate in both orders.

For each list minimize over retained pairs the following cost, justified in Section 4:
$$
C_i=\begin{cases}
j+4a+18D+7s &\text{ordinary},\\
j+39D+7s &\text{trimmed}.
\end{cases}
$$
For an ordinary pair $b(E)+b(F)+4a_0+18D+7s\ge C_i$. For a trimmed pair the same score is at least $2C_i-K_0$ where $K_0=66D+9s$, by $a_0\ge-D$. Each score is at least $14D+7s$, so (6),(7) imply
$$
\sum_i\max(14D+7s,\min(C_i,2C_i-K_0))\le 198D+189s=:M .
$$
Indeed the unconditional sum of expected scores is at most $2(31.06D+35.16s)+4(20.06D+24.16s)+54D+21s$. Divide by $.996$ to allow the discards.

Relabel so $C_1\le C_2\le C_3$. Then
$$
C_1+C_2\le132D+126s,\quad j_1+j_2\le96D+112s,\quad j_1\le56u. \tag{8}
$$
For the first bound, if all costs are below $K_0$ use $(M+3K_0)/3$. If the third alone is above it, $2C_1+2C_2+C_3\le M+2K_0$ gives $(M+2K_0)/2.5$. If only the first is below it, use $\min(2C_2,C_1+C_2)$ with $2C_1+C_2+C_3\le M+K_0$, giving $(M+K_0)/2$. Otherwise use $2M/3$. For the last two bounds use $j_i\le C_i-18D-7s$ and $2C_1\le C_1+C_2$.

For the third target only, replace the supporting pair by a retained pair minimizing $j_3$. There exists such a pair with $j_3\le65u$. Indeed each individual mean $\mathbb E b(E_i)$ is at most $32.16u$. In the proof of (6), $w-d_i+B_j=w+d_k-s+(v(x_i)+v(x_k))/2\le3D+4.02s+2.01X_0\le4.02u$, so $e_k\le4.02u$. Each of the two regions costs at most $2(4.02+4.02)u$. For the pair take the sum of the individual losses and divide its expectation by $.996$.

## 4. Completing a split with a fixed partner

Take one of the first two targets $R^*=P\cup Q$, partitioned into arbitrary units. Use its minimizing row $R$. We prove there is a unit $L$ outside $R^*$ such that $P\cup L,Q\cup L$ have supporting rows with target losses at most $C_i$. In particular no supporting row used here has size deficit greater than $200u$.

Choose a unit $T$ of $R$ containing $P\cap R$, using $R\setminus R^*$ as far as possible before using points of $Q$. Let $H$ miss $T$, and write $\ell=|(R\setminus T)\setminus H|\le D$ by (4). In the ordinary case take $A$ to be one defining edge. In the trimmed case take $J$ missing $R\setminus T$ and a witness $A$ with $|A\cap H\cap J|\le t$ as in Section 2. Write
$$
p_T=|T\setminus A|,\quad p_Q=|(R\setminus T)\setminus A|,\quad p=p_T+p_Q,\quad \alpha=|A\cap H|-m .
$$
For an ordinary row $p=0$ and $\alpha\le D-\ell$ by (1) with its defining pair. For a trimmed row $p\le2D$ and $\alpha\le2D+p_T$ by (1) on $A,H,J$, subtracting the part of $A\cap J$ in $T$.

Take $H'$ missing a unit of $A\cap H$ containing $A\cap H\cap R$. Put
$$
c=|A\cap H\cap H'|,\quad \beta=|A\cap H'|-m,\quad \gamma=|H\cap H'|-m .
$$
Then $c\le s+\alpha$, so $\beta,\gamma\le D$ by (1). We have
$$
|(R\setminus T)\cap H'|\le\ell+p_Q,\quad |T\setminus H'|\le a+D+\ell+p_Q .
$$

Make lists on $(A,H)$ and $(A,H')$, excluding the triple intersection from the packed sets. The entries will be denoted $E,F$ respectively. Our new supporting pairs will be $(H',E)$ and $(H,F)$. For clarity, on either defining pair $B,C$ denote the fixed partner by $B_0$. It meets $B\cap C$ only in the excluded triple. The calculations (2) still apply to $B_0$ paired with a list entry, since their intersections on $B\cap C$ are disjoint. In those calculations $l_0=s+x-c$ may be negative but $\lambda_0\ge l_0$ still holds. In particular intersections have size at most $2t+D$. If the fixed partner has fewer than twelve oversized neighbours, discard all of them. Otherwise any oversized pair can be trimmed. Indeed among the neighbours the calculation on $W=B_0\cap(V\setminus P)$ of Section 3 applies unchanged, since
$$
(D-x+l_0-\lambda_F)+(D+x-\lambda_0-\lambda_E)\le2D .
$$
Here $P,V$ in the definition of $W$ refer to the current defining pair as in Section 2. Thus the trimmed rows have the required witnesses.

There are at least $779$ entries per list. Write $U=A\cup H\cup H'$. By averaging after the discards there exist retained $E,F$ such that
$$
|(E\cap F)\setminus U|\le v_*:=1.04\big(D+2.01(\alpha+\beta)+3.02s\big),
$$
since $1/(1-11/779)^2<1.04$.

We count their common points in $L_0=(H\cap H')\setminus A$. The portion in $A\cap(H\cup H')$ is at most $2s+\alpha+\beta$. In the part of $H'$ private to it within the triple the cost is at most $c+D-\beta-\gamma-s$, by subtracting $|E\cap(A\cup H)|\ge2t+s-\alpha$ from $|E\cap U|\le2t+c+D-\alpha-\beta-\gamma$. Interchanging $H,H'$ bounds the private part of $H$ by $c+D-\alpha-\gamma-s$. These costs sum to at most $2(c+D)$.

In the private part of $A$ the cost is at most
$$
|E\cap A|-|E\cap R|+p+|R\setminus(H\cup H')|
\le 2a+s+3D+p+p_Q+\ell .
$$
Indeed $|E\cap A|\le m+D$ by (1) on $A,H,E$, $|E\cap R|\ge t-a-D$ by (4), and $|R\setminus(H\cup H')|\le a+D+\ell+p_Q$ by (4) and $|R\cap H\cap H'|\le p_Q$. It follows that
$$
|E\cap F\cap L_0|\ge t-b,\qquad
b=2a+2s+2\alpha+5D+p+p_Q+\ell+v_* . \tag{9}
$$
Choose $M_0\subseteq E\cap F\cap L_0$ of size exactly $\min(t,|E\cap F\cap L_0|)$, so $|M_0|\ge t-b$. Extend $M_0\setminus R^*$ to a unit $L$ outside $R^*$.

For $P\cup L$ count the points of $P\cap R$ in $E\cap H'$ and the points of $M_0$ outside $Q$. These two counts are disjoint since $H$ misses $T$. For $Q\cup L$ count the points of $Q\cap(R\setminus T)$ in $F\cap H$ and those of $M_0$ outside $P$, subtracting at most $p_Q$ for double counting. Write $j_P=|P\setminus R|$, $j_Q=|Q\setminus R|$. Then $|M_0\cap Q|\le j_Q+p_Q$ and $|M_0\cap P|\le j_P$. The needed omissions are
$$
\begin{aligned}
|T\setminus E|&\le a+D+\ell+p_Q+s+\alpha,\\
|(R\setminus T)\setminus F|&\le a+2D+\ell+p+s+\beta .
\end{aligned}
$$
The first follows from (4) and $|E\cap(R\setminus T)|\le \ell+p_Q+s+\alpha$. For the second, $|F\cap T|\le |T\setminus H'|+p_T+s+\beta$ and use (4) again. Also $|Q\setminus(R\setminus T)|=\max(j_Q,a)$ by the choice of $T$.

Combining, the two target deficits before trimming are at most
$$
j+2a+s+2D+2\ell+p_Q+b+
\max(2p_Q+\alpha,\ p+\beta).
\tag{10}
$$
When trimming, keep target points first, so the estimate persists. In the ordinary case the expression is at most $j+4a+18D+7s$. Indeed $2\alpha+\ell\le2D$, $v_*\le5.221D+3.141s$, and the terms in (10) apart from $j+2a+b$ are at most $s+5D$. In the trimmed case $v_*\le11.492D+3.141s$. More precisely $2\alpha+p+p_Q+\ell\le9D+p_T$, while $\max(2p_Q+\alpha,p+\beta)\le6D-p_T$. Thus the coefficient of $D$ in (10) is at most $5+9+11.492+2+2+2+6=37.492$. This gives the stated $j+39D+7s$.

## 5. Two directions

Write $X,Y,Z$ for the three units so the first two targets are $X\cup Y$ and $X\cup Z$, respectively. Set $\eta=139u$ and $\eta_0=200u$. By (5),(8) any completed targets from different directions meet in at least $t-\eta$. A completed target and an initial target in a different direction meet in at least $t-\eta_0$ (use $C_2\le125u$ by (8), $C_1\ge7u$ and the new $j_3\le65u$).

For $I\subseteq X,J\subseteq Y$ of equal size, complete the split
$$
(X\setminus I)\cup J,\qquad I\cup(Y\setminus J)
$$
by $L_Z(I,J)$. Choose the same completion when complementing both arguments. Put $D_Z=Z\setminus L_Z$, $E_Z=L_Z\setminus Z$, both of size $d_Z$. Use $L_Y(I',N)$ analogously for $N\subseteq Z$. Comparing with the initial target $Y\cup Z$ gives $d_Z\le |I|+\eta_0$, and similarly for $d_Y$.

For $I\subseteq I'$ put $j=|J\cap D_Y|$, $n=|N\cap D_Z|$ and $e=|E_Y\cap E_Z|$. Comparing the first completed target above with the second using $I',N$ gives
$$
j-n+d_Z-e\le\eta . \tag{11}
$$
Indeed their overlap in $X,Y,Z$ is respectively $|I'|-|I|,|J|-j,t-|I'|-d_Z+n$. For equal $I,I'$ the reverse inequality $n-j+d_Y-e\le\eta$ holds too, giving $|d_Y-d_Z|\le2\eta$.

We show that for every exchange size $5\eta<b\le\lfloor t/2\rfloor$,
$$
d_Y,d_Z\le 2\eta. \tag{12}
$$
Fix $I'$ and two disjoint $b$-sets $N_1,N_2$ in $Z$. Write $D_i=D_Y(I',N_i)$ of sizes $d_i$. For every $b$-set $J$ use (11) twice with $I=I'$. Since $N_1,N_2$ are disjoint and $e_i\le\min(d_i,d_Z)$,
$$
|J\cap D_1|+|J\cap D_2|\le\min(d_1,d_2)+2\eta .
$$
If the union fits in $J$ both sizes are at most $2\eta$. Otherwise both are at least $b-2\eta$. In the latter case the union has at least $2b-4\eta$ points. Indeed a maximizing $J$ counts $b$ plus the intersection size, truncated at $2b$. If the intersection has size at least $b$, use instead the bound $d_Z+2\eta\le b+\eta_0+2\eta$ to exclude this when $b>\eta_0+2\eta$, which holds here. Then the intersection has size at most $\min(d_1,d_2)+2\eta-b$.

First take $b=\lfloor t/2\rfloor$. For a fixed common argument $I'$, the two functions are either both small everywhere or both large everywhere, by the dichotomy and $|d_Y-d_Z|\le2\eta$ (here $b>6\eta$). If some $I'$ is large, every other $b$-set of $X$ is large as well. To see this, for two sets differing by one element, use (11) with the same $J,N$ and allow an extra one for the one common-coordinate point lost in comparing the overlaps. Adding the two comparisons gives size difference at most $2\eta+2$ between the two directions with these arguments. The gap exceeds this and successive swaps connect all choices.

Choose $I_1,I_2$ of size $b$ with intersection $\lfloor b/2\rfloor$ and disjoint $N_1,N_2$ of size $b$. Each pair $D_Y(I_i,N_1),D_Y(I_i,N_2)$ has union of size at least $2b-4\eta$. Any two sets from different pairs overlap in at most $2\eta+\eta_0$. Indeed if their second arguments coincide, complement both arguments for one of them. Now the second arguments are disjoint and the first arguments intersect in at least $\lfloor b/2\rfloor>2\eta+\eta_0$. If the overlap were larger than $2\eta+\eta_0$, choose $J$ of size $h=2\eta+\eta_0+1$ within it and $I$ of the same size within the first-argument intersection. Applying (11) twice forces $2(h-\eta)\le d_Z(I,J)\le h+\eta_0$, impossible. The two unions therefore give $4b-8\eta-t\le4(2\eta+\eta_0)$, contrary to $t>16\eta+4\eta_0+2$. This proves (12) at the half size.

For smaller $b$, extend $I$ to a half-size $I'$ and choose $N$ of half size minimizing $|N\cap D_Z(I,J)|$. By (11) and the half-size result,
$$
d_Z\le3\eta+\max(0,d_Z-\lceil t/2\rceil),
$$
so $d_Z\le3\eta$. This excludes the large branch when $b>5\eta$. Interchange $Y,Z$ for the other direction.

## 6. Four edges

Set $a=\lfloor(t-3u)/3\rfloor$ and choose $W\subset X$ of size $a$. Take three disjoint $a$-sets $N_i\subset Z$. By (12) the three missing sets $D_Y(W,N_i)$ fit inside one $a$-set $J\subset Y$ since $6\eta\le a$. For this $J$, some choice $N=N_i$ has $|N\cap D_Z(W,J)|\le 2\eta/3$ by disjointness. For the chosen arguments $|J\cap D_Y(W,N)|=d_Y$. Thus (11) gives
$$
|E_Y\cup E_Z|=d_Y+d_Z-e\le5\eta/3\le232u .
$$

Take $B$ missing $W\cup(Y\setminus J)$ and $C$ missing $W\cup(Z\setminus N)$. Write $K=X\cup Y\cup Z$, $K'=K\cup E_Y\cup E_Z$. By the initial hit bounds and the completed targets consisting of the omitted sets plus their completions,
$$
|B\cap K'|+|C\cap K'|\ge 4t-j_1-j_2-C_1-C_2-4D\ge4t-238u.
$$
Also $|B\cap K|\ge2t-j_1-C_1-2D-2\eta\ge2t-402u$.

Choose $A$ from the initial list for $Y\cup Z$ with
$$
b(A)\le140u,\qquad v=|(A\cap B\cap C)\setminus K|\le 7t/80 .
$$
Outside $U$ the mean triple overlap is at most $\sqrt{(3t+405u)3.02u}$ by (3) and Cauchy–Schwarz, using $x_i\le D/2$ and $r\le5t+3u$. Inside $U\setminus K$, the list entry has at most $w+b(A)$ points. Thus the two failure probabilities sum to at most
$$
32.16/140+\tfrac{80}{7}\left(\sqrt{(3+405/3120)3.02/3120}+(1+32.16)/3120\right) <1.
$$

The edge $A$ has at most $3u$ points in $X$, since its size on its own $G_i$ is at most $w+2x_i$. The common intersection of $A,B,C$ inside $K$ lies in $(A\cap X)\cup J\cup N$. Choose $F$ missing this latter union, the whole exterior common intersection, and at least $a-v$ points of $W$. This is feasible because $3a+3u\le t$ and $v<a$.

Write $x=|F\cap X|, y=|F\cap Y|$. We have $y\le t-a$, $x\le t-a+v$ and $x+y\ge t-j_1-D$. Thus $\min(x,y)\ge a-v-j_1-D>5\eta$. Choose a unit in $X\cup Y$ with at least $t-j_1-D$ points in $F$, and more than $5\eta$ points in each part. If $x+y\le t$ simply extend its hits. Otherwise take a subset of the hits of size $t$ retaining at least $\lfloor5\eta\rfloor+1$ from each part. The complementary unit has a completion as in (12), by using the smaller of the two exchange sizes. At most $x+y-(t-j_1-D)$ of $F$ lies in that complementary unit. Its completed target is hit in at least $t-C_1-D$ points, of which at most $2\eta$ are outside $K$. Therefore
$$
|F\cap K|\ge 2t-j_1-C_1-2D-2\eta\ge 2t-402u.
$$

Count the excess of the four edges inside $K'$. Their union there has size at most $3t+232u-a+v+3u$, since $B,C$ miss $W$, while $A,F$ use at most $3u+v$ of it. The incidence lower bounds have counted $A,F$ only in $K$ and $B,C$ in $K'$. For a common point of $A,B,C$ outside $K$ already counted via $B,C$ in $K'$, adding $A$ contributes one further incidence. For a common point outside $K'$ it contributes two when all three are counted. Thus at least $v$ further excess incidences are available in either case. The four edges have empty intersection, yet their excess is at least
$$
5t+a-(238+140+402+232+3)u
=5t+a-1015u>5t+3u\ge r+2
$$
since $a\ge1039u-1$. This contradiction proves $3120(r-5t)>t$ whenever $\tau>t$. Apply this with $t=\lceil3120r/15601\rceil$ to prove the claim. $\square$
