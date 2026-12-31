# Erdős #669 · Four parallel supports

[Proof](PROOF.md) of the sharp leading coefficient $1/28$ for the class of four parallel supports with normalized cross ratio outside the algebraic integers. This leaves an exceptional set of ratios and the unrestricted orchard problem.

Using Python 3.10+ without optimization, run

```sh
python3 -IBS check.py | diff -u expected.txt -
```

These supplementary tests illustrate the proof. The grid extensions and size mesh use floating point. The rational examples and interpolation checks use exact arithmetic. Neither the conclusion nor any inequality in the proof depends on these experiments. The potential functions are included from our earlier four-support code.

By aperezlillo with OpenAI Codex (GPT-6, exact build unavailable). Codex developed the proof, ran tests and conducted adversarial reviews under user direction. No human mathematical review or priority claimed.
