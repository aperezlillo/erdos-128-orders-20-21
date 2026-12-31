"""Numerical and exact checks for the four-support argument."""
from itertools import product
from math import hypot, log, sqrt, fsum
from random import Random


def make_potentials(A, B):
    a, b = A/2, B/2
    r = hypot(a, b)
    lam = a+b-r

    def functions(x, u, v):
        # Integrate f' by partial fractions. Integrate f by parts.
        if x <= r-v:
            return 0., 0.
        f = (-u*u*log(x/(r-v)) - v*v*log((r-x)/v))/(2*r*r)
        f += v*v/(2*r)*(1/(r-x)-1/v)
        area = x*f-(v*v/(r-x)-x-v+r-v)/2
        return f, area

    p = functions(b, b, a)[0]
    q = functions(a, a, b)[0]
    assert abs(p+q-1) < 1e-10

    def potentials(x, y):
        X, Y = abs(x), abs(y)
        if X+Y <= r:
            f, F = functions(X, a, b)
            g, G = functions(Y, b, a)
            u = Y*(q-f)+G
            v = X*(p-g)+F
        else:
            v = (lam+X-Y-a+b)/2
            u = lam-v
        v *= 1 if x >= 0 else -1
        u *= 1 if y >= 0 else -1
        return (v+u)/2, (v-u)/2

    return potentials, lam, b/(2*(r-a))+a/(2*(r-b))


def test_grid(A, B):
    H, span, bound = make_potentials(A, B)
    T = [[H(i-A/2, j-B/2) for j in range(B+1)] for i in range(A+1)]
    losses = []
    eps = 1e-10
    for i, j in product(range(A), range(B)):
        sw, nw = T[i][j], T[i][j+1]
        se, ne = T[i+1][j], T[i+1][j+1]
        for x, y in ((sw, se), (nw, ne)):
            assert x[0] <= y[0]+eps and x[1] <= y[1]+eps
        for x, y in ((sw, nw), (se, ne)):
            assert x[0] <= y[0]+eps and x[1] >= y[1]-eps
        losses.append(max(0., 1-(ne[0]-sw[0]+se[1]-nw[1])))
    assert abs(T[A][B][0]-T[0][0][0]-span) <= eps
    assert abs(T[A][0][1]-T[0][B][1]-span) <= eps
    assert fsum(losses) < bound+eps and bound < 5
    return fsum(losses)


def maximal_chain(X):
    a, b = len(X), len(X[0])
    h = [0]*(b+1)
    for row in X:
        for i, x in enumerate(row, 1):
            h[i] = max(h[i], h[i-1])+x
    return h[-1]


def examples():
    # Integer geometry with arbitrary gaps, exact counts without rounding.
    rng = Random(213)
    for _ in range(500):
        xs = sorted(rng.sample(range(8), 4))
        S = [set(rng.sample(range(35), rng.randint(8, 32))) for _ in xs]
        A, C, B, D = map(len, S)
        def allowed(x, y):
            return all((xs[2]-xs[j])*x+(xs[j]-xs[0])*y in levels[j]
                       for j in (1, 3))
        levels = [{z*(xs[2]-xs[0]) for z in col} for col in S]
        X = [[int(allowed(x, y)) for y in sorted(S[2])] for x in sorted(S[0])]
        assert maximal_chain(X) <= C and maximal_chain(X[::-1]) <= D
        R = (A+B)*(C+D)
        margin = 2*R-4*(sum(map(sum, X))-5)
        assert margin >= 0 and margin*margin >= 2*R*R
    print("500 irregular integer configurations checked")


def relaxation():
    # Both x+y and x-y lie in [-s,s] on active cells. Each chain
    # thus meets at most 2s+1 of them. Use a rational feasible weight.
    from math import isqrt
    for t in (30, 100, 500, 3000):
        s = isqrt(2*t*t)
        length = 2*s+1
        # Centers are half-integral. |x|+|y| is integral.
        cells = 4*sum(min(t, max(0, s-i)) for i in range(t))
        if t <= 100:
            X = [[int(abs(i-t+.5)+abs(j-t+.5) <= s)
                  for i in range(2*t)] for j in range(2*t)]
            assert cells == sum(map(sum, X))
            assert max(maximal_chain(X), maximal_chain(X[::-1])) <= length
        ratio = (cells*2*t)/(length*(8*t)**2)
        print(f"fractional t={t} W/n^2={ratio:.8f}")


def rigid_squares():
    # Verify both determinant formulas on every exact interior square
    # satisfying the two path recurrences with zero incoming slack.
    from fractions import Fraction as F
    good = 0
    for a, b, c, d in product((0, 1), repeat=4):
        if b+d != c+d or a+b != d+b:
            continue
        good += 1
        P = [0, b, c, b+d]
        Q = [a, a+b, 0, d]
        def area(i, j, k):
            return ((P[j]-P[i])*(Q[k]-Q[i]) -
                    (P[k]-P[i])*(Q[j]-Q[i]))
        t1, t2 = -area(0, 1, 2), -area(3, 2, 1)
        assert t1 == b*(a+c) and t2 == d*(b+d)
        m = F(a+b+c+d, 4)
        assert F(t1+t2, 2) == 2*m*m >= max(m, 3*m-1)
    assert good == 4
    print("All 16 binary squares tested, 4 patterns with zero slack")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O.")
    losses = [test_grid(A, B) for A in range(1, 51)
              for B in range(1, A+1) if B/A > sqrt(2)-1]
    print(f"{len(losses)} rank rectangles, largest numerical deficit {max(losses):.6f}")
    examples()
    rigid_squares()
    relaxation()
    print("PASS")
