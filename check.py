"""Finite local tests for the clique partition criterion. Python 3.10+."""
from itertools import combinations as choose

def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit

def classify(n):
    edges = list(choose(range(n), 2))
    loc = {e: 1 << i for i,e in enumerate(edges)}
    top = (1 << len(edges)) - 1
    triples = [sum(loc[e] for e in choose(t, 2)) for t in choose(range(n), 3)]
    p = [0] * (top + 1)
    c = [0] * (top + 1)
    for r in range(1, top+1):
        inside = [t for t in triples if r & t == t]
        if inside:
            p[r] = 1 + max(p[r ^ t] for t in inside)
            c[r] = 1 + min(c[r ^ b] for b in bits(inside[0]))
    good = bytearray(top + 1)

    def test(w, a, d):
        s = w
        while True:
            f = s
            for b in bits(w ^ s):
                if not good[s | b]:
                    f |= b
            good[s] = d * (f.bit_count() + c[top ^ f]) <= 2 * d * p[top ^ s] + a * s.bit_count()
            if s == 0:
                return good[0] and (d == 3 or all(good[b] for b in bits(w)))
            s = (s - 1) & w

    def allowed(w, d):
        size = w.bit_count()
        deg = [0] * n
        for b in bits(w):
            i, j = edges[b.bit_length()-1]
            deg[i] += 1
            deg[j] += 1
        high = max(deg)
        if d == 2:
            return n >= 4 and size <= {4: 3, 5: 4, 6: 6}[n] and high <= n-2
        if n <= 4:
            return size <= n-1
        # A K_{2,3} in order 5 or a K_{3,3} in order 6 is spanning.
        def complete_crossing():
            for side in choose(range(n), n-3):
                if all(w & loc[e] for e in edges if (e[0] in side) != (e[1] in side)):
                    return True
            return False
        if n == 5:
            return high <= 3 and not complete_crossing()
        if n == 6:
            return (size <= 7 and high <= 4) or (high <= 3 and not complete_crossing())
        raise ValueError(n)

    for a,d in [(2,3), (1,2)]:
        if n == 3 and d == 2:
            continue
        count = 0
        for w in range(top+1):
            if allowed(w,d):
                if not test(w,a,d):
                    raise AssertionError((n,a,d,w))
                count += 1
        print(f'K{n}, {a}/{d}: {count} labelled patterns passed')

if __name__ == '__main__':
    for n in range(3,7):
        classify(n)
