"""Counts per fixed W. With no arguments, run small independent spot checks."""
from itertools import combinations
from math import comb, factorial
import sys


def per_core(k, q):
    """The theorem assumes k >= 500, 1 <= q < ceil(3*k/2)-1."""
    if not (1 <= q < (3*k + 1)//2 - 1):
        raise ValueError("outside the two bands")
    p, n = k + 1, k + 1 + q
    if q < k:
        return p * n**(q-1)
    count = 0
    for length in range(k, q+1):
        if length == k+2:
            continue
        cycles = comb(q, length) * factorial(length-1) // 2
        count += cycles * p * length * n**(q-length)
    for length in range(k+1, q+2):
        labels = {k+1: p, k+2: p*(p-1)}.get(length, p*p)
        cycles = comb(q, length-1) * factorial(length-1) // 2
        forests = (p+length-1)*n**(q+1-length)//n
        count += cycles * labels * forests
    return count


def direct(k, q):
    """Enumerate all simple contractions of the target edge count.

    We group their lifts by permutations of the clique (restricted-growth
    words). Prune label-independent cases by outside degrees and clique
    size. Check the remaining subsets directly for minimum degree two on
    each representative. No cycle or connectivity filter.
    """
    p = k+1
    n = p+q
    inside = (1 << p)-1
    subsets = []
    for size in range(1, min(q, p+1)+1):
        inside_choices = [sum(1 << v for v in group)
                          for group in combinations(range(p), p+1-size)]
        for group in combinations(range(p, n), size):
            subsets.append((group, sum(1 << v for v in group), inside_choices))
    count = 0
    for edges in combinations(list(combinations(range(q+1), 2)), q+int(q>=k)):
        adj = [inside ^ (1 << v) for v in range(p)] + [0]*q
        incident = []
        for u, v in edges:
            if u == 0:
                incident.append(v+p-1)
            else:
                x, y = u+p-1, v+p-1
                adj[x] |= 1 << y
                adj[y] |= 1 << x

        # Discard subsets impossible at any labelling. Outside vertices
        # can receive at most one neighbour from W, only at incidences.
        tests = []
        always_bad = False
        for group, mask, inside_choices in subsets:
            needs = 0
            for v in group:
                degree = (adj[v] & mask).bit_count()
                if degree == 1:
                    needs += 1
                if degree + int(v in incident) < 2:
                    break
            else:
                # Any >=3 clique vertices already support one another.
                # If we can include every needed label regardless of
                # collisions, this whole contraction is inadmissible.
                slots = p+1-len(group)
                if slots >= max(3, needs):
                    always_bad = True
                    break
                tests.extend(mask | extra for extra in inside_choices)
        if always_bad:
            continue
        if not tests:
            count += p**len(incident)
            continue

        def extend(i, used):
            if i == len(incident):
                for mask in tests:
                    if all((adj[v] & mask).bit_count() >= 2
                           for v in range(n) if (mask >> v) & 1):
                        return 0
                return 1
            v = incident[i]
            value = 0
            for u in range(min(p, used+1)):
                adj[u] |= 1 << v
                adj[v] |= 1 << u
                value += (p-used if u == used else 1)*extend(i+1, max(used, u+1))
                adj[u] ^= 1 << v
                adj[v] ^= 1 << u
            return value
        count += extend(0, 0)
    return count


if __name__ == "__main__":
    if len(sys.argv) > 1:
        k, q = map(int, sys.argv[1:])
        if k < 500:
            raise ValueError("the proof requires k >= 500")
        if hasattr(sys, "set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        print(comb(k+1+q, k+1) * per_core(k, q))
    else:
        for k, q in [(4,1),(4,2),(4,3),(4,4),(5,5),(5,6)]:
            found = direct(k,q)
            expected = per_core(k,q)
            if found != expected:
                raise RuntimeError((k,q,found,expected))
            print(f"k={k} q={q}: {found} fixed-clique lifts")
