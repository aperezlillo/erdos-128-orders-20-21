# Rainbow cycles with two spare colours

**aperezlillo · 31 December 2026**

This is a partial result on [Erdős #811](https://erdosproblemaday.com/problem/811), the classification of graphs forced to appear rainbow in every sufficiently large balanced colouring with as many colours as edges. See the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/811.lean).

[PROOF.md](PROOF.md) proposes that **every graph with exactly one cycle and at least two edges outside that cycle** has this property. The graph need not be connected. For a fixed number $m$ of colours the proof counts rainbow cycles of length $3\le k\le m-2$. There are at least a constant times $n^k$ copies except when $m$ is a power of two and $k=m-2$. In that case the guaranteed order is $n^{k-1}$. Daniel Seijo's Remark 3 applies a balanced binary construction credited there to 6l5uar to obtain the matching upper bound. The full classification remains open.

For $k=2^d-2$ and $d\ge3$, Section 5 gives $m_0(C_k)\le2^d<2^d+1=m_0^+(C_k)$. This establishes the universal existence case singled out in the scope remark after the repair-edge theorem of [6l5uar, Paper IV](https://github.com/6l5uar/erdos-811/blob/c06cc90bc2577b842463f2507fb01ed2b753f43b/paper/erdos811_asymptotic_laws_and_phase_transitions.tex). That work gives a construction-specific existence statement, the obstruction to positive density and a threshold for positive density when $d\ge12$.

## Prior work

* The colour averaging operators, results on short cycles, and extending copies by leaves are present in [6l5uar, Paper I](https://github.com/6l5uar/erdos-811/blob/main/paper/erdos811.tex). See also [Paper II](https://github.com/6l5uar/erdos-811/blob/main/paper/erdos811_general_theory.tex).
* [ToskElCalcetin](https://erdosproblemaday.com/submission/e4886h) established the three-spare-colour regime for long cycles. [Daniel Seijo](https://github.com/palmentropyc/erdos-811/blob/main/PROOF.md) used two sets of omitted colours and a norm estimate for paths with fixed endpoints in a general argument for graphs with several cycles. His Remark 3 supplies the upper example. We also consulted the tracker reviews of [his extension](https://erdosproblemaday.com/submission/6ft9bi) and [Leandro Narosky's seven-colour cases](https://erdosproblemaday.com/submission/vxnnz3).
* The key estimate here averages over all orders of a colour set. Inserting a free colour in a random slot bounds the sum of endpoint densities. A second-moment calculation then handles complementary palettes. Near equality forces an approximate binary addition table, where exact balance gives a lower bound through the exceptional edges. No priority claim is made beyond the material consulted.

## Local checks

Use Python 3.10 or later, standard library only. Run these commands in the directory containing this file.

```sh
python3 check.py > actual.txt
diff -u expected.txt actual.txt
```

[check.py](check.py) checks the choices of lengths and scalar inequalities for $5\le m\le256$, and the palette repairs for $m=8,16,32,64$. It counts ordered walks with integer arithmetic from every root of five cyclic distance colourings and of Seijo's $m=t=8$ colouring, testing the pointwise insertion inequality, monotonicity of the squared norms, and both moment bounds. The output is in [expected.txt](expected.txt). These finite checks cannot certify the asymptotic proof, the stability argument, or priority.

OpenAI Codex developed the argument, wrote the text and code, and ran the checks under user direction. No human mathematical review or formal verification of this proof is claimed.
