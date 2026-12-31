"""Supplementary checks for four parallel supports. Standard Python 3.10+."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import hypot, log, sqrt, fsum
from random import Random

# From the previous four-support check, commit e62d593.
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


def split(A, B, C, D):
    """Test the actual extension on a cell grid, including collapsed strips."""
    s, t = (A+B)/2, (C+D)/2
    c = 1-1/sqrt(2)
    L = s-t/2
    if not 0 <= L <= c*s:
        return None
    r = min(L/c, A, B)
    a = b = min(range(0,min(A,B)+1,2),key=lambda d: abs(d-r))
    assert abs(L-c*a) <= c*(1+abs(A-B)/2)+1e-10
    if a == 0:
        excess=A*B-(s*s-2*L**2)
        assert excess < 3
        return excess
    H, ell, err = make_potentials(a, b)
    assert abs(err-1-sqrt(2)) < 1e-10

    def collapse(i, full, sub):
        return min(0, i-sub/2)+max(0, i-full+sub/2)

    table = [[H(collapse(i, A, a), collapse(j, B, b)) for j in range(B+1)]
             for i in range(A+1)]
    old, new, crossed, deficits = [], [], [], []
    eps = 1e-9
    for i, j in product(range(A), range(B)):
        sw, nw = table[i][j], table[i][j+1]
        se, ne = table[i+1][j], table[i+1][j+1]
        for x, y in ((sw, se), (nw, ne)):
            assert x[0] <= y[0]+eps and x[1] <= y[1]+eps
        for x, y in ((sw, nw), (se, ne)):
            assert x[0] <= y[0]+eps and x[1] >= y[1]-eps
        e = ne[0]-sw[0]+se[1]-nw[1]
        deficits.append(max(0, 1-e))
        strips = (a//2 <= i < A-a//2) + (b//2 <= j < B-b//2)
        (old, new, crossed)[strips].append(e)
    assert len(old) == a*b
    assert max(new, default=0) <= 1+eps and not any(crossed)
    assert abs(fsum(new)-2*ell*(A+B-a-b)) < eps
    assert fsum(max(0, 1-e) for e in old) <= err+eps
    certified = 2*ell*t+fsum(deficits)
    sharp = s*s-2*L**2
    assert certified <= sharp+3+eps
    return certified-sharp


def graph_connected(edges):
    graph = defaultdict(set)
    for x, y in edges:
        graph[(0, x)].add((1, y))
        graph[(1, y)].add((0, x))
    visited, stack = set(), [next(iter(graph))]
    while stack:
        u = stack.pop()
        if u not in visited:
            visited.add(u)
            stack.extend(graph[u]-visited)
    return len(visited) == len(graph)


def rational_trials(rng):
    # Scale the fourth levels by q. Both graphs ignore all isolated vertices.
    count = 0
    for _ in range(2000):
        p, q = rng.randint(1, 6), rng.randint(1, 6)
        X, Y, Z = [set(rng.sample(range(-30, 31), rng.randint(10, 60)))
                   for _ in range(3)]
        W = set(rng.sample(range(-80, 81), rng.randint(10, 150)))
        edges = [(x, y, x+y, q*x-p*y) for x, y in product(X, Y)
                 if x+y in Z and q*x-p*y in W]
        n = len(X)+len(Y)+len(Z)+len(W)
        assert 28*len(edges) <= n*n+28*6
        if len(edges) >= 2:
            count += 1
            assert not (graph_connected((x, y) for x, y, z, w in edges)
                        and graph_connected((z, w) for x, y, z, w in edges))
    return count


def sharp_examples():
    u, v, w, z = (0, 2, 3, 6)
    assert Fraction((w-v)*(z-u), (w-u)*(z-v)) == Fraction(1, 2)
    for h in range(1, 26):
        T = 0
        # First and third heights are 3x and (3/2)y. Double every height
        # to get integral coordinate pairs and interpolate at offsets 2,6.
        for x, y in product(range(-3*h, 3*h+1), repeat=2):
            first, third = 6*x, 3*y
            second = (first+2*third)//3
            fourth = 2*third-first
            assert second == 2*(x+y) and fourth == -6*(x-y)
            T += abs(second) <= 8*h and abs(fourth) <= 24*h
        assert T == 28*h*h+8*h+1


def split_sum():
    def H(s, t):
        if 2*s <= t:
            return s*s
        if 2*s*s <= t*t:
            return s*s-(2*s-t)**2/2
        return (2-sqrt(2))*s*t

    scale = 200
    best, count = -1, 0
    for S in range(2*scale, 6*scale+1):
        for v in range(scale, S//2+1):
            t = 7*scale-S
            M = (H(v, t)+H(S-v, t))/scale**2
            assert M <= 7+1e-12
            best, count = max(best, M), count+1
    assert best == 7
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    rng = Random(66931)
    values = []
    for _ in range(600):
        A, B = rng.randint(3, 66), rng.randint(3, 66)
        N = rng.randint(int(sqrt(2)*(A+B))+1, 2*(A+B))
        r = split(A, B, N//2, N-N//2)
        if r is not None:
            values.append(r)
    print(f"{len(values)} middle-branch cases, largest excess {max(values):.6f}")
    print(f"{split_sum()} triples of real sizes on a mesh, maximum 7")
    print(f"{rational_trials(rng)} rational examples with disconnected opposite graph")
    sharp_examples()
    print("25 lower examples checked by interpolation")
    print("PASS")
