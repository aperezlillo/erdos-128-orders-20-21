"""Finite exact checks for the density reduction. Python 3.10+ standard library."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, prod
from collections import Counter


def check_spectrum():
    n = 4
    states = range(1 << n)
    ps = [Q(1, 5), Q(1, 3), Q(1, 2), Q(4, 5)]
    def bits(s):
        return [i for i in range(n) if (s >> i) & 1]
    def probability(x, p):
        return prod(p[i] if (x >> i) & 1 else 1 - p[i] for i in range(n))
    w = [probability(x, ps) for x in states]
    variance = [prod(ps[i] * (1-ps[i]) for i in bits(s)) for s in states]
    # The unnormalised Fourier coefficients below are inner products with
    # products of centred Bernoulli variables. Divide squared coefficients
    # by the corresponding basis norms.
    table = [[w[x] * prod(((x >> i) & 1) - ps[i] for i in bits(s))
              for x in states] for s in states]
    count = 0
    for code in range(1 << len(states)):
        f = [(code >> x) & 1 for x in states]
        if any(f[x] > f[x | (1 << i)] for x in states for i in range(n)):
            continue
        count += 1
        u = sum(w[x] * f[x] for x in states)
        spectrum = [sum(a*b for a,b in zip(row, f))**2 / var
                    for row, var in zip(table, variance)]
        assert sum(spectrum[1:]) == u * (1-u)
        for i in range(n):
            zero = sum(w[x] * f[x & ~(1 << i)] for x in states)
            one = sum(w[x] * f[x | (1 << i)] for x in states)
            I = one-zero
            assert u-zero == ps[i]*I
            assert sum(spectrum[s] for s in states if (s >> i) & 1) == I*ps[i]*(1-ps[i])
            # Squared noise norm of the derivative at rho^2 = delta/4.
            noise = sum(spectrum[s] * Q(1,20)**(s.bit_count()-1)
                        for s in states if (s >> i) & 1) / (ps[i]*(1-ps[i]))
            assert noise**3 <= I**4
    assert count == 168
    print("monotone events, exact biased Fourier and restriction checks", count)


def check_transversal_rounding():
    cases = 0
    for m in (20, 27, 149):
        for size in range(1,46):
            h = ceil(Q(3*size,m))+1
            for a in range(size+1):
                q = min(1,Q(ceil(Q(a*m,size))+2,m)) if a else 0
                B = ceil(size*q)
                assert a <= B <= min(size, a+h-1)
                for scale in range(1,7):
                    for z in range(size*scale+1):
                        s = min(size,z//scale+h)
                        if a <= size-s:
                            assert scale*B <= scale*size-z
                        cases += 1
    print("block rounding cases", cases)


def check_cuts():
    n = 6
    points = [1 << i for i in range(n)]
    cuts = [(0,0,0), (0,1,1), (1,0,1), (1,1,0)]
    count = 0
    for a,b,c in combinations(range(1,1<<n),3):
        if a & b & c:
            continue
        total = a|b|c
        halves = []
        for mask in (a & ~c, b & ~a, c & ~b):
            items = [x for x in points if x & mask]
            halves.append((sum(items[::2]), sum(items[1::2])))
        assert sum(sum(pair) for pair in halves) == total
        queries = [sum(halves[i][j] for i,j in enumerate(pattern)) for pattern in cuts]
        assert all(2*x.bit_count() <= total.bit_count()+3 for x in queries)
        for x,y in combinations(points,2):
            pair = x|y
            if (pair & a) and (pair & b) and (pair & c):
                assert any(pair & query == pair for query in queries)
        count += 1
    print("empty-intersection triples checked", count)


def check_coupling():
    # A bad Fano list on seven points, with an eighth unused point.
    rows = [{x for x in range(8) if (x & y).bit_count() % 2} for y in range(1,8)]
    assert all(len(e) == 4 for e in rows)
    # Two source points per block, uniformly mapped to four targets apiece.
    order = [0,1,2,4,3,5,6,7]
    left, right = order[:4], order[4:]
    counts = [Counter() for row in rows]
    count = 0
    for f in product(left, left, right, right):
        pre = [sum(1<<j for j,x in enumerate(f) if x in row) for row in rows]
        for x,y in combinations(range(4),2):
            assert any(mask & ((1<<x)|(1<<y)) == 0 for mask in pre)
        for counter,mask in zip(counts,pre):
            counter[mask] += 1
        count += 1
    for row,counter in zip(rows,counts):
        sizes = [len(row & set(s)) for s in (left,left,right,right)]
        for mask in range(16):
            expected = prod(q if (mask>>j)&1 else 4-q for j,q in enumerate(sizes))
            assert counter[mask] == expected
    print("maps preserving failure and product marginals", count)


def check_capped_blocks():
    # Test the smallest remaining size when a transversal has size < 2 L k.
    # This includes the case n_i'=5k where a positive count shrinks.
    count = shrunk = 0
    for k in range(1,81):
        size = 5*k
        for n in (size+1, 7*k, 1000*k, 10**80):
            for m in (20, 23, 50, 201, 4096):
                h = (3*size+m-1)//m+1
                for a in range(k+1):
                    units = min(m, (m*a+n-1)//n + 2) if a else 0
                    B = (size*units + m-1)//m
                    assert (B>0)==(a>0) and m*B>=size*units
                    assert B<=a+h-1
                    shrunk += int(B<a)
                    for L in (1,2,17):
                        assert L*B <= L*size-(2*L*k-1)
                        count += 1
    assert shrunk>0
    print("capped-block capacity tests",count,"profiles with reduced count",shrunk)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that assertions remain active.")
    check_spectrum()
    check_transversal_rounding()
    check_cuts()
    check_coupling()
    check_capped_blocks()
