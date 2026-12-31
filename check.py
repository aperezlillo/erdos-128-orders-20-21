"""Finite controls for the packing and weighted obstruction. Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

def occupancy():
    u, e = F(1,10**5), F(1,10**7)
    cs = 2/F("0.5399")+F("0.0003")
    r = 26*(1+u)/(3100*(1-u)*(1-e))+(cs+u)*(1+u)*(1+e)/((1-u)**2*(1-e)**2)
    assert r < F("3.7133") < F(26,7)
    assert F("6.997")/F("19.0001") > F("0.368")
    assert F("6.999") < F("6.9999")
    # Taylor bound for 1/e
    from math import factorial
    assert 1/sum(F(1,factorial(i)) for i in range(9)) < F("0.368")
    print("occupancy: exact inequalities OK, weight fraction >", float(((26/F("3.7133"))-7)/19))

def toy_product():
    # Conditional on 6 | n. Slopes 2,3 have distinct roots away from 6.
    ps = (5,7,11,13)
    forms = (2,3)
    # A finite analogue of the Fourier modes, all real and rational.
    vals = {(i,p):F(i+p,2*p) for i in forms for p in ps}
    def mode(n):
        return prod(1-vals[i,p] for i in forms for p in ps if (n*i+1)%p==0)
    mean = sum(mode(6*n)**4 for n in range(prod(ps))) / prod(ps)
    predicted = prod(1-F(2,p)+sum((1-vals[i,p])**4/p for i in forms) for p in ps)
    assert mean == predicted
    assert mean != prod(1-F(1,p)+(1-vals[i,p])**4/p for i in forms for p in ps)
    print("residue model: fourth moment agrees for",prod(ps),"residues, independent-form control rejected")

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def toy_pairs(M):
    # Template points 2 and 3. Restrict to a top subinterval so p > M/5.
    pairs = []
    for n in range(1,M//6+1):
        p,q=3*n+1,2*n+1
        z=2*p
        if M<5*q and z+1<=M and prime(p) and prime(q):
            assert z+1==3*q and 1000*z>=368*M
            pairs.append((z,p,q))
    used=set()
    keep=[]
    for z,p,q in pairs:
        if p in used or q in used:
            continue
        used.update((p,q))
        keep.append((z,p,q))
    assert 4*len(keep)>=len(pairs)>len(keep)>0
    assert len({z+i for z,_,_ in keep for i in range(2)})==2*len(keep)
    print("toy pairs: M =",M,"candidates",len(pairs),"retained",len(keep))
    return keep

def test(M=100000):
    pairs=toy_pairs(M)
    # Local non-cancellation for all supports on possible multiples,
    # including maximal integer weights.
    assert 4*12*isqrt(M)< M//5
    for _,p,q in pairs:
        for mark in (p,q):
            for ws in product((0,1,isqrt(M)),repeat=M//mark):
                if any(ws):
                    reduced=sum(F(w,(i+1)*mark) for i,w in enumerate(ws))
                    assert reduced.denominator%mark==0
    # Test the injection, including both extremes. Only the two ends of the
    # ambient interval and the unremoved sites of the sample are present.
    sample=pairs[:5]
    assert len(sample)==5
    bottom=368*M//1000
    sites=[z+i for z,_,_ in sample for i in (0,1)]
    assert bottom not in sites and M not in sites
    moduli={p for _,p,q in sample}|{q for _,p,q in sample}
    hist=set()
    for bits in product((0,1),repeat=len(sites)):
        A={bottom,M}|{a for a,f in zip(sites,bits) if f}
        holes=sum(z not in A and z+1 not in A for z,_,_ in sample)
        Q=sum(F(1,a) for a in A).denominator
        charged=sum(Q%p==0 for p in moduli)
        assert charged+holes>=len(sample)
        assert holes<=sum((b-a-1)//2 for a,b in zip(sorted(A),sorted(A)[1:]))
        hist.add((holes,charged))
    assert {(5,0),(0,5),(0,10)}<=hist
    print("witness charge pairs:",len(hist),"including (5,0), (0,5) and (0,10)")
    # Removing a weight restriction can indeed cancel a mark.
    _,p,_=pairs[0]
    assert F(p,2*p).denominator%p!=0
    print("local and global tradeoffs OK on",2**len(sites),"patterns, unrestricted-weight control rejected")

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    occupancy()
    toy_product()
    test()
