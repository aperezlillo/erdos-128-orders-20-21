"""Finite arithmetic and combinatorial tests. Python 3.10+ without -O."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, isqrt

def bounds():
    m = 65536
    z = F(534,1000)
    assert (1+F('0.26')**2)/2 < z
    assert 4**4*z**9<1 and 16*z**4>1
    assert (1+F(1,m))*(F(1,900)+F(16,m))<F('0.00137')
    assert 1/(1-F('0.00137'))<F('1.0015')
    assert F('0.25')*F('.26')+F('.0017') < F('.26')**2
    assert (1+F(1,m))/F('.918') < F('1.09')
    assert (1+F(1,m))/F('.802') < F('1.25')
    assert F('1.0015')*(F('1.09')+2*(m+1)/(F('.078')*m)**2)<F('1.098')
    assert F('1.0015')*(F('1.25')+(m+1)/(F('.114')*m))<F('10.1')
    assert F('.098')*F('9.1') < F('.945')**2
    assert (1+F(1,m))*(F('0.1')+1/F('.59'))<F('1.8')
    assert F(2,5)*(1+F(1,m))/8<F('.05001')
    assert 1-F('.945')-F('.05001')>F('.004')
    assert F('.03')-F('.05001')/2>F('.004')
    print("rational margins passed")

def parameters():
    # The first full dyadic band, then boundary values up to 2**256.
    samples=set(range(65536,131073))
    for j in range(17,257):
        for off in (-1,0,1,2):
            samples.add(2**j+off)
    for m in sorted(samples):
        J=(m-1).bit_length()
        B=(9*J+3)//4
        ear=12*J+6
        assert m//5>=2*ear
        q=(m+5*ear-1)//(5*ear)
        p,s=80*m//1000,116*m//1000
        tiny=isqrt(m)//4
        assert 900*q<=m and 2*B*10000<=13*m
        assert q*(2*B+1)<=p<=s and 4*B+2<=ear
        assert (p-q-1)*1000>=78*m and (s-q)*1000>=114*m
        assert (m-tiny-p-2)*1000>=918*m and (m-tiny-p-s-3)*1000>=802*m
        D=m-tiny-p-s-3
        assert 1000*(m-D+2*B+1)<=200*m
        assert 1000*(D-2*B+1)>=800*m
        p0=(3*J+1)//2
        h0=p0//2
        assert (2*p0+2)*100<=26*ear and comb(p0,h0)>=10*m
        assert (m+4)//5-p-s>=2*h0
        short=m//10
        assert (m-tiny-p-s-3-short)*100>=52*m+26*(m-(m+4)//5-short)
        assert 4*m-400>3*m  # greedy closing margin
    print("palette and budget cases",len(samples))

def switches():
    # Three lists with one fixed first step and a chain of two links.
    # A variable is identified by its original slot, not by its final location.
    rows=((0,1),(2,3,4),(5,6))
    first={0,2,5}
    links=[(1,3),(4,6)]
    count=0
    for h in (1,2):
        outcomes=[]
        for omit in combinations(sorted(set(range(7))-first),h):
            for mask in product((0,1),repeat=2):
                v=list(range(7))
                for i,x in enumerate(omit): v[x]=7+i
                for flag,(a,b) in zip(mask,links):
                    if flag: v[a],v[b]=v[b],v[a]
                assert set(v)==set(range(7+h))-set(omit)
                outcomes.append((set(omit),mask,[set(v[x] for x in row) for row in rows]))
        for (u,m1,A),(v,m2,B) in product(outcomes,repeat=2):
            root=0
            if u!=v:
                free=min(u^v)
                assert sum(free in S for S in A+B)==1
                root=next(i for i in range(3) if free in A[i] or free in B[i])
            order=sorted(range(3),key=lambda i:abs(i-root))
            for j,child in enumerate(order[1:],1):
                parent=child+(1 if child<root else -1)
                k=min(parent,child)
                a,b=links[k]
                if not ({a,b}&(u|v)) and m1[k]!=m2[k]:
                    assert {a,b}<=A[child]^B[child]
                    assert parent in order[:j]
                    for later in order[j+1:]:
                        assert {a,b}.isdisjoint(A[later]|B[later])
            count+=1
    print("joint pairs of swap and omission choices",count)

def injections():
    # Noncommuting matching operators of a one-factorisation of K_8.
    # Each acts as a permutation. Compare two sums on every initial state.
    m=7
    match=[tuple(a if x==m else m if x==a else (2*a-x)%m for x in range(m+1)) for a in range(m)]
    def walk(w,x):
        for c in w:
            x=match[c][x]
            x=match[6][x]
        return x
    assert any(walk([a,b],x)!=walk([b,a],x) for a,b,x in product(range(6),range(6),range(8)))
    tested=0
    for k in range(1,6):
        for x in range(m+1):
            direct=[0]*(m+1)
            rec=[0]*(m+1)
            for w in permutations(range(6),k): direct[walk(w,x)]+=1
            for tail in permutations(range(6),k-1):
                for a in range(6): rec[walk((a,)+tail,x)]+=1
                for a in tail: rec[walk((a,)+tail,x)]-=1
            assert rec==direct
            if k>1: assert sum(direct)<6**k  # independent sampling is wrong
            tested+=1
    print("injective sums with interleaved noncommuting steps",tested)

if __name__=="__main__":
    if not __debug__: raise SystemExit("Assertions required")
    bounds()
    parameters()
    switches()
    injections()
