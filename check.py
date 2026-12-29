"""Exact finite illustrations for Erdős #734. Python 3.10+, standard library."""
from collections import Counter
from itertools import combinations, product
from random import Random


def designs(n):
    """Enumerate proper designs by covering the first uncovered pair."""
    pairs = list(combinations(range(n), 2))
    loc = {e: 1 << i for i, e in enumerate(pairs)}
    options = [[] for _ in pairs]
    for k in range(2, n):
        for block in combinations(range(n), k):
            mask = sum(loc[e] for e in combinations(block, 2))
            options[(mask & -mask).bit_length() - 1].append((mask, frozenset(block)))

    def visit(uncovered):
        if not uncovered:
            yield ()
            return
        i = (uncovered & -uncovered).bit_length() - 1
        for mask, block in options[i]:
            if mask & uncovered == mask:
                for rest in visit(uncovered ^ mask):
                    yield (block,) + rest

    yield from visit((1 << len(pairs)) - 1)


def inspect(points, blocks):
    pairs = Counter(frozenset(e) for b in blocks for e in combinations(b, 2))
    assert pairs == Counter(frozenset(e) for e in combinations(points, 2))
    r = Counter(x for b in blocks for x in b)
    M = max(Counter(map(len, blocks)).values())
    for k in range(1, len(points)+1):
        chosen = set(sorted(points, key=lambda x: -r[x])[:k])
        touching = [b for b in blocks if chosen & b]
        count = len(touching)
        cost = sum(len(b)-1 for b in touching)
        assert count**2 <= 2*M*cost <= 2*M*k*(len(points)-1)
        assert sum(r[x] for x in chosen) <= count + k*(k-1)//2
    return r


def lists_test(points, blocks):
    """Check the norm estimate on all indicator vectors at all degree cutoffs."""
    r = inspect(points, blocks)
    total = 0
    for degree in sorted(set(r.values())):
        low = {x for x in points if r[x] <= degree}
        family = [b for b in blocks if b <= low]
        if not family:
            continue
        n0 = len(low)
        bound = degree + max(map(len, family))
        for size in range(1, len(family)+1):
            for Y in combinations(family, size):
                mass = sum(map(len, Y))
                norm2 = 0
                for b in family:
                    neighbors = sum(c != b and bool(b & c) for c in Y)
                    norm2 += (n0*neighbors - len(b)*mass)**2
                assert norm2 <= (n0*bound)**2*size
                total += 1
    return total


def example():
    # A finite illustration, with no asymptotic multiplicity assumption.
    p = 11
    plane = list(product(range(p), repeat=2))
    points = set(Random(734).sample(plane, 61))
    lines = [{(a, y) for y in range(p)} for a in range(p)]
    for m, c in plane:
        lines.append({(x, (m*x+c) % p) for x in range(p)})
    blocks = [frozenset(points & line) for line in lines if len(points & line) >= 2]
    inspect(points, blocks)
    edge_order = list(combinations(range(4), 2))

    def realize(mask, chosen):
        j = len(chosen)
        if j == 4:
            return chosen
        for b in blocks:
            if any(len(b) == len(c) for c in chosen):
                continue
            if any(b & c & d for c, d in combinations(chosen, 2)):
                continue
            if any(bool(mask & (1 << edge_order.index((i, j)))) != bool(b & c)
                   for i, c in enumerate(chosen)):
                continue
            sol = realize(mask, chosen + [b])
            if sol:
                return sol

    for mask in range(64):
        sol = realize(mask, [])
        assert sol and len(set(map(len, sol))) == 4
        assert max(Counter(x for b in sol for x in b).values()) <= 2
        assert mask == sum(1 << k for k, (i, j) in enumerate(edge_order) if sol[i] & sol[j])
    print(f'{len(points)} points, {len(blocks)} blocks, all 64 labelled graphs of order 4')


if __name__ == '__main__':
    for n in range(3, 7):
        counts = [lists_test(range(n), d) for d in designs(n)]
        print(f'n={n}: {len(counts)} designs, {sum(counts)} nonempty list tests')
    example()
