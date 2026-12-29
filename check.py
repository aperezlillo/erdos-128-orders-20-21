"""Finite examples for the matching theorem. Python 3.10+, no packages."""
from collections import Counter
from itertools import combinations
from math import atan, pi, sqrt


def paley(p):
    assert p % 4 == 3 and all(p % k != 0 for k in range(2, p))
    squares = {i * i % p for i in range(p)}
    return [{(x + t) % p for t in squares} for x in range(p)]


def matchings(rows):
    # A column is available if unused and its assignment makes no crossing
    # pair with any previous assignment. Choose the most constrained row.
    n = len(rows)
    def visit(assign, missing, used):
        if not missing:
            yield tuple(assign[i] for i in range(n))
            return
        best = n + 1
        for i in missing:
            avail = rows[i] - used
            for j, v in assign.items():
                if v in rows[i]:
                    avail -= rows[j]
            if not avail:
                return
            if len(avail) < best:
                chosen, choices, best = i, avail, len(avail)
        for t in sorted(choices):
            assign[chosen] = t
            yield from visit(assign, missing - {chosen}, used | {t})
            del assign[chosen]
    yield from visit({}, set(range(n)), set())


def relative_cycles(p, q):
    inv = {y: x for x, y in enumerate(p)}
    unseen = set(range(len(q)))
    lengths = []
    while unseen:
        x = min(unseen)
        length = 0
        while x in unseen:
            unseen.remove(x)
            length += 1
            x = inv[q[x]]
        lengths.append(length)
    return tuple(sorted(lengths))


def experiment(n):
    rows = paley(n)
    d = (n + 1) // 2
    assert all(len(r) == d for r in rows)
    assert all(sum(x in r for r in rows) == d for x in range(n))
    assert all(2 * len(r & s) == d for r, s in combinations(rows, 2))
    collection = list(matchings(rows))
    assert tuple(range(n)) in collection
    for m in collection:
        assert len(set(m)) == n and all(y in rows[i] for i, y in enumerate(m))
        assert not any(m[j] in rows[i] and m[i] in rows[j]
                       for i, j in combinations(range(n), 2))
    counts = Counter(relative_cycles(p, q) for p, q in combinations(collection, 2))
    expected = {3: (2, {(3,): 1}), 7: (8, {(1, 3, 3): 28}),
                11: (12, {(1, 5, 5): 66}), 19: (1, {}), 23: (1, {})}
    assert (len(collection), dict(counts)) == expected[n]
    for lengths in counts:
        assert all(k % 2 for k in lengths)
        if n == 3:
            assert lengths == (3,)
        else:
            # Small-order numerical check only. The proof uses no rounding.
            assert max(lengths) < pi / (2 * atan(1 / sqrt(n)))
            assert lengths.count(1) % 2 == 1
            assert all(lengths.count(k) % 2 == 0 for k in set(lengths) - {1})
    print(f'n={n}, d={d}, matchings={len(collection)}, pair types={dict(counts)}',
          flush=True)


if __name__ == '__main__':
    for p in (3, 7, 11, 19, 23):
        experiment(p)
