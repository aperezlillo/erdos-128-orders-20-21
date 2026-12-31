"""Finite exact checks for the one-spare-colour argument, Python 3.10+."""
from itertools import product, permutations
from math import comb, factorial, prod
from fractions import Fraction as F
from collections import Counter

if not __debug__:
    raise SystemExit("Require assertions. Run without -O.")


def scalar_checks():
    cases = 0
    for ell in range(2, 201):
        for p in range(1, ell):
            x = F(p, ell)
            ratio = (ell+p-1)*(1-x)*x**(ell-2)
            assert ratio < 1 or (ell,p,ratio) == (2,1,1)
            cases += 1
    print("extremal scalar ratios", cases)

    cases = ties = 0
    for m in range(5, 10):
        for z in product(range(-2,3), repeat=m-1):
            last = -sum(z)
            if abs(last)>2:
                continue
            z += (last,)
            E = sum(prod(z[:i]+z[i+1:]) for i in range(m))
            Q = sum(x*x for x in z)
            assert abs(E)*(m-1) <= Q*2**(m-3)
            if Q and abs(E)*(m-1)==Q*2**(m-3):
                assert m%2 == 1 and z.count(0)==1 and set(z)=={-2,0,2}
                assert (E<0) == (m%4==3)
                ties += 1
            cases += 1
    print("centred scalar lists on half-integer grid",cases,"nonzero ties",ties)


def exact_rho(m,s):
    return prod(min(1,F(s,m-j)) for j in range(1,(m-1)//2))


def attenuation():
    tested = 0
    # Squared operators are diagonal projections onto subsets of two axes.
    # Count prefixes by binomial ratios. The traces have no cross terms.
    for m in range(5,13):
        h = (m-1)//2
        for a,b in product(range(m+1),repeat=2):
            s = max(a,b)
            Q = a+b
            second = F(comb(a,h)+comb(b,h),comb(m,h))
            assert second <= F(Q,m)*exact_rho(m,s)
            tested += 1
    print("low block projection populations",tested)


def equality_product():
    tested = 0
    for m in (5,7,9):
        z = (0,)+(1,)*(m//2)+(-1,)*(m//2)
        for w in set(permutations(z)):
            if w[0]==0:
                continue
            assert sum(a*b for a,b in zip(w,z))%2 == 1
            tested += 1
    print("distinct zero mode products",tested)


def repaired(m,t):
    q = m//2
    assert t%2==0 and q%2==1 and m==2*q
    n = m*t+1
    def colour(i,j):
        if i>j:
            i,j=j,i
        x,a = divmod(i,t)
        if j==n-1:
            return (2*x+q*(a<t//2))%m
        y,b = divmod(j,t)
        if y-x==q and a==b and a<t//2:
            return 2*x
        return (x+y)%m
    for i in range(n):
        degrees = Counter(colour(i,j) for j in range(n) if j!=i)
        assert [degrees[c] for c in range(m)]==[t]*m
    # Test the ideal operators' identities using all possible translations.
    for x,a,b in product(range(m), repeat=3):
        assert (a-(b-x))%m == (x+a-b)%m
    for a,b in product(range(m), repeat=2):
        ab = [((x+b)%m+a)%m for x in range(m)]
        ba = [((x+a)%m+b)%m for x in range(m)]
        assert ab==ba
    assert (0-(1-0))%m != (1-(0-0))%m
    return n


def reflections():
    cases=vertices=0
    for m in range(6,43,4):
        for t in (2,4,8,12):
            vertices += repaired(m,t)
            cases += 1
    print("balanced repaired colourings",cases,"vertices",vertices)
    for m in (6,10):
        count=0
        for order in permutations(range(m),m-1):
            shift=0
            for j in order:
                shift = j-shift
            # Odd word acts by x -> shift-x, with 0 or 2 fixed classes.
            count+=2*(shift%2==0)
        assert count==factorial(m)
        print("average ideal reflection trace",m,count//factorial(m))


if __name__=="__main__":
    scalar_checks()
    attenuation()
    equality_product()
    reflections()
