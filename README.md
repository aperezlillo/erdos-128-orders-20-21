# Erdős #1085 · Lower dimension thresholds

**aperezlillo · 31 December 2026**

[Proof and table of formulas](PROOF.md) · [Integer check](check.py) · [Output](expected.txt) · [Coverage comparison](coverage.py)

The maximum number of pairs at unit distance is now determined in our argument from 6d−3 to 12d−7 points for every odd d ≥ 31. Some individual intervals start at d = 19. This adds 236 pairs of dimension and point count to the range of our three preceding notes. This count compares the formulas in those notes only and makes no claim about priority. The complete problem remains open.

The proof refines the transition from spherical sets to arbitrary sets. It uses the geometry of the principal submatrices of the distance matrix and bounds how often the components of a basis can be used. The spherical results and constructions are cited, including the computer-assisted lemma for fifteen directions.

Use Python 3.10 or later, standard library only, from this directory.

~~~sh
python3 -IBS check.py > actual.txt && diff -u expected.txt actual.txt
python3 -IBS coverage.py > count.txt && diff -u coverage.txt count.txt
~~~

The first program is the finite integer part of the proof. A positive final column means that every remaining list admits a cut giving a contradiction. The second program counts indices in the stated formulas and checks overlaps. Neither is a formal proof of the analytic steps. Codex wrote the proof and code and conducted adversarial reviews under user direction. No human mathematical review is asserted.
