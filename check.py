"""Finite tests of the two-line construction. Pure Python 3.10+."""
from collections import Counter
from math import isqrt
import argparse


class Field:
    """F_p or F_p[u]/(u^2-v), encoded x + p*y for x + y*u."""

    def __init__(self, p, degree):
        assert degree in (1, 2) and p > 2 and all(p % j for j in range(2, isqrt(p) + 1))
        self.p, self.q = p, p ** degree
        self.v = next(j for j in range(2, p) if pow(j, (p - 1) // 2, p) == p - 1)
        self.root = {self.mul(i, i): i for i in range(self.q)}
        self.S = {a for a in self.root if self.sub(1, a) in self.root}
        assert len(self.S) == (self.q + 3) // 4

    def add(self, a, b):
        p = self.p
        return (a % p + b % p) % p + p * ((a // p + b // p) % p)

    def sub(self, a, b):
        p = self.p
        return (a % p - b % p) % p + p * ((a // p - b // p) % p)

    def mul(self, a, b):
        p = self.p
        x, y = a % p, a // p
        z, w = b % p, b // p
        return (x*z + self.v*y*w) % p + p*((x*w + y*z) % p)

    def inv(self, a):
        p = self.p
        x, y = a % p, a // p
        return self.mul(pow((x*x-self.v*y*y) % p, -1, p), x+p*((-y) % p))

    def pair(self, x, y):
        return {self.add(x, y), self.sub(x, y)}


def construction(F):
    p, q = F.p, F.q
    h = F.inv(2)
    assert q % 24 == 1 and p>11
    x, y = F.root[p-2], F.root[3]
    assert x not in F.root and F.add(5,F.mul(3,y)) not in F.root
    R = {0, F.inv(4), F.mul(3,F.inv(4))}
    for u in F.pair(5, F.mul(3,y)):
        R |= F.pair(h,F.mul(x,u))
    D = ({h} | F.pair(h,F.mul(F.inv(4),y)) |
         F.pair(8,F.mul(4,y)) | F.pair(p-7,F.mul(4,y)))
    assert len(R)==len(D)==7
    return 'seven', h, R, D


def verify(F, config):
    """Check all tangent and degree conditions at the field-element level."""
    _, c2, R, D = config
    c, s = F.root[c2], F.root[F.sub(1, c2)]
    B = F.S - D - {1}
    assert R <= F.S - {1} and D <= F.S - {1}
    red = {i for i in range(F.q) if F.mul(i, i) in R}
    blue = {i for i in range(F.q) if F.mul(i, i) in B}
    assert len(red) + len(blue) == (F.q-5)//2
    for A, C in ((red, blue), (blue, red)):
        for t in A - {0}:
            assert F.inv(t) in A or F.mul(c, F.inv(t)) in C
    # Finite absolute points (X,Y,1) off both supporting lines.
    tangents = 0
    for X in range(F.q):
        yy = F.sub(1, F.mul(X, X))
        if yy not in F.root:
            continue
        for Y in F.pair(0, F.root[yy]):
            if not Y or F.mul(s, X) == F.mul(c, Y):
                continue
            tangents += 1
            T = F.add(F.mul(c, X), F.mul(s, Y))
            assert (X in red) + (T in blue) == 1
    assert tangents == F.q - 5
    return c, s, red, blue


def graph(F, data, all_edges=False):
    """Rebuild the deletion set, then count losses along actual polar lines."""
    q = F.q
    c, s, red, blue = data
    mul, add, sub, inv = F.mul, F.add, F.sub, F.inv

    def point(a, b, d):
        u = inv(a or b or d)
        return mul(a, u), mul(b, u), mul(d, u)

    def polar(x):
        a, b, d = x
        if d:
            h, k = mul(a, inv(d)), mul(b, inv(d))
            for t in range(q):
                yield 1, t, add(h, mul(k, t))
            yield 0, 1, k
        elif b:
            k = mul(sub(0, a), inv(b))
            for t in range(q):
                yield 1, k, t
            yield 0, 0, 1
        else:
            for t in range(q):
                yield 0, 1, t
            yield 0, 0, 1

    removed = {(0, 0, 1), (0, 1, 0), point(sub(0, s), c, 0)}
    removed |= {(1, 0, t) for t in range(q) if t not in red}
    removed |= {point(c, s, t) for t in range(q) if t not in blue}
    assert len(removed) == (3*q+11)//2
    losses = Counter(y for x in removed for y in polar(x) if y not in removed)
    points = {(1, i, j) for i in range(q) for j in range(q)}
    points.update((0, 1, i) for i in range(q))
    points.add((0, 0, 1))
    points -= removed
    degrees = {}
    for x in points:
        a, b, d = x
        absolute = add(mul(a, a), mul(b, b)) == mul(d, d)
        degrees[x] = q + 1 - absolute - losses[x]
    assert len(points) == q*q-(q+7)//2-1 and min(degrees.values()) >= q-1
    if all_edges:
        adj = {x: (set(polar(x)) & points) - {x} for x in points}
        for x in points:
            assert len(adj[x]) == degrees[x] and all(x in adj[y] for y in adj[x])
            for y in points:
                if x < y:
                    assert len(adj[x] & adj[y]) <= 1
    return len(points), min(degrees.values()), sum(degrees.values())//2


def constants():
    from fractions import Fraction as Q
    # Arithmetic in Q[sqrt(3)] for the collision table.
    h = Q(1,2)
    params = [(1,0),(2,0),(h,h/2),(h,-h/2),(8,4),(8,-4),(-7,4),(-7,-4)]
    nums = []
    for u,v in params:
        a = (u-1)**2+3*v*v+8*(25+27)
        b = 2*(u-1)*v+8*30
        nums.append(a*a-3*b*b)
    assert nums == [256,1089,Q(250881,256),Q(66561,256),321,161601,185856,1536]
    for z,expected in [(2,-Q(9801,8)),(Q(2,3),-Q(29003,17496))]:
        a = z-h
        for u,v in params[2::2]:
            a *= (z-u)**2-3*v*v
        assert a == expected
        nums.append(a)
    for num in nums:
        n = abs(num.numerator)
        for p in (2,3,5,7,11,13,23,59,83,97,107,241,347,2017):
            while n%p == 0:
                n //= p
        assert n==1
    for p,u,v,a,b in [(73,32,21,1,-1),(97,14,10,-1,1)]:
        assert u*u%p == 2 and v*v%p == 3
        assert pow(u,(p-1)//2,p)==a%p and pow(5+3*v,(p-1)//2,p)==b%p
    print("Collision table, prime exclusions and character witnesses passed.")


def main():
    if not __debug__:
        raise RuntimeError('Assertions are required. Run without -O.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--large', action='store_true', help='also reconstruct graphs at q=769 and 841')
    args = parser.parse_args()
    constants()
    for p,k in [(193,1),(313,1),(769,1),(1129,1),(1297,1),(1873,1),(1993,1),
                (2137,1),(29,2),(53,2),(101,2),(149,2),(173,2)]:
        F = Field(p,k)
        assert p not in (13,23,59,83,97,107,241,347,2017)
        data = verify(F, construction(F))
        q = F.q
        M = q*q-(q+7)//2
        assert M % 2 == 1 and M-1 < (q+1)*(q-1)
        assert len(data[2])==13
        print(f'q={q} |red|={len(data[2])} |blue|={len(data[3])} n={M-q} M={M}')
        if q <= (841 if args.large else 313):
            N, delta, edges = graph(F, data)
            print(f'  graph N={N} min-degree={delta} edges={edges}')
    for p,a,b in [(241,188,25),(2017,1985,1040)]:
        F = Field(p,1)
        config = construction(F)
        _,h,R,D = config
        assert a in R and F.inv(a) not in R
        assert F.mul(h,F.inv(a))==b and b in D
        try:
            verify(F, config)
        except AssertionError:
            print(f'Negative control passed at excluded p={p}.')
        else:
            raise AssertionError('The negative control unexpectedly passed')


if __name__ == '__main__':
    main()
