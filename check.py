#!/usr/bin/env python3
"""Finite exact checks for the 1084 construction. No external dependencies."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, isqrt, lcm

if not __debug__:
    raise RuntimeError("Run without -O so that checks are enabled.")


def threshold(j):
    t = 200 * (j + 2)
    return 1 + isqrt(10000 * t**5 - 1)


def exceptional(d):
    r = isqrt(d + 1)
    return r * r == d + 1 and r % 2 == 1


def orders(j):
    t = 1 << (j - 1).bit_length()
    p = 3
    while p + 1 < j:
        p *= 9
    return t, p + 1


def copies(j, h):
    t, u = orders(j)
    b = ((h // 2) * pow(u // 4, -1, t // 4)) % (t // 4)
    a, remainder = divmod(2 * h - b * u, t)
    assert h % 2 == 0 and not remainder and a >= 0
    return a, b


def sub(x, y):
    """Polynomial subtraction over F_3, encoded in little-endian ternary."""
    z, place = 0, 1
    while x or y:
        z += place * ((x - y) % 3)
        x, y, place = x // 3, y // 3, 3 * place
    return z


def character(p):
    # Try monic X^k + f with degree k, 3^k = p.
    # Check that multiplication by X cycles through every nonzero residue.
    for f in range(1, p):
        orbit = {}
        x = 1
        while x and x not in orbit:
            orbit[x] = 1 if len(orbit) % 2 == 0 else -1
            top, x = divmod(3 * x, p)
            for _ in range(top):
                x = sub(x, f)
        if x == 1 and len(orbit) == p - 1:
            orbit[0] = 0
            return orbit
    raise AssertionError("no field found")


@lru_cache(None)
def hadamard(order, paley):
    if paley:
        p = order - 1
        chi = character(p)
        rows = [[1] * order]
        for x in range(p):
            rows.append([1] + [chi[sub(x, y)] - int(x == y) for y in range(p)])
    else:
        rows = [[(-1) ** ((a & b).bit_count()) for b in range(order)]
                for a in range(order)]
    for row in rows:
        assert len(row) == order and set(row) <= {-1, 1}
    for x, y in combinations(rows, 2):
        assert sum(a * b for a, b in zip(x, y)) == 0
    return rows


def parameters(d):
    # Return h, normal coordinate, exceptional coordinate (or None).
    if exceptional(d):
        r = isqrt(d + 1)
        return (r - 1)**2 // 2, F(1, r - 1), None
    r0 = isqrt(d + 1)
    options = [F(k, 2) for k in range(2 * r0 - 2, 2 * r0 + 5)
               if (d - k) % 4 == 0 and (k - 2)**2 < 4 * (d + 1) < (k + 2)**2]
    assert len(options) == 1
    alpha, = options
    q, v = (d / alpha + alpha) / 2, (d / alpha - alpha) / 2
    g = 1 / (q - 1)
    assert abs(v) < 1 and q**2 - v**2 == d
    return int(F(d, 2) - alpha), g, v * g


def build(j, d):
    h, g, special = parameters(d)
    scale = lcm(g.denominator, special.denominator if special is not None else 1)
    ordinary = int(g * scale)
    # A column with multiplicity m represents m distinct ambient axes.
    cols = []

    def add(m, col):
        assert m >= 0 and len(col) == j
        if m:
            cols.append((m, col))

    for order, repeats, paley in zip(orders(j), copies(j, h), (False, True)):
        rows = hadamard(order, paley)
        for k in range(order):
            add(repeats, [ordinary * row[k] for row in rows[:j]])
    if special is not None:
        for i in range(j):
            col = [ordinary] * j
            col[i] = int(special * scale)
            add(1, col)
    add(d - sum(m for m, _ in cols), [ordinary] * j)
    return scale, cols


def count(j, d, scale, cols):
    # Exact squared distances in coordinates multiplied by 'scale'.
    # Contacts of the 2d signed axes are counted directly by symmetry.
    assert sum(m for m, _ in cols) == d
    expected = 2 * scale**2
    total = 4 * comb(d, 2)
    for i in range(j):
        norm2 = sum(m * x[i]**2 for m, x in cols)
        for m, x in cols:
            for sign in (-1, 1):
                dsq = norm2 + scale**2 - 2 * sign * scale * x[i]
                assert dsq >= expected
                total += m * (dsq == expected)
    for i, k in combinations(range(j), 2):
        dsq = sum(m * (x[i] - x[k])**2 for m, x in cols)
        assert dsq >= expected
        total += dsq == expected
    return total


def check(j, d):
    got = count(j, d, *build(j, d))
    target = 2 * d * d + (j - 2) * d + comb(j, 2) - (0 if exceptional(d) else j)
    assert got == target, (j, d, got, target)
    return got


def main():
    assert 8 * F(1, 90) + F(2, 100) < F(7, 64)
    assert F(98, 81) * F(87, 100) > 1 + F(2, threshold(4))
    checked = 0
    for j in range(4, 1025):
        t, u = orders(j)
        assert t < 2 * j and u < 9 * j and u % 8 == 4
        # One full period of residues in h/2 beginning at the word bound.
        for r in range(t // 4):
            h = 2 * ((3 * j * j + 1) // 2 + r)
            a, b = copies(j, h)
            assert a * t + b * u == 2 * h
            checked += 1
    print("word lengths checked", checked)
    ordinary = rare = 0
    for j in (4, 5, 6, 9, 17, 28, 29, 33, 64):
        lo = threshold(j)
        assert (lo - 1)**2 < 10000 * (200 * (j + 2))**5 <= lo**2
        odd = isqrt(lo) + 1
        odd += (odd + 1) % 2
        for d in sorted({lo, lo + 1, lo + 2, lo + 3, odd**2 - 1, (odd + 1)**2 - 1}):
            assert d >= lo
            check(j, d)
            ordinary += not exceptional(d)
            rare += exceptional(d)
        print("j", j, "first d", lo, "contacts", check(j, lo))
    print("in-range examples", ordinary, "ordinary and", rare, "exceptional")
    # Two smaller examples. Only attainability is claimed here.
    for j, d in ((5, 255), (5, 288)):
        print("construction only", j, d, check(j, d))
    # Negative control. Duplicating an extra point destroys separation.
    d = threshold(5)
    scale, cols = build(5, d)
    for _, x in cols:
        x[0] = x[1]
    try:
        count(5, d, scale, cols)
    except AssertionError:
        print("duplicate point rejected")
    else:
        raise AssertionError("duplicate escaped")
    print("OK")


if __name__ == "__main__":
    main()
