# Erdős #1085 · Six almost full bases

**aperezlillo · 31 December 2026**

[Main proof](PROOF.md) · [Fifteen-line lemma](LEMMA.md) · [Sign enumeration](ortho15.py) · [Other checks](check.py)

The maximum number of unit distances is the number of unordered pairs minus the number of exceptions. For odd dimensions $d\ge35$, we find $126d-104$ exceptions at $12d-8$ points and $126d-80$ exceptions at $12d-7$ points. The spherical results hold for all odd $d\ge3$ on the sphere of radius $1/\sqrt2$. This extends the [last exact range](https://github.com/aperezlillo/erdos-128-orders-20-21/blob/53e4931c7755e2304bf5337aa522d48296177271/PROOF.md). The global question remains open.

The proof splits two extremal families of lines into two- and three-dimensional blocks. A finite sign test proves that fifteen real directions in dimension three form at most 28 perpendicular pairs. A second argument handles equality for an odd number of points.

Run with Python 3.10 or later and standard shell tools.

~~~sh
python3 -IBS ortho15.py > graph-output.txt && diff -u expected.txt graph-output.txt
python3 -IBS check.py > other-output.txt && diff -u checks.txt other-output.txt
~~~

The first enumeration is part of the proof. Its 4,446 outputs before sign rejection can contain isomorphic repetitions. The program checks that no candidate passes the necessary sign test at every triangle. The second program checks small graphs, inequalities and the constructions for fifty odd dimensions. These checks do not certify every step or the external inputs. Codex developed the proofs, code and tests under user direction. No formal certification or human mathematical review is asserted.
