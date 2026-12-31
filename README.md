# Erdős #669 · Four supporting lines, exact count and rigidity

[Proof](PROOF.md). For sufficiently large orders, the four-support maxima are the nearest integer to the square of the order divided by 28 for exactly four points, and four more for at least four. A uniform leading-order loss holds off the harmonic class. The unrestricted problem remains open.

The proof uses the earlier results linked in §1 and in the introduction, including the exact certificate for the irrational gap. The present code is a set of independent finite diagnostics and is not needed to deduce the theorem.

Run from this directory using standard Python 3.10+ without optimization.

```sh
python3 -IBS check.py | diff -u expected.txt -
```

The program enumerates every binary rectangle up to 4 by 4, computes hole labels in both orientations, and tests whether paths avoiding the indicated cuts exist. It checks the uniform transitions, width bounds and simultaneous cell capacities on small grids, the exceptional squares and the arithmetic of (5) in a 28-order window. These checks cover no asymptotic inference.

By aperezlillo with OpenAI Codex (GPT-6, exact build unavailable). Codex developed the proof and code, performed the tests and carried out adversarial review in separate contexts under user direction. No formal certification, human verification or priority is claimed.
