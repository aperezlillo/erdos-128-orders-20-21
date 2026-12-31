#!/usr/bin/env python3
"""Independent, standard-library audit of the finite certificate in §4.

Run without arguments for certificate.json, or pass its path.
Only the mathematical specification and the JSON are inputs.  The checks
remain active under python -O. In addition to traversing the splits, count
the covered volume of the ordered simplex exactly by a separate recurrence.
"""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, floor, isqrt, lcm
from pathlib import Path
import json
import sys

B = Q(499, 500)
BSTAR = Q(999, 1000)
EPS = Q(41, 2000)
LIMIT = 34 * B / 21
GRID = tuple(Q(i, 25) for i in range(5, 26, 2))
THRESHOLDS = range(10)
F_SCALE = Q(499, 513)
G_SCALE = Q(499, 5250)


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def constants():
    # Tight enclosing rationals for sqrt(2).  Use the worse endpoint
    # separately for the coefficient and the additive constant.
    d = 10**12
    a = isqrt(2 * d * d)
    lo, hi = Q(a, d), Q(a + 1, d)
    require(lo**2 < 2 < hi**2, "sqrt enclosure")
    leading = (2 - lo) / 16
    for n in range(64):
        require(floor(leading * n**2 + 1 + hi) <= B * n**2 / 28 + 6,
                f"small case n={n}")
    require(BSTAR > B and BSTAR * (500 - Q(1, 2)) >= B * 500, "large degree")
    for n in range(64, 501):
        require(BSTAR * (n - Q(1, 2)) > n - 1, f"rounded degree n={n}")
    require(3 * B / 14 >= GRID[0] and GRID[-1] == 1, "weight range")
    c = Q(163, 200)
    require(max(Q(1, 32), (2-c)**2 / 40) < B / 28, "class sizes")
    require(3136*c**3/(27*B**2) < 64 and
            14*c/B + 784*c**3/(9*B**2) < 64, "conic exclusions")
    mass = 28 / B  # edge mass times n^2
    require(mass * B / 14 == 2, "first moment")
    require(mass * (B / 14)**2 * (6 + Q(16, 3)) == LIMIT, "second moment")
    require(all((y-x) / 8 == Q(1,100) for x,y in zip(GRID, GRID[1:])),
            "rounding correction")
    require(F_SCALE*mass*leading < 1 and
            Q(1, 4*64) + F_SCALE*mass*(1+hi)/64**2 <= EPS, "retention error")
    require(G_SCALE*mass*3/8 == 1, "cross-class pairs")


def unique_object(items):
    result = dict(items)
    require(len(items) == len(result), "duplicate JSON key")
    return result


def leaf_boxes(tokens):
    # Store only inequalities directly imposed on the path. For a sorted
    # vector the extremal feasible values follow by taking prefix maxima
    # and suffix minima of these inequalities.
    pending = [([], [])]
    for node in tokens:
        require(pending, "trailing token")
        lower, upper = pending.pop()
        L = [max([Q(0)] + [q for i,q in lower if i <= j]) for j in THRESHOLDS]
        U = [min([Q(1)] + [q for i,q in upper if i >= j]) for j in THRESHOLDS]
        require(all(l < u for l,u in zip(L,U)), "empty or flat box")
        if type(node) is int:
            require(node in THRESHOLDS, "invalid split")
            mid = (L[node] + U[node]) / 2
            pending.append((lower, upper + [(node, mid)]))
            pending.append((lower + [(node, mid)], upper))
        else:
            require(type(node) is dict, "malformed leaf")
            yield L,U,node
    require(not pending, "truncated tree")


def ordered_volume(L,U):
    # In each elementary interval of length w, k ordered coordinates
    # occupy volume w^k/k!. Ignore boundaries of zero volume here.
    cuts = sorted(set(L + U + [Q(0), Q(1)]))
    partial = [Q(1)] + [Q(0)] * 10
    for a,b in zip(cuts, cuts[1:]):
        updated = partial.copy()
        for start, old in enumerate(partial):
            if not old:
                continue
            for j in range(start, 10):
                if not L[j] <= a < b <= U[j]:
                    break
                old = old * (b-a) / (j+1-start)
                updated[j+1] += old
        partial = updated
    return partial[10]


def check_faces(boxes):
    # Assign equality at an internal cut to the upper child.  Half-open
    # membership is unchanged on rounding every p_j down to a cut, keeping
    # 1 fixed. Rounding is monotone, so this also tests ties and all faces.
    cuts = sorted({q for L,U,_ in boxes for q in L+U})
    masks = []
    for j in THRESHOLDS:
        masks.append([sum(1 << i for i,(L,U,_) in enumerate(boxes)
                          if L[j] <= q and (q < U[j] or q == U[j] == 1))
                      for q in cuts])
    count = 0
    for p in combinations_with_replacement(range(len(cuts)),10):
        hits = (1 << len(boxes)) - 1
        for j,k in enumerate(p):
            hits &= masks[j][k]
        if hits.bit_count() != 1:
            raise ValueError(f"gap or overlap at {tuple(cuts[k] for k in p)}")
        count += 1
    print(f"{count} ordered cut representatives covered uniquely under tie rule")


def profiles():
    # Stars and bars, with four stars among 14 slots. Store the features
    # (1,S,P[0:10],F[0:10],G[0:10],H) in exactly this order.
    result = {}
    for stars in combinations(range(14), 4):
        ids = tuple(s-i for i,s in enumerate(stars))
        y = tuple(GRID[i] for i in ids)
        S = sum(y)
        H = (S*S - sum(t**2 for t in y))/2
        P, F, G = [], [], []
        for j in THRESHOLDS:
            r = sum(t <= GRID[j] for t in y)
            adjacent = y.count(GRID[j]) + y.count(GRID[j+1])
            P.append(sum(y[:r], Q(0))/2 + Q(adjacent,100))
            F.append(F_SCALE * int(r == 4))
            G.append(G_SCALE * comb(r,2))
        result[ids] = integerize([Q(1), S] + P + F + G + [H])
    require(len(result) == comb(14,4) == 1001, "grid coverage")
    return result


def integerize(xs):
    scale = lcm(*(x.denominator for x in xs))
    return scale, [x.numerator * (scale // x.denominator) for x in xs]


def dual(L,U,node):
    allowed = {str(i) for i in range(52)}
    require(node.keys() <= allowed, "unknown dual row")
    require(all(type(v) is int for v in node.values()), "non-integer weight")
    w = [Q(node.get(str(i),0), 10**8) for i in range(52)]
    require(min(w[:51]) >= 0, "negative inequality multiplier")
    w[51] += Q(1, 10**6)
    # Collect the coefficients of the primal features, subtracting H.
    P, F, G = [], [], []
    value = 2*w[51] - w[50]
    for j in THRESHOLDS:
        a,b,c,d,e = w[j:50:10]
        P.append(-a - (L[j]+U[j])*(b+c))
        F.append(b+d)
        G.append(c+e)
        value += -(a + (b+c)*U[j])*L[j] + EPS*(b+d) + (d+e)*U[j]**2
    return value, integerize([-w[50], w[51]] + P + F + G + [Q(-1)])


def verify(path):
    constants()
    tokens = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    require(type(tokens) is list, "expected token list")
    grid = profiles()
    bounds = []
    volume = Q(0)
    minimum = None
    boxes = list(leaf_boxes(tokens))
    for leaf,(L,U,node) in enumerate(boxes,1):
        volume += ordered_volume(L,U)
        bound, (scale,coeff) = dual(L,U,node)
        require(bound < LIMIT, f"objective fails at leaf {leaf}: {bound}")
        bounds.append(bound)
        nonzero = [(j,v) for j,v in enumerate(coeff) if v]
        for ids, (mult,values) in grid.items():
            slack = sum(v*values[j] for j,v in nonzero)
            require(slack >= 0, f"majorization fails at leaf {leaf} type {ids}")
            if minimum is None or slack*minimum[1] < minimum[0]*scale*mult:
                minimum = (slack, scale*mult, leaf, ids)
    require(volume * factorial(10) == 1, "incomplete volume")
    require(len(bounds) == 189 and len(tokens) == 377, "tree size mismatch")
    require(max(bounds) == Q(1292626326519,800000000000), "maximum mismatch")
    check_faces(boxes)
    print(f"{len(bounds)} leaves, {len(bounds)*len(grid)} comparisons, ordered volume {volume}")
    print(f"maximum {max(bounds)} at leaf {1+bounds.index(max(bounds))}")
    print(f"target {LIMIT}, strict margin {LIMIT-max(bounds)}")
    s,t,leaf,ids = minimum
    print(f"minimum pointwise slack {Q(s,t)} at leaf {leaf}, grid indices {ids}")


if __name__ == "__main__":
    default = Path(__file__).with_name("certificate.json")
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else default)
