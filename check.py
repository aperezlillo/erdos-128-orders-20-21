"""Finite checks for the lattice-window note. Python 3.9+, no packages."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import acos, gcd, pi, sqrt


def local_mean(delta):
    value = Fraction(1)
    if delta % 2 == 0:
        assert delta % 4 == 0
        delta //= 4
        v = 0
        while delta % 2 == 0:
            delta //= 2
            v += 1
        value *= Fraction(4 + 2 * max(v - 1, 0), 3)
    p = 3
    while delta > 1:
        v = 0
        while delta % p == 0:
            delta //= p
            v += 1
        value *= 1 + Fraction(v * (p - 1), p + 1)
        p += 2
    return value


def arithmetic(a, b, c):
    delta = 4 * a * c - b * b
    assert delta > 0 and gcd(a, b, c) == 1

    def norm(x, y):
        return x*x + b*x*y + a*c*y*y

    values = [gcd(norm(x, y), 2*x + b*y, delta)
              for x, y in product(range(delta), repeat=2)
              if gcd(x, y, delta) == 1]
    assert Fraction(sum(values), len(values)) == local_mean(delta)
    tested = 0
    for x, y in product(range(-6, 7), repeat=2):
        if gcd(x, y) != 1:
            continue
        n = norm(x, y)
        if n > 80:
            continue
        g = gcd(n, 2*x + b*y)
        assert delta % g == 0
        # Square the multiplication matrix for z to get the numerator of R.
        u, v, w, t = x, -c*y, a*y, x + b*y
        aa, bb, cc, dd = u*u + v*w, v*(u+t), w*(u+t), t*t + v*w
        # Index is the size of the image modulo n.
        image = {((aa*i + bb*j) % n, (cc*i + dd*j) % n)
                 for i, j in product(range(n), repeat=2)}
        assert len(image) == n // g
        tested += 1
    return tested


def witnesses(b):
    def norm(x, y):
        return x*x + b*x*y + y*y

    pts = [(x, y) for x, y in product(range(-4, 5), repeat=2)
           if norm(x, y) <= 7]
    n = len(pts)
    d = [[norm(x-u, y-v) for u, v in pts] for x, y in pts]
    t = sum(k*k for row in d for dist, k in Counter(row).items() if dist)
    e = sum(k*k for dist, k in Counter(x for row in d for x in row).items() if dist)
    adj = (t - n*(n-1)) // 2
    # Of all unordered pairs of different equal-length edges, remove adjacent ones.
    disjoint = (e - 2*n*(n-1)) // 8 - adj
    multiple = Counter()
    for vertices in combinations(range(n), 4):
        hist = Counter(d[i][j] for i, j in combinations(vertices, 2))
        multiple[sum(k*(k-1)//2 for k in hist.values())] += 1
    assert sum(k*v for k, v in multiple.items()) == adj*(n-3) + disjoint
    print(f'b={b}, n={n}, T={t}, E={e}, D={sum(multiple.values())-multiple[0]}')


def integrals(m=30000):
    a = b = 0.
    for i in range(m):
        u = (i + 0.5)/m
        j = 2*acos(u) - 2*u*sqrt(1-u*u)
        a += 4*sqrt(1-u*u)*j/m
        b += 8*pi*u*j*j/m
    assert abs(a - pi**2/2) < 1e-7
    assert abs(b - (pi**3 - 16*pi/3)) < 1e-7
    print(f'disk integrals {a:.9f}, {b:.9f}')
    print(f'coefficient {3*sqrt(3)/pi*(3/8-2/(3*pi*pi)):.12f}')


if __name__ == '__main__':
    forms = [(1, 0, c) for c in range(1, 33)]
    forms += [(1, 1, c) for c in range(1, 33)]
    forms += [(2, 2, 3), (3, -4, 5), (2, 1, 2), (5, 6, 5)]
    print(f'{len(forms)} forms, {sum(arithmetic(*f) for f in forms)} index checks')
    for b in (0, 1):
        witnesses(b)
    integrals()
