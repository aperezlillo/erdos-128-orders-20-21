"""Finite cross-checks for PROOF.md. All arithmetic is exact. Run without -O."""
from fractions import Fraction as Q
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def scalar_checks():
    # Bound t/u from below, normalize u=1.
    t = 3120
    assert (3*t+5) <= Q('3.02')*(t-4)
    assert Q(11, 3115) < Q('.004')
    assert Q(779, 768)**2 < Q('1.04')
    assert 6*(t-20)-75 > 5*t+3
    assert 7*(20+6) < t
    assert 4*200 + 18 + 200 + 1 < t
    # All expressions compared here are affine on D+s=1.
    for D,s in [(1,0),(0,1)]:
        w = D+s
        total_B = 3*(3*D+Q("4.02")*s)+Q('2.02')*Q(D,2)
        assert total_B <= Q("10.01")*D+Q("12.06")*s
        individual_B = 3*D+Q("4.02")*s+Q('2.01')*Q(D,2)
        assert individual_B <= Q("4.02")
        positive = max(Q('1.5')*w+individual_B,w+individual_B)
        total_b = 2*(total_B+positive)
        assert total_b <= Q("31.06")*D + Q("35.16")*s
        total_a = 2*total_B+3*(2*total_B+3*w)/3115
        assert total_a <= Q("20.06")*D + Q("24.16")*s
        M, K = 198*D+189*s,66*D+9*s
        raw = (2*(Q("31.06")*D+Q("35.16")*s)
               +4*(Q("20.06")*D+Q("24.16")*s)+54*D+21*s)
        assert raw / Q('.996') <= M
        assert 2*(39*D+7*s+D+s)-14*D-7*s == K
        top = max(Q(M+3*K,3),Q(2*(M+2*K),5),Q(M+K,2),Q(2*M,3))
        assert top <= 132*D+126*s
        assert 2*Q("32.16")/Q(".996") <= 65
        assert top - 2*(18*D+7*s) <= 96*D+112*s
        assert Q("1.04")*(Q("5.02")*D+Q("3.02")*s) <= Q("5.221")*D+Q("3.141")*s
        assert Q("1.04")*(Q("11.05")*D+Q("3.02")*s) <= Q("11.492")*D+Q("3.141")*s
        assert (Q("12.221")+5)*D+Q("6.141")*s <= 18*D+7*s
        assert Q("37.492")*D+Q("6.141")*s <= 39*D+7*s
    eta, eta0 = 132+7,125+65+7
    assert eta==139 and eta0<=200
    eta0 = 200
    assert t > 16*eta+4*eta0+2
    assert (t//2)//2 > 2*eta+eta0
    assert 5*eta > eta0+2*eta
    assert t//2>6*eta+2
    a = Q(t-3,3)-1
    assert a>=6*eta
    assert a-Q(7*t,80)-56-1>5*eta
    assert 96+132+4<=238 and 112+126==238
    assert Q(5*eta,3)<=232
    assert 56+66+2+2*eta<=402
    # Square both sides after checking positivity.
    rest=1-Q("32.16")/140-Q(80,7)*(1+Q("32.16"))/t
    assert rest>0 and rest**2 > Q(80,7)**2*(3+Q(405,t))*Q("3.02")/t
    excess_cost=238+140+402+232+3
    assert excess_cost==1015 and a>excess_cost+3
    # A weaker finishing coefficient fails, guarding the narrow margin.
    assert not (a>excess_cost+24)
    print("Scalar comparisons passed. Conservative final margin per u:",a-excess_cost-3)

def completion_checks():
    # Independent grid test of (9),(10), before the coefficient estimates.
    count=0
    for trim in (False,True):
        for D,s in product(range(7),range(1,5)):
            for pT in range(2*D*trim+1):
                for pQ in range(2*D*trim-pT+1):
                    for ell in range(D+1):
                        alpha = 2*D+pT if trim else D-ell
                        beta = D
                        v = Q('1.04')*(D+Q('2.01')*(alpha+beta)+Q('3.02')*s)
                        b0=2*s+2*alpha+5*D+pT+2*pQ+ell+v
                        cost=s+2*D+2*ell+pQ+b0+max(2*pQ+alpha,pT+pQ+beta)
                        assert cost <= (39 if trim else 18)*D+7*s
                        count+=1
    print("Completion grid checks:", count)

def exchange_checks():
    # Pointwise counts for the two ordered comparisons and the adjacent swap.
    # Eight binary variables denote membership on X, Y, Z and outside K.
    # Direct sums across a universe reproduce the cross-count formulas.
    for x,xp,j,dy,n,dz,ey,ez in product((0,1), repeat=8):
        first=(1-x)*xp + j*(1-dy)+(1-dz)*(1-n)+ey*ez
        assert first==xp-x+x*(1-xp)+j-j*dy+1-n-dz+n*dz+ey*ez
        second=x*(1-xp)+(1-j)*(1-dy)+n*(1-dz)+ey*ez
        assert second==x-xp+xp*(1-x)+1-j-dy+j*dy+n-n*dz+ey*ez
    count=0
    for t in range(4,17):
        b=t//2
        for d1,d2 in product(range(t+1),repeat=2):
            for o in range(max(0,d1+d2-t),min(d1,d2)+1):
                # Exhaust the feasible intersection size in a b-set test.
                union=d1+d2-o
                m=max(2*k+min(b-k,union-o)
                      for k in range(max(0,b+o-t),min(o,b)+1))
                assert m==min(2*b,b+o,d1+d2)
                count+=1
    print("Exchange checks:",256,"point patterns and",count,"overlap profiles")

def small_examples():
    # One-core construction. Private points are disjoint across the edges.
    for k,r,want in [(1,5,False),(1,6,True),(2,10,False),(2,11,True)]:
        n=3*k+1
        cores=[sum(1<<j for j in c) for c in combinations(range(n),2*k+1)]
        private=r-2*k-1
        # A minimal empty intersection needs at most 2*k+2 edges.
        minimum=10**9
        for size in range(2,2*k+3):
            for edges in combinations(cores,size):
                common,union=(1<<n)-1,0
                for e in edges:
                    common &= e
                    union |= e
                if not common:
                    minimum=min(minimum,union.bit_count()+size*private)
        assert (minimum>3*r-3)==want
        print("One-core control", (k,r), "minimum empty-intersection span",minimum)
    def ceiling(a,b): return (a+b-1)//b
    # First strict improvement over the 3200 formula.
    for r in range(3,15602):
        new,old=ceiling(3120*r,15601),ceiling(3200*r,16001)
        assert (new<old)==(r==15601)
    print("First strict ceiling comparison at r=15601:",new,"versus",old)

    r=31202
    assert (ceiling(3120*r,15601),ceiling(3200*r,16001))==(6240,6241)

if __name__=="__main__":
    scalar_checks()
    completion_checks()
    exchange_checks()
    small_examples()
