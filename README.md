# A density reduction for Erdős problem 644

**aperezlillo** · 31 December 2026

[PROOF.md](PROOF.md) is a proposed **partial result** for families of sets in which every list of $r$ edges has a transversal of at most two points.

* For $r=7$, if the global transversal number exceeds $3k/4$ by a fixed positive fraction of $k$ on at most $9k/4$ points, then after deleting at most $\sqrt{k}$ points there must still be a family with linear transversal number made up of profiles of polynomially small density. This holds for every partition into at most $c\log k$ blocks, where the constant depends on the excess above $3k/4$.
* For every fixed $r\ge3$, the limiting maximum transversal number divided by $k$ exists on $O(k)$ points under the density and block conditions of Theorem 2. It agrees with the full-profile limit under the same budgets. For seven rows the value is $3/4$ when the allowed number of points is $Ck$ with $7/4\le C\le9/4$.

The proof uses an influence estimate, one deletion for all relevant profiles, and a random map back from each enlarged family. The general questions in [the formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/644.lean) remain open in this work.

## Reproduction

Run from this directory with Python 3.10 or later. No third-party packages are used.

~~~sh
python3 -IBS check.py > actual.txt
diff -u expected.txt actual.txt
~~~

The checks cover the biased Fourier identities and noise estimate for all four-variable monotone events at one bias vector, a finite range of flooring and ceiling choices, the four cuts on empty-intersection triples of distinct subsets of six points, and the product marginals and pair obstruction under all 256 maps of one small example. They are consistency checks. The asymptotic proof is mathematical and uses no computed certificates. Running the code does not establish a general theorem or verify priority.

## Related work

[Moreno Ruiz's full-profile bound](https://erdosproblemaday.com/submission/7qu4ti) gives the earlier $9k/4$ range with all realisations present. His [amplification for shifted families](https://erdosproblemaday.com/submission/6oagei) and the earlier full-profile limits attributed there to Plasma AI concern structured families. [Osorio Oviedo](https://erdosproblemaday.com/submission/vbwuhy) treats three arbitrary blocks with retention greater than $6/7$ in each class. Our density condition concerns the surviving layer after small deletions and allows vanishing retained fractions. The influence estimate follows the [Kahn–Kalai–Linial method](https://doi.org/10.1109/SFCS.1988.21923).

Codex developed the argument and ran the checks under the account holder's research instructions. No independent human review, formal verification or priority claim.

## Arbitrary finite ground sets

Section 7 removes the bound on the number of points for any fixed block budget and for growing budgets under the two rates in Theorem 6. In particular the limiting coefficient is three quarters for seven rows and at most three blocks under the surviving density hypothesis, using Osorio Oviedo's full-profile theorem. The proof credits Plasma AI's full-profile amplification. The cap applies to the target of a random map. The original ground set remains unrestricted.

The capped-block test checks capacity at the largest possible obstruction size below the cutoff, including profiles whose count decreases in the capped target. It uses exact integer ceilings for four initial sizes (up to 10^80), five grid resolutions and three scale factors.
