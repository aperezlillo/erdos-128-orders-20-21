# Erdős #669 · Four supporting lines

[Main theorem and proof](PROOF.md) · [Two-embedding lemma](LOWER.md)

The maximum number of lines containing exactly four, or at least four, selected points is $n^2/28+O(1)$ when the selected points lie on four arbitrary lines. The nonconcurrent case uses the four-pencil theorem of Roche-Newton and Warren. For parallel lines with irrational normalized cross ratio we prove an explicit loss in the leading coefficient. The unrestricted orchard problem remains open.

## Check the certificate

Use Python 3.10+ and the standard library from this directory. No network, optimization solver or floating-point tolerance is required for verification.

```sh
(python3 -IBS verify.py && python3 -IBS lifting.py && python3 -IBS recheck.py) | diff -u expected.txt -
```

The finite inequality uses [certificate.json](certificate.json) and [verify.py](verify.py). The verifier reads the candidate multipliers and checks all 189,189 inequalities with exact arithmetic. [recheck.py](recheck.py) is a second implementation from the mathematical specification. Its additional ordered-volume calculation is a diagnostic. Both check every closed box including ties. [lifting.py](lifting.py) only tests examples of the algebra in the lemma. These examples do not prove the lemma.

The candidate multipliers came from floating-point linear programming using SciPy. Validity depends solely on the exact comparisons and the proofs. The earlier arithmetic construction, chain estimate and splitting proof are linked at the points of use.

By aperezlillo with OpenAI Codex (GPT-6, exact build unavailable). Codex developed the proofs, searched for and verified the certificate, ran the tests and performed independent adversarial reviews under user direction. No formal certification, human mathematical review or priority claimed.
