"""Finite controls for the odd-dimensional slopes 21 and 22. Python 3.10+."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from fractions import Fraction

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def capacities():
    for b,a in [(14,64),(15,74)]:
        h,r=divmod(b*(b-1)-2*a,b)
        assert h>=3
        lower=3+b*(h-3)+r
        upper=comb(b,2)-(b-r)*comb(h,2)-r*comb(h+1,2)
        assert lower>upper
        print("Melchior", b, lower, upper)
    # Necessary inequalities from Section 1. Independent of the ambient d.
    rows=0
    for delta,k,q in product((3,4),range(6,13),range(1,13)):
        if q*(k-1)>k*(12-k): continue
        t=k+q
        m=t+delta-12
        if m<3 or q*(6-m)>10*m-28: continue
        assert t in (12,13)
        for s in range(1,q+1):
            for l in range(s*(11-k)+1):
                u=m+l-6*s
                if u<0 or (s%2==0 and u<3):continue
                rows+=1
                if s==1:
                    if t+l-12>=3:
                        assert 3*q>comb(q,2) or (q==7 and (3*q)%2)
                        continue
                    assert u==0 and delta==4
                    if l<=1: assert t+l==14
                else:
                    cap=10*u-28 if s%2==0 else 12*u
                    assert (2*l-6*s)*(6-u)>cap
    assert rows
    print("large-plane parameter tuples",rows)


def supports():
    possible=[r for r in combinations_with_replacement(range(11),5)
              if sum(r)==32 and sum(i*i for i in r)<=208]
    assert possible==[(5,6,7,7,7),(6,6,6,6,8),(6,6,6,7,7)]
    for r in possible:
        i=r.index(max(r))
        # Allowed multiplicities for each incident group.
        options=[[0]+list(range(max(1,r[i]+r[j]-10),4)) for j in range(5) if i!=j]
        assert all(sum(ts)!=r[i] for ts in product(*options))
    for c,goal in enumerate([21,16,Fraction(28,3),Fraction(10,3)]):
        T=34-c
        def value(x):
            return Fraction((T-x)**2,3)+x*(x-c)-Fraction(13*(T-2*x+c),2)-18*(x-c)
        assert min(value(x) for x in range(c,10+(c==0)))==goal>0
    print("ordinary supports and paired block checked")


def free():
    B=Fraction((21*21-21-1)*22,4*21-6)
    assert B==Fraction(4609,39)<126 and B*41<126*39-61
    cases=0
    for d,expected in [(35,[5274,3933,3432,3801,5040]),(37,[9720,9621])]:
        S=126*d-60
        R=d+2
        H=(22*419*R-78*S)//18
        actual=[]
        for z in range(H//22+1):
            F=min((u-1)*(21-2*u)-3*z for u in range(3,5+z))
            assert F>0
            for W in range(H-22*z+1):
                N=(2*S-400*W//39+21)//22
                gap=(N-R-z)*F-21*(2+z)*W
                assert gap>0
                cases+=1
            actual.append(gap)
        assert actual==expected
    print("updated weighted exclusions",cases)


def construction():
    cubic=[x for x in product((-1,0,1),repeat=3) if any(x)]
    plane=[]
    for j in range(6):
        plane.extend([(1,j),(-j,1),(-1,-j),(j,-1)])
    def count(block):
        e=0
        for x,y in combinations(block,2):
            xy=sum(a*b for a,b in zip(x,y))
            if xy>0:
                assert xy**2<sum(v*v for v in x)*sum(v*v for v in y)
            e+=xy!=0
        return e
    assert count(cubic)==229
    costs=[count(plane[:k]) for k in (22,23,24)]
    assert costs==[210,231,252]
    cases=0
    for d in range(3,102,2):
        for n in range(11*d-7,12*d-9):
            full,extra=divmod(n-(11*d-7),2)
            e=229+full*costs[2]+extra*costs[1]+((d-3)//2-full-extra)*costs[0]
            assert e==21*n-126*d+61
            cases+=1
    print("exact cardinalities in odd dimensions 3 to 101",cases)


def extension():
    assert 3+15*(4-3)>comb(15,2)-15*comb(4,2)
    assert Fraction((22**2-22-1)*23,4*22-6)==Fraction(10603,82)<138
    assert Fraction(10603,82)*41<138*39-71
    for d,expected in [(35,[5952,4485,3944,4384,5776]),(37,[11076,11088])]:
        S=138*d-70
        R=d+2
        H=(10603*R-82*S)//19
        actual=[]
        for z in range(H//23+1):
            U=H-23*z
            F=min((u-1)*(22-2*u)-3*z for u in range(3,5+z))
            N=(2*S-441*U//41+22)//23
            assert F>0
            actual.append((N-R-z)*F-22*(2+z)*U)
        assert actual==expected and min(actual)>0
    assert sum(2*i+j+k!=0 for i,j,k in product((-1,0,1),repeat=3))==22
    for d in range(3,102,2):
        assert 21*(12*d-10)-126*d+61+22==22*(12*d-9)-138*d+71==126*d-127
        for b in range(6*d-3):
            assert 43*b-4*(10*b-30*d+14+(b==6*d-4))<=138*d-71
    print("degree-ten exclusion arithmetic and one extra cardinality passed")


if __name__=="__main__":
    capacities()
    supports()
    free()
    construction()
    extension()
