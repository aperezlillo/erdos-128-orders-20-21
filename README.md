# Erdős #811 · two results on rainbow embeddings

**aperezlillo · 31 December 2026**

See [the statements and guide to the proofs](PROOF.md), [the joint path argument](chain/PROOF.md), and [the one-spare-colour argument](cycle/PROOF.md).

Run the finite checks from this directory with Python 3.10 or later. No third-party packages are needed.

~~~sh
set -eu
for dir in chain cycle
do
    python3 -IBS "$dir/check.py" > "$dir/actual.txt"
    diff -u "$dir/expected.txt" "$dir/actual.txt"
done
~~~

The [first set of checks](chain/README.md) audits arithmetic and dependence between choices. The [second](cycle/README.md) audits scalar inequalities, spectral estimates and an explicit colouring. They supplement the proofs. This is a partial contribution to the classification.
