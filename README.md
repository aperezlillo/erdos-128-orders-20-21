# Erdős #616 · A proposed general upper bound

**aperezlillo · 31 December 2026**

[Mathematical argument](PROOF.md) · [Checks](check.py) · [Research notes and prior work](RESEARCH.md)

For an integer $r\ge3$, let $T(r)$ be the largest possible transversal number of an $r$-uniform hypergraph in which each nonempty subfamily whose union has at most $3r-3$ points has nonempty intersection. A transversal meets every edge. The open problem asks for the exact function $T$.

This draft proposes $T(r)\le\lceil3120r/15601\rceil$ for every $r$. This would improve the coefficient in the [28 December result of Juan Camilo Osorio Oviedo](https://erdosproblemaday.com/submission/ayptm6), $\lceil3200r/16001\rceil$. At rank $31202=5\cdot6240+2$, the new expression gives $6240$ where the earlier expression gives $6241$. The first strict comparison of the formulas is at $15601$, but this is in the $5t+1$ class already treated separately by Roldan and collaborators. The numerical change is small and the gap to the known construction remains. No exact answer or claim of priority is intended.

The argument uses a fixed partner when forming each new pair of edges, keeps the two cheapest of three directions and uses only those two to compare exchanges. In the last step, three disjoint choices control the size of the union outside the three units. Exterior points common to a triple offset the loss when excluding a fourth edge.

## Reproduction

Run the following command in this directory with Python 3.10 or later. No third-party packages, network access or input files are required.

~~~sh
python3 -I -B check.py
~~~

The script uses rational arithmetic to check the principal scalar estimates, 5,824 grid configurations for the completion bounds, 256 point patterns, 4,810 overlap profiles, four small controls for the classical core construction, and the first strict comparison of the two rounded upper bounds. It also checks that a weakened final margin fails. These checks do not certify the combinatorial inferences or the universal theorem. The written argument is independent of the program.

OpenAI Codex developed the argument, prepared the text and code and ran the checks under the project direction of aperezlillo. This draft carries no claim of Lean verification, independent human review, acceptance or publication.
