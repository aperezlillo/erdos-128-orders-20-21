"""Finite exact checks for the arithmetic-column results on Erdős #669."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run without -O. These checks use assertions.")


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def neg(u):
    return -u[0], -u[1]


def fans(k):
    # Choose consecutive rays as the standard basis. The remaining rays
    # before (-1,0) form a smooth subdivision of this unimodular cone.
    chains = {((0, 1), (-1, 0))}
    for _ in range(k-2):
        nxt = set()
        for c in chains:
            for i, (u, v) in enumerate(zip(c, c[1:]), 1):
                nxt.add(c[:i] + ((u[0]+v[0], u[1]+v[1]),) + c[i:])
        chains = nxt
    for c in sorted(chains):
        half = ((1, 0),) + c[:-1]
        yield half + tuple(map(neg, half))


def area(U):
    return sum(abs(det(a, b)) for a, b in combinations(U[:len(U)//2], 2))


def matrix(U):
    m = len(U)
    M = [[0]*m for _ in U]
    for i, u in enumerate(U):
        left, right = U[i-1], U[(i+1) % m]
        assert det(left, u) == det(u, right) == 1
        M[i][i] = -det(left, right)
        M[i][i-1] = M[i][(i+1) % m] = 1
    return M


def supports(U):
    return [sum(max(0, det(v, u)) for v in U[:len(U)//2]) for u in U]


def signatures(U):
    # The cyclic sequence of diagonal entries fixes the whole fan up to
    # an integral change of basis, by the three-term recurrence.
    diag = tuple(row[i] for i, row in enumerate(matrix(U)))
    return min(d[i:]+d[:i] for d in (diag, diag[::-1]) for i in range(len(d)))


def normal_form(M):
    # Restrict -M to sum zero after fixing coordinates 0 and 1 by translation.
    J = range(2, len(M)-1)
    H = [[F(-M[i][j]+M[-1][j]+M[i][-1]-M[-1][-1]) for j in J] for i in J]
    # LDL^T with unit diagonal in L.
    L = []
    D = []
    for i, row in enumerate(H):
        curr = []
        for j in range(i):
            curr.append((row[j]-sum(curr[t]*L[j][t]*D[t] for t in range(j)))/D[j])
        D.append(row[i]-sum(x*x*d for x, d in zip(curr, D)))
        assert D[-1] > 0
        L.append(curr + [F(1)])
    return L, D


def nearest(U, z, LD, n):
    """Minimum penalty at one residue. Exact branch and bound, no floats."""
    L, D = LD
    A, k = sum(z)//2, len(U)//2
    # Translate n*z/(2A) to 1/2 at both standard basis vectors.
    shift = [F(1, 2)-F(n*x, 2*A) for x in z[:2]]
    t = [F(n*zi, 2*A) + dot(u, shift)-F(1, 2) for zi, u in zip(z, U)]
    assert t[:2] == [0, 0] and sum(t) == n-k
    target = t[2:-1]
    d = len(target)
    trial = [0]*d
    best, winner = F(2*k), None  # squared norm = twice the claimed penalty

    def search(i, cost):
        nonlocal best, winner
        if cost >= best:
            return
        if i < 0:
            best, winner = cost, tuple(trial)
            return
        center = target[i]-sum(L[j][i]*(trial[j]-target[j]) for j in range(i+1, d))
        radius2 = (best-cost)/D[i]
        mid = center.numerator // center.denominator
        rad = isqrt(radius2.numerator // radius2.denominator) + 1
        for b in sorted(range(mid-rad, mid+rad+1), key=lambda x: abs(x-center)):
            extra = (b-center)**2 * D[i]
            if cost + extra >= best:
                break
            trial[i] = b
            search(i-1, cost+extra)

    search(d-1, F(0))
    assert winner is not None
    h = [0, 0] + list(winner) + [n-k-sum(winner)]
    return best/2, h


def bounds(h):
    k = len(h)//2
    return [(-h[i+k], h[i]) for i in range(k)]


def count_strips(U, h):
    # Two actual independent coordinates determine each transversal.
    intervals = bounds(h)
    (a, b), (c, d) = intervals[:2]
    rest = [(u, v, lo, hi) for (u, v), (lo, hi) in zip(U[2:], intervals[2:])]
    return sum(all(lo <= u*x+v*y <= hi for u, v, lo, hi in rest)
               for x in range(a, b+1) for y in range(c, d+1))


def integer_points(U, h):
    # Replace (u,v) by (u,cu+v), avoiding zeros in the second coordinate.
    k = len(h)//2
    c = 1
    while any(c*u+v == 0 for u, v in U):
        c += 1
    denom = [c*u+v for u, v in U[:k]]
    scale = 1
    for d in denom:
        scale = scale*abs(d)//gcd(scale, abs(d))
    return [(u*(scale//d), j*(scale//d))
            for (u, v), d, (lo, hi) in zip(U, denom, bounds(h))
            for j in range(lo, hi+1)]


def census(P, k):
    assert len(set(P)) == len(P)
    tally = Counter()
    for (x, y), (a, b) in combinations(P, 2):
        A, B = y-b, a-x
        g = gcd(A, B)
        if A < 0 or (A == 0 and B < 0):
            g = -g
        A, B = A//g, B//g
        tally[A, B, A*x+B*y] += 1
    target = k*(k-1)//2
    return (sum(v == target for v in tally.values()),
            sum(v >= target for v in tally.values()))


def model(k):
    all_fans = list(fans(k))
    A = min(map(area, all_fans))
    reps = {}
    for U in all_fans:
        M, z = matrix(U), supports(U)
        assert [dot(row, z) for row in M] == [1]*(2*k)
        assert sum(z) == 2*area(U)
        assert sum(map(sum, M)) == 12-2*k
        assert all(dot(row, [u[j] for u in U]) == 0 for row in M for j in (0, 1))
        if area(U) == A:
            reps[signatures(U)] = U
    print(f"k={k} smooth chains={len(all_fans)} min area={A} minimizing classes={len(reps)}")
    if k > 7:
        return
    cases = {}
    for U in reps.values():
        M, z = matrix(U), supports(U)
        LD = normal_form(M)
        for r in range(2*A):
            delta, h = nearest(U, z, LD, r)
            assert 0 <= delta <= F(2*k-3, 2)
            n = r + 2*A*(k+1)
            h = [x+(k+1)*v for x, v in zip(h, z)]
            assert sum(h) + k == n
            assert min(dot(row, h) for row in M) > 0
            assert min(hi-lo+1 for lo, hi in bounds(h)) > k
            T = F(n*n, 4*A)+F(k-2, 4)-delta
            assert T.denominator == 1 and T > 2*n
            if r not in cases or delta < cases[r][0]:
                cases[r] = delta, U, h, int(T)
    for r, (delta, U, h, T) in cases.items():
        assert cases[(-r) % (2*A)][0] == delta
        assert count_strips(U, h) == T
        if r == 0 or (k <= 5 and r in (1, 2*A-1)):
            P = integer_points(U, h)
            assert len(P) == r + 2*A*(k+1)
            assert census(P, k) == (T, T+k)
    deficits = [int(cases[r][0]) for r in range(2*A)]
    print("  residue count", len(cases), "largest penalty", max(v[0] for v in cases.values()),
          "floor bound misses", [(i, x) for i, x in enumerate(deficits) if x])


def four():
    U = ((1, 0), (0, 1), (1, 1), (-1, 1))
    for n in range(42, 351):
        t = (3*n+3)//7
        p, q = t//2, (t+1)//2
        s = 3*t-n-2
        a, b, c, d = [(s+i)//4 for i in range(4)]
        h = [p-1, q-1, t-2-c, q-1-d, 0, 0, -a, p-1-b]
        assert sum(h) == n-4
        expected = (n*n+14)//28
        assert count_strips(U, h) == expected
        if n <= 83:
            P = integer_points(U, h)
            assert len(P) == n and census(P, 4) == (expected, expected+4)
    print("k=4 corner construction checked for 42..350, all-pairs census for 42..83")


def translated_examples():
    # Theorem 3 uses a random translate. Here find a witness by exact
    # enumeration of a small subset of possible translates. At scale
    # (n-k)/(2A) try shifts (i,j)/(2A). Nothing in the proof assumes
    # that these shifts suffice in general.
    checks = 0
    for k in range(4, 8):
        U = min(fans(k), key=area)
        A, z = area(U), supports(U)
        for n in (k+1, 2*k+1, 3*k+4, 7*k+1, 2*A+2*k+3):
            target = ((n-k)**2+4*A-1)//(4*A)
            for idx in range((2*A)**2):
                shift = divmod(idx, 2*A)
                h = [((n-k)*zi+dot(u, shift))//(2*A) for u, zi in zip(U, z)]
                assert sum(h)+k <= n
                if count_strips(U, h) < target:
                    continue
                assert all(hi >= lo for lo, hi in bounds(h))
                h[0] += n-k-sum(h)
                P = integer_points(U, h)
                assert len(P) == n and census(P, k)[0] >= target
                checks += 1
                break
            else:
                raise RuntimeError(f"No translate found at k={k}, n={n}")
    print("Translated polygons checked by all-pairs census:", checks)


def upper(k):
    gain = {4: F(1), 5: F(10, 3), 6: F(67, 9)}.get(k, F(1500*k**3, 41209) if k == 7 else F(648*k**3, 17689))
    c = F(1, 1)/(k*(k-1)+2*gain)
    r = 2*k//3
    h = F(1, k*(k-1)+r*(r-1)*(k-r-1))
    return c, h


def main():
    for k in range(4, 12):
        model(k)
    four()
    translated_examples()
    for k in range(4, 1001):
        previous = min(F(1, (k+3)*(k-2)), F(2, 3*k*(k-2)))
        assert 4*(k-1)*(k*(k-2)+6) < 6*k*k*(k-1)
        c, h = upper(k)
        assert c == previous if k == 4 else c < previous
        if k >= 8:
            assert h < c
        if k <= 10:
            print(f"k={k} published-input upper={c} upper with preprint={min(c, h)}")
    try:
        census([(0, 0), (0, 0)], 4)
    except AssertionError:
        print("Duplicate-point control rejected")
    else:
        raise RuntimeError("Duplicate-point control failed")
    print("PASS")


if __name__ == "__main__":
    main()
