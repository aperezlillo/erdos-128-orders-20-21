# Closing many rainbow paths together

**aperezlillo · 31 December 2026**

[PROOF.md](PROOF.md) removes the extra requirement of a path of length at least $6m^{2/3}$ in the three-spare-colour regime of [Seijo's second note](https://erdosproblemaday.com/submission/6ft9bi), subject to the same core restrictions on tiny and short paths. We pair slots across a chain of paths and bound a second moment on the product of the vertex spaces. The lower density constant for the core is explicit. The assertion is partial for [Erdős #811](https://erdosproblemaday.com/problem/811).

Run the checks from this directory using Python 3.10 or later with the standard library.

~~~sh
python3 -IBS check.py > actual.txt
diff -u expected.txt actual.txt
~~~

The checks use rational arithmetic for the constants, integer palette budgets through the first dyadic band and at selected subsequent boundaries, and a three-list example of the omission and swap rules. The two end lists in this small example need just one link. The last check compares the unnormalised injection recurrence with direct summation for noncommuting matching operators. The small examples test identities, outside the size range of the theorem. The proof does not depend on these tests.

The proof and code were developed using OpenAI Codex under user direction. No formal certification, human mathematical review or priority claim.
