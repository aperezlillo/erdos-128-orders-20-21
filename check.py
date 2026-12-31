"""Finite diagnostics for the path and rounding arguments. Python 3.10+."""
from itertools import product
from fractions import Fraction as Q
from collections import Counter
if not __debug__:
    raise RuntimeError("Run without -O")


def lengths(A, B, x, y):
    return min(x+y+1, A+B-1-x-y), min(A-x+y, B-y+x)


def route(A, B, w, r):
    # Compute marginals directly, using symmetry for the terminal fan.
    cells = {}
    for l in range(r, w):
        for i in range(l):
            x, y = i, l-1-i
            cells[x,y] = cells[A-1-x, B-1-y] = Q(r, l)
    x = y = 0
    while True:
        for i in range(w):
            cells[x+i, y+w-1-i] = Q(r,w)
        if x == A-w and y == B-w:
            break
        if x < A-w and (x <= y or y == B-w):
            x += 1
        else:
            y += 1
    mass = Counter()
    for (x,y), u in cells.items():
        mass[x+y] += u
        assert 0 <= x < A and 0 <= y < B and abs(x-y) <= w+abs(A-B)
        L, M = lengths(A, B, x, y)
        assert L+M >= min(A,B)+1 and u == Q(r,min(L,w))
    assert mass == {i:r for i in range(r-1,A+B-r)}
    return cells


def layer_test(A,B,bits):
    heights = {}
    holes = {}
    for x,y in product(range(A),range(B)):
        v = not (bits >> (x*B+y) & 1)
        h = min(heights.get((x-1,y),A+B), heights.get((x,y-1),A+B)) if x+y else 0
        heights[x,y] = h+v
        if v:
            holes[x,y] = h+1
    p = heights[A-1,B-1]+1
    # Every path meets every required layer. Use a second reachability DP.
    for j in range(1,p):
        reach = set()
        for x,y in product(range(A),range(B)):
            if holes.get((x,y)) == j:
                assert x+y+1 >= j and A+B-1-x-y >= p-j
            elif not x+y or (x-1,y) in reach or (x,y-1) in reach:
                reach.add((x,y))
        assert (A-1,B-1) not in reach
    return p


def check():
    count = 0
    for A in range(1,5):
        for B in range(1,5):
            for bits in range(1 << (A*B)):
                p = layer_test(A,B,bits)
                rev = sum((bits >> (x*B+y) & 1) << (x*B+B-1-y)
                          for x,y in product(range(A),range(B)))
                q = layer_test(A,B,rev)
                R,S = p//2,q//2
                if 2*(R+S)+abs(A-B) <= min(A,B):
                    assert A*B-bits.bit_count() >= p*p//4 + q*q//4
                count += 1
    print("binary arrays, both orientations",count)
    for l in range(1,151):
        dist = Counter()
        for i in range(l):
            dist[i+1] += Q(i+1,l*(l+1))
            dist[i] += Q(l-i,l*(l+1))
        assert all(dist[i] == Q(1,l+1) for i in range(l+1))
    print("uniform expansion transitions",150)
    count = 0
    for A,B in product(range(4,17), repeat=2):
        paths = {i:route(A,B,2*i,i) for i in range(1,min(A,B)//2+1)}
        for R,S in product(paths,repeat=2):
            if 2*(R+S)+abs(A-B) <= min(A,B):
                for (x,y),v in paths[R].items():
                    assert v+paths[S].get((x,B-1-y),0) <= 1
                count += 1
    print("compatible pairs of routings",count)
    count = 0
    for R in range(1,26):
        for a in range(4*R+1,4*R+4):
            path = route(a,a,2*R+1,R)
            # Earlier starts supply mass one on their starting and ending diagonals.
            for i,j in product(range(a),repeat=2):
                if lengths(a,a,i,j)[0]<R:
                    path[i,j] = Q(1)
            saturated = set()
            for x,y in product(range(a),repeat=2):
                v = path.get((x,y),0)+path.get((x,a-1-y),0)
                assert v <= 1
                if v==1:
                    saturated.add((x,y))
            assert saturated == {(x,y) for x,y in product(range(a), repeat=2)
                                  if min(lengths(a,a,x,y))<=R}
            assert len(saturated)==2*R*(R+1)
            count += 1
    print("square saturation checks",count)
    cases = []
    for n in range(280,308):
        k = n//7
        for a,b,c,d in product(range(k-2,k+4), repeat=4):
            for e in range(3*n//14-2,3*n//14+4):
                f = n-a-b-c-d-e
                M = sum(i*j-(i+j-e)**2//4-(i+j-f)**2//4 for i,j in [(a,b),(c,d)])
                odd = sum((i+j-h)%2 for i,j in [(a,b),(c,d)] for h in (e,f))
                assert 56*M == (2*n*n + 14*odd - (7*(a+b+c+d)-4*n)**2
                                - 7*(a+b-c-d)**2 - 14*((a-b)**2+(c-d)**2+(e-f)**2))
                if M > (n*n+14)//28:
                    assert a==b==c==d and e==f and e%2 and a>=4*((2*a-e)//2)+1
                    cases.append(n%28)
    assert cases==[6,14,22]
    print("exceptional residues in the finite scan",cases)


if __name__ == "__main__":
    check()
