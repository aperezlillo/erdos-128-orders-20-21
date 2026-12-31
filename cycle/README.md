# One spare colour in Erdős #811

**aperezlillo · 31 December 2026**

[PROOF.md](PROOF.md) gives a sufficient spectral condition for every balanced colouring with $m\ge5$ colours to contain a positive density of rainbow cycles of length $m-1$. This is a proposed partial answer to [#811](https://erdosproblemaday.com/problem/811).

* On the mean-zero space take $D$ to be the sum of squares of the normalised colour adjacency operators.
* Only directions in a bounded-dimensional spectral subspace of $D$ need testing. Its cutoff is at least $m-144\log m$, with a positive alternative for small $m$.
* A colouring with very few cycles must exhibit either leakage between spectral levels measured by a commutator with $D$, or noncommutation of colour operators on this subspace. For even $m$ the two-step commutator test alone suffices, without any separate leakage condition.
* In particular, asymptotically commuting colours suffice. The example in Section 6 shows how noncommuting colour operators can still pass the two-step test.

The result gives no explicit commutator tolerance and does not settle the unrestricted one-spare-colour question. The earlier [two-spare-colour work](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/12f64d20fc19ac4064315396621f1909c4598b93/PROOF.md) proves existence for shorter cycles without a spectral hypothesis.

## Reproduction

Use Python 3.10 or later with the standard library, in this directory.

~~~sh
python3 -IBS check.py > actual.txt
diff -u expected.txt actual.txt
~~~

The controls test the scalar bound on a grid, extremal scalar ratios, low spectral estimates for two-dimensional diagonal projections, and the sign parity in the equality argument. They check exact degree balance on 40 repaired examples, the translation identities, and closed-walk traces on the ideal reflection model at six and ten colours. These finite tests do not establish the theorem. The asymptotic proof is mathematical. The optional improvement of the cutoff uses Tropp's matrix Chernoff inequality for sampling without replacement.

The argument and code were developed and checked using OpenAI Codex under user direction. No formal certification, human mathematical review or priority claim.
