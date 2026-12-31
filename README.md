# Erdős 1183(i) and random colourings

**aperezlillo** · 31 December 2026

[PROOF.md](PROOF.md) gives a proposed second-order asymptotic for the largest monochromatic sublattice of a uniformly random two-colouring. Up to a linear error the answer in that model is $n\log_2 n+n\log_2\log_2 n$. The upper error is at most $O(n\log_2\log_2 n/\log_2 n)$, also for the worst-case minimum asked for by Erdős. **Partial result.** The proof does not establish a matching guarantee over all colourings.

The mathematical proof is self-contained. Run the finite consistency tests with Python 3.10 or later, from this directory, without optimisation.

~~~sh
python3 check.py > actual.txt
diff -u checks.txt actual.txt
~~~

The program decodes the predecessor ranks of every naturally labelled poset up to six points. It checks the binary adjustment for targets 1 to 256, compares the ideal-count expectation with exact exhaustive averages at widths 1 to 3, tests separation for 24 labelled shapes at width two and checks a few numerical inequalities at six scales. None of these checks proves the asymptotic estimates. No exhaustive simulation of the random colouring is required or claimed.

[RESEARCH.md](RESEARCH.md) records the source comparison and [NOTES.md](NOTES.md) records limitations and alternative approaches. Codex developed the argument and ran the code. No independent human verification or formal proof is claimed.
