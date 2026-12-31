"""Finite exact checks for #1085. Directions stand for unit-normalized vectors."""
from itertools import combinations
from math import comb
from fractions import Fraction


def matched_pairs(vertices):
    """Enumerate all matchings, including the empty matching."""
    if not vertices:
        yield frozenset()
        return
    x,*rest=vertices
    yield from matched_pairs(rest)
    for i,y in enumerate(rest):
        for partial in matched_pairs(rest[:i]+rest[i+1:]):
            yield partial|{tuple(sorted((x,y)))}


def check_cycles():
    total=0
    for r in range(3,14,2):
        near={tuple(sorted((i,(i+1)%r))) for i in range(r)}
        for matched in matched_pairs(list(range(r))):
            total+=1
            if matched & near:
                continue  # excluded by the paired-plane argument
            forced=[(i,(i+1)%r) for i in range(r)
                    if tuple(sorted((i,(i+2)%r))) not in matched]
            assert len(forced)>r//2
            assert len(set(v for edge in forced for v in edge))<2*len(forced)
    print("matchings tested on odd cycles 3..13",total)


def examples(d):
    # Sparse integer vectors, exact dot products. Independent positive
    # normalization preserves the zero test for all pairs.
    base=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(1,1,1)]
    V=[{i:s*y for i,y in enumerate(line) if y} for line in base for s in (1,-1)]
    extra=[{1:1,2:-1},{0:-1,1:1,2:1}]
    for i in range(3,d,2):
        for h in range(4):
            orbit=[{i:a,i+1:b} for a,b in [(1,h),(-h,1),(-1,-h),(h,-1)]]
            if h<3:
                V.extend(orbit)
            else:
                extra.extend(orbit[:2])
    return V,extra


def exceptional(x,y):
    # A proportional pair in the same orientation would be repeated.
    xy=sum(t*y.get(i,0) for i,t in x.items())
    if xy>0:
        assert xy**2<sum(t*t for t in x.values())*sum(t*t for t in y.values())
    return int(xy!=0)


def test_points():
    cnt=0
    further=0
    for d in range(3,102,2):
        V,extra=examples(d)
        assert len(V)==6*d-2 and len(V)+len(extra)==7*d-3
        e=sum(exceptional(x,y) for x,y in combinations(V[1:],2))
        assert e==27*d-16
        cnt+=1
        e+=sum(exceptional(V[0],x) for x in V[1:])
        assert e==12*len(V)-45*d+19
        cnt+=1
        for y in extra:
            e+=sum(exceptional(x,y) for x in V)
            V.append(y)
            assert e==12*len(V)-45*d+19
            cnt+=1
        for y in extra:
            z={i:-v for i,v in y.items()}
            e+=sum(exceptional(x,z) for x in V)
            V.append(z)
            assert e==13*len(V)-52*d+22
            cnt+=1
        assert len(V)==8*d-4
        last=[{0:-1,1:1,2:-1},{1:1,2:1}]
        for i in range(3,d,2):
            last.extend([{i:1,i+1:4},{i:-4,i+1:1}])
        assert len(last)==d-1
        for sign,slope,c,z in [(1,16,76,34),(-1,17,85,39)]:
            for y in last:
                point={i:sign*v for i,v in y.items()}
                cost=sum(exceptional(x,point) for x in V)
                assert cost==slope
                V.append(point)
                e+=cost
                assert e==slope*len(V)-c*d+z
                cnt+=1
        assert len(V)==10*d-6
        for s in (1,-1):
            v={0:s,1:s,2:-s}
            cost=sum(exceptional(x,v) for x in V)
            assert cost==(18 if s==1 else 19)
            V.append(v)
            e+=cost
            assert e==85*d-(45 if s==1 else 26)
            cnt+=1
        assert e==20*len(V)-115*d+54
        for i in range(3,d,2):
            for v in [{i:1,i+1:5},{i:-5,i+1:1}]:
                e+=sum(exceptional(x,v) for x in V)
                V.append(v)
                assert e==20*len(V)-115*d+54
                cnt+=1
        assert len(V)==11*d-7
        for i in range(3,d,2):
            for v in [{i:-1,i+1:-5},{i:5,i+1:-1}]:
                e+=sum(exceptional(x,v) for x in V)
                V.append(v)
                assert e==21*len(V)-126*d+61
                further+=1
        assert len(V)==12*d-10
    print("further points in the two-pair interval",further)
    print("exact spherical constructions in odd dimensions 3..101",cnt)


def check_constants():
    B=Fraction((12**2-12-1)*13,4*12-6)
    assert B==Fraction(1703,42) and B<45
    assert 25*B<45*23-19 and 23*B>=45*21-19
    assert 45-2*12+1==22 and 76-3*27==-5
    C=Fraction((13**2-13-1)*14,4*13-6)
    assert C==Fraction(1085,23) and C<52
    assert 27*C<52*25-22 and 25*C>=52*23-22
    assert 4*6>23 and 4*7>25
    for d in range(3,102,2):
        for b in range(3*d+1):
            a=6*d+5 if b==3*d else 4*b-6*d+(3 if b==3*d-1 else 2)
            assert 23*b-4*a<=45*d-19
            assert a>=6*b-12*d+5
        for b in range(4*d+1):
            a=6*b-12*d+5
            if a<=3*b:
                assert b<=4*d-2 and 25*b-4*a<=52*d-22
        assert 12*(7*d-3)-45*d+19==13*(7*d-3)-52*d+22
        assert 12*(6*d-3)-45*d+19==27*d-17
        assert 9*(6*d-4)-27*d+10==27*d-26
        for b in range(5*d+1):
            bound=max(6*b-12*d+5,8*b-20*d+9)
            assert 31*b-4*bound<=76*d-34
            if bound<=4*b:
                assert b<=5*d-3 and 33*b-4*bound<=85*d-39
    for slope,c,z,ratio in [(16,76,34,Fraction(4063,58)),(17,85,39,Fraction(2439,31))]:
        assert ratio==Fraction((slope**2-slope-1)*(slope+1),4*slope-6)
        assert ratio<c and 33*ratio<31*c-z+(slope==17)
    for j in range(5):
        assert 6+j+comb(4-j,2)>=9
    for p in range(6,9):
        assert (p+1)//(p-4)==(3 if p==6 else 2)
        assert (9-p)*(p-1)>p*(8-p)
    for u in [4,5]:
        assert 2*u//(u-1)==2
    for slope,c,z,ratio,d0 in [(18,95,45,Fraction(5795,66),31),
                              (19,105,50,Fraction(682,7),33),
                              (20,115,54,Fraction(7959,74),37)]:
        assert ratio==Fraction((slope**2-slope-1)*(slope+1),4*slope-6)
        assert ratio<c and (d0+2)*ratio<d0*c-z
    for d in range(3,102,2):
        for b in range(7*d+1):
            a=max(8*b-20*d+9,10*b-30*d+14)
            if a<=4*b:
                assert b<=5*d-3 and 35*b-4*a<=95*d-45
            if a<=5*b:
                assert b<=6*d-3 and 41*b-4*a<=126*d-59
            assert 37*b-4*a<=105*d-50 and 39*b-4*a<=115*d-54
        assert 8*(5*d-4)-20*d+9>20*d+3-3*9
    assert Fraction((21**2-21-1)*22,4*21-6)==Fraction(4609,39)<126
    assert Fraction(4609,39)*41<126*39-59
    for j in range(6):
        assert 10+j+comb(5-j,2)>=14
    for p in (14,15,16):
        assert 6*p>comb(p,2)-2*p
        for k in range(4,p+1):
            lo=22-p if k==4 else 5*k-p-1
            if lo<=k*(16-p):
                assert p==14 and k in (4,5) and lo==2*k
    print("slope and boundary arithmetic OK")


def thresholds():
    # Exhaust every candidate nonnegative integer W and support excess z
    # allowed by (4). Reconstruct the displayed margins separately.
    table=[
        (12,45,19,21,26,[684,97,None]),
        (13,52,22,23,20,[1356,1026]),
        (16,76,34,27,55,[1920,1423,1414,292]),
        (16,76,34,29,2,[4416]),
        (17,85,39,29,53,[2928,2433,2508]),
        (18,95,45,29,47,[3900,3549,3834]),
        (19,105,50,31,40,[5500,5254,5720]),
        (20,115,54,33,97,[3876,2590,2068,2357,3432]),
        (20,115,54,35,32,[7876,7740]),
        (21,126,59,35,89,[5802,4608,4284,4830,6264]),
        (21,126,59,37,21,[10218])]
    count=0
    for L,C,A,d,H,margins in table:
        R=d+2
        S=C*d-A+1
        assert H==((L+1)*(L*L-L-1)*R-(4*L-6)*S)//(L-3)
        assert len(margins)==1+H//(L+1)
        for z,margin in enumerate(margins):
            U=H-z*(L+1)
            for W in range(U+1):
                count+=1
                V=(L-1)**2*W//(2*L-3)
                N=(2*S-V+L)//(L+1)
                if margin is None:
                    assert W==V==0 and (2*L-3)*N+(L-3)*z>(L**2-L-1)*R
                    continue
                F=min((u-1)*(L-2*u)-3*z for u in range(3,5+z))
                gap=(N-R-z)*F-L*(2+z)*W
                assert F>0 and gap>=margin>0
                if U==W:
                    assert gap==margin
    assert (13*131*23-42*926)//9==30
    assert 121*30//21==172<2*926-13*123==253
    print("weighted basis candidates excluded",count)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    check_constants()
    thresholds()
    check_cycles()
    test_points()
