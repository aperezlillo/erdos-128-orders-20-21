"""Finite consistency tests for PROOF.md, using Python 3.10+ and integers."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random


def require(condition):
    if not condition:
        raise AssertionError("consistency check failed")


def gauss(n, beta):
    """Eliminate the dot product on the proposed quotient directly.

    The basis consists of coordinate pairs and then the radical word.
    Two distinct pairs have dot product 1 exactly when their union
    consists of four distinct coordinates in two exchange blocks.
    Each vector stores its half-weight value and a bitset of pairings.
    """
    pairs = list(combinations(range(n), 2))
    r = len(pairs)
    rows = [0] * (r + 1)
    q = [0] * r + [1]
    for i, (j, k) in enumerate(pairs):
        if j ^ 1 == k:
            rows[i] |= 1 << r
            rows[r] |= 1 << i
            q[i] = beta
        for h in range(i):
            l, u = pairs[h]
            if len({j, k, l, u}) == 4 and len({j//2, k//2, l//2, u//2}) == 2:
                rows[i] |= 1 << h
                rows[h] |= 1 << i

    active = (1 << (r + 1)) - 1
    total = 1
    while active:
        a = (active & -active).bit_length() - 1
        partners = rows[a] & active
        require(partners != 0)
        b = (partners & -partners).bit_length() - 1
        total *= -2 if q[a] and q[b] else 2
        active ^= (1 << a) | (1 << b)
        todo = active
        while todo:
            c = (todo & -todo).bit_length() - 1
            todo ^= 1 << c
            # Project c to the orthogonal complement of <a,b>.
            x, y = rows[b] >> c & 1, rows[a] >> c & 1
            q[c] ^= x*q[a] ^ y*q[b] ^ (x*y)
            rows[c] ^= (rows[a] if x else 0) ^ (rows[b] if y else 0)
            require(not (rows[c] >> c & 1))
    return total


def test_signs(s):
    d = 8*s + 3
    n = d*(d+1)//2 + 2
    ambient = sum((-1)**(j//2) * comb(n, j) for j in range(0, n+1, 2))
    possibilities = [b for b in (0, 1) if gauss(d-1, b) * 2**d == ambient]
    require(possibilities == [0])
    enforced = 1 ^ ((n//4) % 2)
    require((enforced in possibilities) == (s % 2 == 1))
    print(f"d={d:2d} N={n:3d}  Gauss allows {possibilities}, integral lifts require {enforced}")


def matmul(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def trace(a):
    return sum(row[j] for j, row in enumerate(a))


def test_blocks():
    rng = Random(503)
    def symmetric(d):
        out = [[0]*d for _ in range(d)]
        for i in range(d):
            for j in range(i + 1):
                out[i][j] = out[j][i] = rng.randrange(-8, 9)
        return out

    for d in (3, 7, 11, 19):
        t = d - 1
        for trial in range(120):
            g, b = symmetric(d), symmetric(d)
            for i in range(t):
                for j in range(t):
                    g[i][j] = 2*g[i][j] + int(i ^ 1 == j)
                g[t][i] = g[i][t] = 4*g[i][t]
                b[i][i] *= 2
            g[t][t] = 4*g[t][t] + 2
            c = [[2*x for x in row] for row in b]
            if trial % 2:
                j = rng.randrange(t)
                c[j][t] += 1
                c[t][j] += 1
            gcg = matmul(g, matmul(c, g))
            for i in range(t):
                for j in range(t):
                    require((gcg[i][j]-2*b[i ^ 1][j ^ 1]) % 4 == 0)
                require((gcg[i][t]-2*c[i ^ 1][t]) % 4 == 0)
            require(gcg[t][t] % 8 == 0)
            if trial % 2 == 0:
                bg = matmul(b, g)
                # The last column of b need not be even.
                energy = 2*trace(matmul(bg, bg)) + trace(bg)**2
                require((energy - 4*b[t][t]) % 8 == 0)
    print("480 integer block tests passed, including 240 trace tests")


def construction():
    vertices = [tuple(18*int(j in pair) for j in range(36))
                for pair in combinations(range(36), 2)]
    centre = (1,)*36
    dist = lambda x, y: sum((a-b)**2 for a, b in zip(x, y))
    require(len(set(vertices + [centre])) == 631)
    require(all(sum(v) == 36 for v in vertices + [centre]))
    pairs = Counter(dist(v, w) for v, w in combinations(vertices, 2))
    require(pairs == {648: 21420, 1296: 176715})
    require({dist(v, centre) for v in vertices} == {612})
    require(37*631 < 49*595)
    print("631 points, 198765 pairs checked at scale 18")


if __name__ == "__main__":
    test_blocks()
    for s in range(1, 6):
        test_signs(s)
    construction()
