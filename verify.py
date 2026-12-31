"""Exact verifier for the finite inequality in PROOF.md. Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, lcm
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O or -OO")

ERR = Q(3,500)
K = 6
assert Q(4,175)*249**2 + 6 <= Q(249**2,48)+132
assert Q(1,4*250)+Q(6*175,4*250**2) < ERR
assert 768*Q(11,16)**3 < 250
assert Q(9,100)*Q(91,100)/4 < Q(1,48)
assert Q(76,100)**2/28 < Q(1,48)
assert Q(2,3)*Q(91,100)+Q(24,300) < Q(11,16)

# Arithmetic of the single-chain exception.
for x in [Q(1,13),Q(1,10)]:
    assert x*x+(1-4*x)**2/36 <= Q(1,50)
for x in [Q(1,13),Q(1,12)]:
    assert x*x+(1-2*x-Q(21,100))**2/28 < Q(1,48)
for lo,hi,a in [(Q(1,13),Q(2,25),Q(185,1000)), (Q(2,25),Q(1,12),Q(22,125))]:
    assert a/2-lo < Q(86,100)*(a-Q(1,6))
    assert 1-2*a-4*hi-Q(21,100)>0
    for x in [lo,hi]:
        assert x*x+Q(293,500)*((1-a)/4-x)*(a+Q(21,100))/2<Q(1,48)
print("Auxiliary constants passed")

atoms=[]
for I in combinations_with_replacement(range(K+1),5):
    Y=[Q(8+7*i,50) for i in I]
    H=sum(x*y for x,y in combinations(Y,2))
    t=[sum(i<=j for i in I) for j in range(K)]
    P=[sum(Y[:t[j]],Q(0))/2+Q(7*(I.count(j)+I.count(j+1)),400) for j in range(K)]
    F=[Q(175,192)*int(k==5) for k in t]
    G=[Q(5,96)*comb(k,2) for k in t]
    atoms.append([H,sum(Y)]+P+F+G)
den=lcm(*(q.denominator for row in atoms for q in row))
atoms=[[int(x*den) for x in row] for row in atoms]

def leaf(node,L,U):
    # Multipliers for -P, F-(L+U)P, G-(L+U)P, F, G, -1. Last is free.
    w=[Q(0)]*(5*K+2)
    for k,v in node.items():
        assert type(v) is int and str(int(k))==k and 0<=int(k)<len(w)
        w[int(k)]=Q(v,10**8)
    assert min(w[:-1])>=0
    z,d=w[-2:]
    A=[Q(-1),d]+[Q(0)]*(3*K)
    bound=2*d-z
    for j,(l,u) in enumerate(zip(L,U)):
        a,b,c,f,g=(w[i*K+j] for i in range(5))
        A[2+j]=-a-(b+c)*(l+u)
        A[2+K+j]=b+f
        A[2+2*K+j]=c+g
        bound+=-a*l-(b+c)*l*u+(f+g)*u*u+(b+f)*ERR
    # Increase the free multiplier by a tiny rational amount
    # to compensate for round-off in candidate multipliers.
    A[1]+=Q(1,10**6)
    bound+=Q(2,10**6)
    scale=lcm(*(x.denominator for x in A+[z]))
    nz=[(i,int(x*scale)) for i,x in enumerate(A) if x]
    threshold=int(z*scale)*den
    for row in atoms:
        assert sum(k*row[i] for i,k in nz)>=threshold
    assert bound<Q(545,288)
    return bound

def visit(L,U):
    v=next(nodes)
    assert all(0<=l<=u<=1 for l,u in zip(L,U))
    if type(v) is dict:
        values.append(leaf(v,L,U))
        return
    assert type(v) is int and 0<=v<K
    mid=(L[v]+U[v])/2
    visit(L[:v]+[max(x,mid) for x in L[v:]],U)
    visit(L,[min(x,mid) for x in U[:v+1]]+U[v+1:])

nodes=iter(json.loads(Path(__file__).with_name('certificate.json').read_text()))
values=[]
visit([Q(0)]*K,[Q(1)]*K)
assert not list(nodes)
print('Types',len(atoms),'leaves',len(values),'comparisons',len(atoms)*len(values))
print('Maximum bound',max(values),'strictly below',Q(545,288))
print('PASS')
