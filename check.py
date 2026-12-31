"""Finite consistency tests for the manuscript. Run with Python 3.10+."""
from itertools import combinations, product, permutations
from math import comb
from fractions import Fraction


def ideals(pred):
    """Pred[i] is the bit mask of strict predecessors, in arbitrary labels."""
    return {x for x in range(1 << len(pred)) if
            all(not (x >> i & 1) or p & x == p for i, p in enumerate(pred))}


def elements(x):
    return [i for i in range(x.bit_length()) if x >> i & 1]


def key(x):
    return (x.bit_count(), elements(x))


def natural_posets(k):
    if k == 0:
        yield ()
    else:
        for p in natural_posets(k - 1):
            for d in ideals(p):
                yield p + (d,)


def test_ranks():
    for k in range(7):
        total = 0
        for p in natural_posets(k):
            total += 1
            old_to_new = {}
            relabelled = []
            for size in range(k):
                group = [i for i in range(k) if p[i].bit_count() == size]
                for i in sorted(group, key=lambda x: sorted(old_to_new[j] for j in elements(p[x]))):
                    relabelled.append(sum(1 << old_to_new[j] for j in elements(p[i])))
                    old_to_new[i] = len(old_to_new)
            full = sorted(ideals(relabelled), key=key)
            ranks = [full.index(x) + 1 for x in relabelled]
            assert ranks == sorted(ranks)
            reconstructed = []
            for r in ranks:
                reconstructed.append(sorted(ideals(reconstructed), key=key)[r-1])
            assert reconstructed == relabelled
        print(f"rank decoding k={k}: {total} naturally labelled posets")


def binary(m):
    p = []
    for t in bin(m)[3:]:
        p.append(0)
        if t == '1':
            p = [0] + [2*x+1 for x in p]
    return p


def test_binary():
    for m in range(1, 257):
        p = binary(m)
        a = ideals(p)
        assert len(a) == m and len(p) <= 2*(m.bit_length()-1)
        for i in range(len(p)):
            assert 4*sum(x >> i & 1 for x in a) >= m
    print("binary adjustment: 256 target sizes")


def test_interfaces():
    for w in range(1, 4):
        # Sum ideal counts over every labelled bipartite graph.
        actual = sum(len(ideals((0,)*w + row))
                     for row in product(range(1 << w), repeat=w))
        expected = sum(comb(w, u) * (1+Fraction(1, 2**u))**w
                       for u in range(w+1))
        assert Fraction(actual, 2**(w*w)) == expected
        print(f"two-level mean w={w}: {expected}")
    # Example with arbitrary ordered level partitions, w=2.
    shapes = {}
    for order in permutations(range(4)):
        for parents in product(order[:2], repeat=2):
            pred = [0]*4
            for i, x in zip(order[2:], parents):
                pred[i] = 1 << x
            shapes[tuple(pred)] = ideals(pred)
    assert len(shapes) == comb(4, 2)*4
    comparisons = 0
    for A, B in combinations(shapes.values(), 2):
        if len(A) == len(B):
            assert A-B and B-A
            comparisons += 1
    print(f"labelled shapes: {len(shapes)}, equal-size pairs: {comparisons}")


def test_bounds():
    # Crude integer bounds at sample scales. These do not infer a limit.
    for L in (128, 256, 511, 512, 1024, 2048):
        w = L + L.bit_length() - 1 - 12
        a = w*w
        b = a+4*L
        H_upper = (w-1)*a + a*w.bit_length()
        logN_lower = (1 << L) - 2*L
        assert (1 << w)*2048 <= w*logN_lower
        assert (1 << (w//4 - 1)) > H_upper
        s_upper = 16*w*(1 << w)+1
        Q_lower = b*(logN_lower-b.bit_length()-5)-1
        assert 100*(Q_lower-s_upper-4*L) >= 98*b*logN_lower
        assert 10*b <= 11*a
        assert (4*101-98)*b <= 320*a
        assert 100*H_upper <= b*logN_lower
        assert 2*(b*(1 << (L+1)) + H_upper).bit_length() <= 3*L
    print("integer estimates: 6 scales passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions")
    test_ranks()
    test_binary()
    test_interfaces()
    test_bounds()
