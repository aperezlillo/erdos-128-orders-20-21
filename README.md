# Exact unit distances through 14d − 10 points in odd dimensions

[Statement and proof](PROOF.md) of a partial result on Erdős #1085. Previous proofs used here are linked there.

Run Python 3.10 or later with assertions enabled, without third-party packages.

```sh
python3 check.py
python3 ortho17.py
```

[Expected output](expected.txt) includes the exact construction check, nonspherical transfer and the 17-line exclusion. A least margin of `None` means every remaining list was excluded before the last inequality, because no size of a row representation remained. Graph counts can include isomorphic repetitions. Neither program reads the expected output.
