"""Exact verifier for the finite inequality in PROOF.md. Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, lcm
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O or -OO")
B = Q(499,500)
ERR = Q(41,2000)
K = 10
# For n<=63, replace sqrt(2) by rational bounds in the two terms.
for n in range(64):
    upper = (2-Q(1414213,10**6))*n*n/16 + 1+Q(1414214,10**6)
    assert int(upper) <= B*n*n/28 + 6
c=Q(163,200)
assert Q(3136,27)*c**3/B**2 < 64
assert 14*c/B+Q(784,9)*c**3/B**2 < 64
assert Q(1,256)+28*(1+Q(1414214,10**6))/(64**2*Q(513,500)) < ERR
print('Small orders and auxiliary constants passed')

# Values of the 32 basic functions at each of the 1001 sorted types.
atoms=[]
for I in combinations_with_replacement(range(K+1),4):
    Y=[Q(5+2*i,25) for i in I]
    H=sum(x*y for x,y in combinations(Y,2))
    t=[sum(i<=j for i in I) for j in range(K)]
    P=[sum(Y[:t[j]],Q(0))/2+Q(I.count(j)+I.count(j+1),100) for j in range(K)]
    F=[Q(499,513)*int(k==4) for k in t]
    G=[Q(499,5250)*comb(k,2) for k in t]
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
    assert bound<34*B/21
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
print('Maximum bound',max(values),'strictly below',34*B/21)
print('PASS')
