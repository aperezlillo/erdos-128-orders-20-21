# Erdős #1085 · the next exact interval

**aperezlillo · 31 December 2026**

[PROOF.md](PROOF.md) closes the two-pair gap in §11 of [our earlier submission](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/080fa7f799b1175244035c5e0b420d3363dfcc2d/PROOF.md). For odd d ≥ 35, the maximum number of unit distances from 11d−7 to 12d−10 points is the number of unordered pairs minus 21n−126d+61, where the entire expression 21n−126d+61 counts the exceptions. At 12d−9 we prove that the exception count is 126d−127. The sphere of radius 1/√2 has the same maximum throughout this range for every odd d ≥ 3.

The new step rules out two equality cases of the earlier line inequality. It uses planar incidence counting, a degree budget outside planes and the small supports of lines in a special basis. It relies on the earlier results cited in the proof. The full problem remains open.

Run the controls from this directory using standard Python 3.10 or later.

~~~sh
python3 -IBS check.py > actual.txt
diff -u expected.txt actual.txt
~~~

These tests check finite inequalities, dimensions near the threshold and the constructions for the listed dimensions. They supplement the mathematical argument. No priority claim, human review or Lean formalization is implied.
