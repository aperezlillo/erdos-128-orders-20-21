"""Finite cross-checks for the lattice row argument. Python 3.10+, no packages."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd


def require(ok, context):
    if not ok:
        raise AssertionError(context)


def brute(points):
    values = Counter(abs((x1-x0)*(y2-y0)-(x2-x0)*(y1-y0))
                     for (x0, y0), (x1, y1), (x2, y2) in combinations(points, 3))
    values.pop(0, None)
    return values


def row_counts(points, D):
    """Count by taking only integral candidates whose middle point is present."""
    rows = {}
    for x, y in points:
        rows.setdefault(y, []).append(x)
    for r in rows.values():
        r.sort()
        require(len(r) == r[-1]-r[0]+1, r)
    total = 0
    for i, j in combinations(sorted(rows), 2):
        s = j-i
        a, b = rows[i], rows[j]
        if D % s == 0:
            step = D//s
            total += max(0, len(a)-step)*len(b) + max(0, len(b)-step)*len(a)
        for h in range(1, s):
            d = gcd(h, s)
            if D % d:
                continue
            q = s//d
            shift = (D//d)*pow(h//d, -1, q) % q
            middle = rows.get(i+h, [])
            for sign in (-1, 1):
                for x in a:
                    for z in range(b[0]+(x-sign*shift-b[0]) % q, b[-1]+1, q):
                        m, rem = divmod((s-h)*x+h*z+sign*D, s)
                        require(rem == 0, (i, j, h, x, z, sign, D))
                        inside = bool(middle) and middle[0] <= m <= middle[-1]
                        if a[0]+D <= x <= a[-1]-D and b[0]+D <= z <= b[-1]-D:
                            require(inside, ("trim", i, j, h, x, z, D))
                        total += inside
    return total


def weighted_check(a, D):
    """Check that the phi sum with q=1 removed equals the h sum."""
    W = len(a)-1
    lhs = Fraction()
    rhs = Fraction()
    for i, j in combinations(range(W+1), 2):
        s = j-i
        for d in range(1, s):
            if s % d or D % d:
                continue
            q = s//d
            phi = sum(gcd(k, q) == 1 for k in range(1, q+1))
            lhs += Fraction(2*a[i]*a[j]*phi, q)
        for h in range(1, s):
            d = gcd(h, s)
            if D % d == 0:
                rhs += Fraction(2*a[i]*a[j]*d, s)
    require(lhs == rhs, (a, D, lhs, rhs))


def test(name, pts):
    hist = brute(pts)
    lo, hi = min(y for x, y in pts), max(y for x, y in pts)
    a = [sum(y == i for x, y in pts) for i in range(lo, hi+1)]
    for D in range(1, max(hist)+2):
        require(row_counts(pts, D) == hist[D], (name, D))
        weighted_check(a, D)
    print(name, "n", len(pts), "max", max(hist.values()), "at D",
          sorted(k for k in hist if hist[k] == max(hist.values())))


if __name__ == "__main__":
    for w, h in [(3, 2), (4, 3), (10, 2), (7, 7), (9, 6)]:
        test(f"{w}x{h}", [(x, y) for x in range(w) for y in range(h)])
    tri = [(x, y) for x in range(9) for y in range(9-x)]
    test("triangle", tri)
    test("sheared", [(x+17*y-100, y-2) for x, y in tri])
    test("disk", [(x, y) for x in range(-4, 5) for y in range(-4, 5)
                  if x*x+y*y <= 16])
    test("gaps", [(0, 0), (1, 2), (2, 5)])  # unimodular, empty intervening rows
    print("All finite checks passed.")
