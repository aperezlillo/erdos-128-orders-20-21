# Erdős #1085 · Unit distances in odd dimensions

[Read the theorem and proof](PROOF.md) and its [size proposition](SIZE.md). The new interval is exact through $13d-11$ points for odd $d\ge33$. The full problem is open.

From this directory, using Python 3.10+ without optimization and a POSIX shell, run

```sh
(python3 -IBS ortho16.py && python3 -IBS check.py) | diff -u expected.txt -
```

The first program enumerates graphs and eliminates all candidates by necessary sign conditions. The second verifies integer inequalities for the transfer to unrestricted configurations and checks the local construction with unnormalized directions. Both are part of the proof. Neither checks the entire mathematical argument or earlier papers.

By aperezlillo with OpenAI Codex (GPT-6, exact build unavailable). Codex developed the proof, ran the tests and performed separate adversarial reviews under user direction. No human mathematical review or priority claimed.
