"""Finite arithmetic, small graphs and constructions. See also ortho15.py."""
from fractions import Fraction
from itertools import combinations, product
from math import comb

def max_edges(n):
    adj = [0]*n
    best = 0
    pairs = list(combinations(range(n), 2))
    def add(i, count):
        nonlocal best
        if count + len(pairs) - i <= best:
            return
        best = max(best, count)
        for t in range(i, len(pairs)):
            a,b = pairs[t]
            if any(adj[a] & (1<<j) and adj[j] & adj[b] for j in range(n)):
                continue
            adj[a] |= 1<<b
            adj[b] |= 1<<a
            add(t+1, count+1)
            adj[a] ^= 1<<b
            adj[b] ^= 1<<a
    add(0,0)
    return best

values = [max_edges(i) for i in range(8)]
print("C4-free maxima on 1..7 vertices", values[1:])
B = [0,0,1,3,4,6,8,9]
assert all(a<=b for a,b in zip(values,B))
rows = {}
for deficit in (4,5):
    for k in range(6,13):
        for q in range(1,8):
            t = k+q
            m = t+deficit-12
            if q*(k-1)>k*(12-k) or m<4:
                continue
            for s in range(1,q+1):
                for l in range(5*s+1):
                    u = m+l-6*s
                    if u < 0 or (s%2==0 and u<4):
                        continue
                    if s>=2:
                        assert (2*l-6*s)*(6-u)>10*u-28*(s%2==0)
                        continue
                    if t+l>14 or t+l-12>q-1 or (u==0 and l>1):
                        continue
                    J = comb(k,2)-k//2+q*(k-1)+comb(q,2)-B[q]+q*l+5*max(0,l-1)
                    budget = (65 if deficit==4 else 54)+10*u
                    if J<=budget:
                        assert (k,q,l,u)==(8,3,3,1) and J==budget
                    key = (deficit,u,t,l)
                    rows[key] = min(rows.get(key,1000),J)
for x,J in sorted(rows.items()):
    print("deficit u t l min-J",*x,J)
assert sorted(rows.values())==[55,59,64,66,66,66]

survive=[]
for d in (5,7):
    for c in range(4):
        for x in range(c,11-(c>0)):
            for T in range(10*d-18-c,10*d+1):
                if (T-x)**2+(d-2)*x*(x-c) <= (d-2)*(6*(T-2*x+c)+18*(x-c)):
                    survive.append((d,c,x,T))
assert survive == [(5,2,9,30),(5,3,9,29)]
print("pairs before saturation",survive)
for d in (37,39):
    R=d+2
    goal=150*d-80
    H=(24*505*R-86*goal)//20
    margins=[]
    for z in range(H//24+1):
        U=H-24*z
        V=484*U//43
        N=(2*goal-V+23)//24
        F=min((j-1)*(23-2*j)-3*z for j in range(3,5+z))
        margins.append((N-R-z)*F-23*(2+z)*U)
        assert F>0 and margins[-1]>0
    print("dimension H margins",d,H,margins)
assert 150*41-80-Fraction(24*505*43,86)==10

# Use unnormalized representatives. Nonzero scalar products are precisely
# the exceptional pairs on the sphere after the common-radius normalization.
def cost(S):
    return sum(sum(x*y for x,y in zip(v,w))!=0 for v,w in combinations(S,2))
base=[v for v in product((-1,0,1), repeat=3) if any(v)]
plane=[]
for a in range(2,8):
    b=2*a+1
    for _ in range(4):
        plane.append((a,b))
        a,b=-b,a
assert len(set(plane))==24 and cost(plane)==252
assert len(set(base))==26 and cost(base)==229
for v,inc in zip(((2,1,1),(-2,-1,-1),(2,-1,1)),(22,23,24)):
    before=cost(base)
    base.append(v)
    assert cost(base)==before+inc
    for d in range(3,102,2):
        n=len(base)+12*(d-3)
        e=cost(base)+(d-3)//2*cost(plane)
        assert e==23*n-150*d+80+(n==12*d-7)
print("150 constructions verified for odd d = 3 through 101")

H = (24*505*37-86*(150*35-80))//20
assert H==191
for z in range(H//24+1):
    U=H-z*24
    V=484*U//43
    N=(2*(150*35-80)-V+23)//24
    low=min((u-1)*(23-2*u)-3*z for u in range(3,10))
    assert low==34-3*z>0
    m=(N-37-z)*low-min(42*U+100*z*z,23*(2+z)*U)
    assert m>0
    side=None
    if 4+z>=10:
        side=(N-37-z-23*(4+z))*low-23*(z-4)*U
        assert side>0
    print("d=35 z, N, main and large support margins",z,N,m,side)
print("PASS")
