"""Finite exact checks for the two-conjugate argument. Use Python 3.10+."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product


def swaps():
    count = 0

    def visit(r, x, y, z, w, depth):
        nonlocal count
        count += 1
        assert z == x+y and w == x-r*y
        assert w*w+r*z*z == (1+r)*(x*x+r*y*y)
        if depth:
            visit(1/r, y, x, z, -w/r, depth-1)
            visit(-r/(1+r), x, -z, -y, w/(1+r), depth-1)
            visit(1/r, x, -r*y, w, z, depth-1)

    for r, x, y in product((Q(2), Q(-3), Q(4, 7)), range(-2, 3), range(-2, 3)):
        visit(r, Q(x), Q(y), Q(x+y), x-r*y, 6)
    print(f"{count} exact checks of swaps and the square relation")


def rank(M):
    A = [[Q(v) for v in row] for row in M]
    m, n = len(A), len(A[0])
    h = 0
    for j in range(n):
        k = next((i for i in range(h, m) if A[i][j]), None)
        if k is None:
            continue
        A[h], A[k] = A[k], A[h]
        for i in range(h+1, m):
            if A[i][j]:
                c = A[i][j]/A[h][j]
                for col in range(j, n):
                    A[i][col] -= c*A[h][col]
        h += 1
    return h


def checks(B, D, c):
    # v=a+b*sqrt(D), conjugate v'=a-b*sqrt(D). For these examples
    # lambda=c+sqrt(D). Use coefficient pairs throughout.
    S = set(product(range(-B, B+1), repeat=2))
    E = []
    for (a, b), (u, v) in product(S, repeat=2):
        z, w = (a+u, b+v), (a-c*u-D*v, b-u-c*v)
        if z in S and w in S:
            E.append(((a, b), (u, v), z, w))
    T = len(E)
    degrees = [Counter(e[i] for e in E) for i in range(4)]
    pairs = list(combinations(range(4), 2))
    assert all(len({(e[i], e[j]) for e in E}) == T for i, j in pairs)
    h = sum(Q(1, degrees[i][e[i]]*degrees[j][e[j]])
            for e in E for i, j in pairs)-6

    # An invertible change of basis replaces v,v',v^2,v'^2 by the
    # four integer-valued functions below, preserving both initial spans.
    def feature(a, b):
        return a, b, a*a+D*b*b, a*b

    F = [[feature(*v) for v in e] for e in E]
    # Integer Gram matrix of centered columns, multiplied by T.
    data = [[V[i][j] for V in F] for j in range(4) for i in range(4)]
    G = [[T*sum(x*y for x, y in zip(A, B))-sum(A)*sum(B)
          for B in data] for A in data]
    assert rank([r[:8] for r in G[:8]]) == 4
    assert rank(G) == 10
    for i in range(4):
        I = list(range(i, 16, 4))
        assert rank([[G[r][s] for s in I] for r in I]) == 4
        # The full space of quadratics plus constants has dimension 6.
        assert rank([(1, a, b, a*a, a*b, b*b) for a, b in degrees[i]]) == 6
    assert h >= Q(16, 3)

    # In coefficient coordinates U=span((s,t)). The pair of offsets
    # perpendicular to U distinguishes Y, since U is not an eigendirection.
    for s, t in ((1, 0), (0, 1), (1, 1), (1, -2)):
        offsets = {(s*v-t*u, s*(u+c*v)-t*(c*u+D*v)) for u, v in S}
        assert len(offsets) == len(S)
        groups = Counter(s*e[0][1]-t*e[0][0] for e in E)
        assert max(groups.values())**2 <= len(S)**3
    # These are finite sparse illustrations, not examples approaching
    # the threshold T>=n^2/28.
    n = 4*len(S)
    print(f"lambda={c}+sqrt({D}), n={n}, T={T}, ranks 4 and 10, h={float(h):.6f}")


def conic():
    # The affine curve b=a^2: two translates have at most one common point.
    P = [(a, a*a) for a in range(-10, 11)]
    Y = list(product(range(-5, 6), repeat=2))
    Z = defaultdict(set)
    for i, (s, t) in enumerate(Y):
        for a, b in P:
            Z[a+s, b+t].add(i)
    intersections = Counter(pair for I in Z.values() for pair in combinations(sorted(I), 2))
    assert max(intersections.values()) == 1
    assert sum(len(I)*(len(I)-1) for I in Z.values()) <= 2*len(Y)*(len(Y)-1)
    print(f"{len(Y)} translates of an irreducible conic sample checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    swaps()
    for params in ((3, 2, 0), (4, 2, 1), (5, 3, 0), (5, 5, 0)):
        checks(*params)
    conic()
    print("PASS")
