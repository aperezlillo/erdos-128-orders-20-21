# Erdős #669 · Five supporting lines

**aperezlillo**

[Proof](PROOF.md) of an upper bound $n^2/48+132$ for fivefold transversals on five parallel supports with arbitrary heights. Rational cross ratios permit $n^2/48+6$. The [addendum](GAP.md) rules out even approaching $1/48$ in the limit on five arbitrary supporting lines. It gives no numerical gap. The earlier lower coefficient is $1/56$. The unrestricted orchard problem remains open here.

Run `python3 -IBS verify.py` from this directory and compare with [expected.txt](expected.txt). Python 3.10+ and its standard library suffice. Keep [certificate.json](certificate.json) next to [verify.py](verify.py). The verifier checks the finite inequalities in §5 and selected auxiliary constants. The analytic arguments in §§1–4 and 6 require separate inspection.

The argument and programs were developed with OpenAI Codex under user direction. No certification in a proof assistant, human verification or priority is claimed.
