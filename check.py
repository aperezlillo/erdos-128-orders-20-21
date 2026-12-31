"""Finite consistency checks for PROOF.md, using integer arithmetic only."""
from itertools import combinations
from math import comb, factorial
from functools import reduce
from operator import xor


def parameter_checks():
    cases = 0
    for m in range(5, 257):
        s, z = (m + 1) // 2, m // 2
        for k in range(3, m - 1):
            if (m, k) == (6, 3):
                continue  # elementary triangle count
            a = s - 1 if k == m - 2 else min(s - 2, k - 1)
            b = k - a
            assert 0 < a < s and 0 < b < z
            if k == m - 2:
                assert a >= 2 and a < m - s + 1 and b == z - 1
            else:
                r = s - a
                assert a >= 2 and r >= 2
                assert s < 1 + a * r
                assert s * a * r < (1 + a * r) * (m - a)
                assert m - s + 1 >= s
            cases += 1
    print("admissible splits and scalar inequalities:", cases)


def circulant(m):
    # Each nonzero cyclic distance is a colour of degree two.
    n = 2 * m + 1
    return [[min((x - y) % n, (y - x) % n) - 1 for y in range(n)]
            for x in range(n)]


def seijo(m):
    # Daniel Seijo, Remark 3. Use t=m, a power of two. Vertex m*m is infinity.
    t = m
    n = m * t + 1
    c = [[-1] * n for _ in range(n)]
    for x, y in combinations(range(n), 2):
        i, a = divmod(x, t)
        j, b = divmod(y, t)
        if y == n - 1:
            colour = i
        elif i == j == 0:
            colour = a ^ b
        elif i == 0 and a == b:
            colour = 0
        else:
            colour = i ^ j
        c[x][y] = c[y][x] = colour
    return c


def vectors(c, m, u):
    """Count all ordered walks, with repeats, using exactly the specified set."""
    n = len(c)
    t = (n - 1) // m
    neighbours = [[[y for y in range(n) if c[x][y] == a]
                   for x in range(n)] for a in range(m)]
    assert all(len(row) == t for colour in neighbours for row in colour)
    palette = range(m)
    levels = [[frozenset(s) for s in combinations(palette, r)]
              for r in range(m + 1)]
    count = {frozenset(): [int(x == u) for x in range(n)]}
    scale = {0: 1}
    previous_num, previous_den = 1, 1
    for r in range(1, m + 1):
        # f_A is count[A] divided by scale[r] for r>=1.
        scale[r] = factorial(r) * t ** (r - 1)
        for A in levels[r]:
            v = [0] * n
            for a in A:
                for x, ways in enumerate(count[A - {a}]):
                    if ways:
                        for y in neighbours[a][x]:
                            v[y] += ways
            count[A] = v
            assert sum(v) == t * scale[r]
            assert max(v) <= scale[r]
        for D in levels[r - 1]:
            for y in range(n):
                assert sum(count[D | {a}][y] for a in palette
                           if a not in D) <= scale[r]  # (1)
        num = sum(v * v for A in levels[r] for v in count[A])
        den = len(levels[r]) * t * scale[r] ** 2
        assert num * previous_den <= previous_num * den
        previous_num, previous_den = num, den
        for s in range(r + 1, (m + 1) // 2 + 1):
            energy = 0
            for S in levels[s]:
                sub = [count[A] for A in levels[r] if A <= S]
                energy += sum(sum(col) ** 2 for col in zip(*sub))
            base = t * len(levels[s]) * (comb(s, r) * scale[r]) ** 2
            assert s * energy <= base
            if s - r >= 2 and r >= 2:
                assert s * energy < base
            if s - r == 1:  # (2)
                assert s * energy * den * (m - s + 1) <= (
                    base * (num * (m - s + 1) + (s - 1) * (den - num)))


def xor_checks():
    cases = 0
    for m in (8, 16, 32, 64):
        assert reduce(xor, range(m)) == 0
        for w in range(1, m):
            pairs = [(x, x ^ w) for x in range(m) if x < (x ^ w)]
            assert sorted(x for pair in pairs for x in pair) == list(range(m))
            for a, b in combinations(range(m), 2):
                p, q = next(pair for pair in pairs if a not in pair and b not in pair)
                # The two-edge and single-edge repairs of Section 4.
                assert reduce(xor, set(range(m)) - {a, b, p, q}) == w ^ a ^ b
                assert reduce(xor, set(range(m)) - {a, p, q}) == w ^ a
                assert reduce(xor, set(range(m)) - {b, p, q}) == w ^ b
                cases += 1
    print("nonzero differences and pairs of excluded colours:", cases)


def main():
    if not __debug__:
        raise SystemExit("Run Python without -O so assertions are active.")
    parameter_checks()
    xor_checks()
    roots = 0
    for m in range(5, 10):
        c = circulant(m)
        for u in range(len(c)):
            vectors(c, m, u)
            roots += 1
    print("cyclic colourings m=5..9, roots:", roots)
    c = seijo(8)
    for u in range(len(c)):
        vectors(c, 8, u)
    print("Seijo colouring m=t=8, roots:", len(c))
    print("All checks passed.")


if __name__ == "__main__":
    main()
