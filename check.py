"""Finite tests for the patch theorem. Python 3.10+, standard library."""
from itertools import product
from math import isqrt
from random import Random
from fractions import Fraction

# Table 3 of Castro Puertas, using lowercase letters for half-turns.
BLOCKS="XYGCxygcBLbl"
SIZE=dict(zip(BLOCKS,[30,30,37,37]*2+[31]*4))
MARK=dict(zip(BLOCKS,[10,10,12,12]*2+[10]*4))
JOINS=[
 ('X','y',0,0),('X','Y',0,0),('X','C',0,0),('X','B',0,0),
 ('Y','G',0,0),('Y','L',-1,0),('Y','x',0,0),('G','C',0,0),
 ('G','c',0,1),('C','g',0,1),('x','y',0,0),('x','c',0,0),
 ('x','b',0,0),('y','g',0,0),('y','l',1,0),('g','c',0,0),
 ('B','L',0,0),('b','l',0,0)]
def direct(s):
    n=sum(SIZE[k] for k,i,j in s)
    a=sum(MARK[k] for k,i,j in s)
    n+=sum((y,i+u,j+v) in s for k,i,j in s for x,y,u,v in JOINS if x==k)
    return n,a

def audit(s):
    # Deduce run counts from path restrictions. Missing rungs counted pointwise.
    full=set()
    for k,i,j in s:
        if k not in 'Xx':continue
        d=1 if k=='X' else -1
        names='BLY' if d==1 else 'bly'
        b,l,y=names
        if {(b,i,j),(l,i,j),(y,i+d,j)}<=s:
            full|={(b,i,j),(l,i,j)}
    reduced={t for t in s if t[0] in 'XxYyGgCc'}|full
    partner=dict(zip('XYGCxygc','YXCGyxcg'))
    up={'g':('y',0),'c':('x',0),'x':('Y',0),'y':('X',0),
        'X':('C',0),'Y':('G',0),'G':('c',1),'C':('g',1)}
    p=q=t=r=a=b=0
    for k,i,j in reduced-full:
        h,d=up[k]
        t+=(h,i,j+d) not in reduced
        missing=(partner[k],i,j) not in reduced
        if k in 'XYxy':
            p+=1
            a+=missing
            # Orient the horizontal paths from Y to X via the rung, then to next Y.
            r+=missing if k in 'Yy' else (('B' if k=='X' else 'b',i,j) not in full)
        else:
            q+=1
            b+=missing
    z=p+2*t-q
    assert z>=0 and p<=r*t
    n,al=direct(reduced)
    f=69*n-221*al
    assert 2*f==p-120*t-130*r-4*a-69*b-9*z
    assert n==205*f+12376*t+13260*r+442*a+7072*b+884*z
    assert 205*al-64*n==56*t+60*r+2*a+32*b+4*z
    n0,a0=direct(s)
    assert a0-al==10*len(s-reduced) and n0-n<=32*len(s-reduced)

def patch(heights):
    # QQ(PPQQ)^h starts at GC of j=0, followed by gc of j=1.
    s=set()
    for i,h in enumerate(heights):
        for j in range(h+1):
            s.update((k,i,j) for k in 'GC')
            s.update((k,i,j+1) for k in 'gc')
        for j in range(1,h+1):
            s.update((k,i,j) for k in 'xyXY')
            if i:
                s.update((k,i,j) for k in 'bl')
                s.update((k,i-1,j) for k in 'BL')
    return s

def run():
    if not __debug__: raise RuntimeError("Run without -O or -OO")
    for flags in product([0,1],repeat=12):
        audit({(k,0,0) for k,b in zip(BLOCKS,flags) if b})
    rng=Random(1066)
    for _ in range(2000):
        rate=rng.random()
        audit({(k,i,j) for k,i,j in product(BLOCKS,range(4),range(3)) if rng.random()<rate})
    print("All 4096 one-cell subsets and 2000 random 4 x 3 subsets passed")
    candidates=[]
    for t in range(131,6402338//12376+1):
        for r in range(1,(6402338-12376*t-205)//13260+1):
            if t*r>=120*t+130*r+2:
                candidates.append((t,r))
    assert candidates==[(258,242),(259,241)]
    print("Eligible pairs",candidates)
    s=patch([121]*128+[118])
    n,a=direct(s)
    assert (n,a)==(6402338,1998920)
    print("Block count",len(s),"sites",n,"independence",a,"gain",69*n-221*a)
    prev=0
    maxgap=0
    for m in range(1,100001):
        c=min(m,isqrt((15*m-1)//14)+1)
        r=(m+c-1)//c
        n=410*m+152*c-130*r
        al=128*m+48*c-40*r
        d=205*al-64*n
        assert d==112*c+120*r
        assert r<=c and c+r-1<=m<=c*r and n>=410*m
        assert 0<n-prev<=692 and max(d-232,0)**2<=4*112*120*m
        maxgap=max(maxgap,n-prev)
        prev=n
    print("100000 rounded cuts passed, largest observed gap",maxgap)
    # Each free end admits two additional blocks, one link each.
    for heights in ([1],[2,1],[4,3,2],[5,5,4,3,1]):
        s=patch(heights)
        n0,a0=direct(s)
        k=0
        for j in range(1,heights[0]+1):
            t=max(i for i,h in enumerate(heights) if h>=j)
            for block,i in [('L',-1),('B',-1),('B',t),('L',t),
                            ('b',0),('l',0),('l',t+1),('b',t+1)]:
                s.add((block,i,j))
                k+=1
                assert direct(s)==(n0+32*k,a0+10*k)
                audit(s)
        assert k==8*heights[0]
    assert max(205*((6*v+18)//19)-64*v for v in range(32))==206
    for n in range(432,100001):
        c=1 if n<994 else (isqrt(60*n//5740)+1)//2
        m=(1 if n<712 else 2) if n<994 else c
        while n>=994 and 410*(m+1)+152*c-130*((m+c)//c)<=n:
            m+=1
        r=(m+c-1)//c
        u=n-(410*m+152*c-130*r)
        assert c+r-1<=m<=c*r and 0<=u<=409 and u//32<=8*r
        assert (112*c+120*r-120)**2 *5740 < 224**2*15*n
        assert 4*(120+24+206)<7*205
    print("Fixed widths and padding passed through n=100000")
    k=Fraction(6,19)*Fraction(29*15,14**2)
    assert Fraction(6,5)>k and (Fraction(6,5)-k)**2>k*k/2
    print("Padding and induction constants passed")
if __name__=='__main__':run()
