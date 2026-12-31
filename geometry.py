"""Rebuild Castro Puertas Tables 1-4 and test their inputs to the patch theorem.
The point coordinates, port descriptions and independent marks are his data.
Local arithmetic uses x + Iy where I^2 = -3 and x,y in Q(sqrt(33),sqrt(321)).
"""
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from itertools import combinations
from check import BLOCKS,JOINS,MARK,SIZE
D=2808
basis=[1,33,321,33*321]
scale=[1,33,321,33*321,-3,-99,-963,-3*33*321]
class Z(tuple):
    def __new__(cls,t):
        if isinstance(t,int):t=[t]+[0]*7
        return super().__new__(cls,t)
    def __add__(a,b):return Z(x+y for x,y in zip(a,Z(b)))
    __radd__=__add__
    def __neg__(a):return Z(-x for x in a)
    def __sub__(a,b):return a+-Z(b)
    def __rsub__(a,b):return Z(b)+-a
    def __mul__(a,b):
        r=[0]*8
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(Z(b)):
                    if y:r[i^j]+=x*y*scale[i&j]
        return Z(r)
    __rmul__=__mul__
    def __truediv__(a,b):return Z(Fraction(x,b) for x in a)
    def conj(a):return Z(a[:4]+tuple(-x for x in a[4:]))
    def integer(a):
        u=tuple(int(x*D) for x in a)
        assert all(x*D==y for x,y in zip(a,u))
        return u
R,S,I=[Z([int(i==j) for i in range(8)]) for j in (1,2,4)]
W=(1+I)/2
def c(x,y):return x+W*y
def chain(a,b):
    v=(b-a)*(57-I*S)/78
    T=[a,a+(3-I)*v/6,a+v,b]
    return T+[(x+y)/2+s*I*(y-x)/6 for x,y in zip(T,T[1:]) for s in [1,-1]]
def block(q,rs,d,F):
    p=[c(x,q+j)for j,(lo,hi) in enumerate(rs)for x in range(lo,hi+1)]+d
    return p,[(c(a,b),c(x,y),s) for a,b,x,y,s in F]
g=chain(c(-3,3),Z(-4))
G=block(-2,[(-1,2),(-2,2),(-3,2),(-2,2),(-2,1),(-2,0)],g,[(-3,-1,-1,-2,1),(3,-2,2,0,1),(2,2,0,3,1)])
C=block(-2,[(-1,1),(-2,3),(-3,2),(-2,2),(-2,1),(-2,0)],g,[(-3,-1,-1,-2,1),(2,-2,3,-1,1),(2,2,0,3,1)])
B=block(-4,[(0,2),(-1,2),(-1,2),(-1,2),(-1,1),(-2,-1),(-2,-2)],chain(c(-3,2),c(-2,-2)),[(0,1,-2,2,1),(1,-5,2,-4,1)])
L=block(-6,[(2,4),(1,4),(1,4),(1,4),(1,3),(0,2)],[c(0,-4)+(W*w).conj() for w in chain(Z(0),c(-1,-3))],[(0,0,2,-1,-1),(3,-7,4,-6,1)])
X=block(-7,[(3,5),(2,5),(1,5),(0,5),(0,4),(0,3),(0,2)],[],[(0,0,2,-1,-1),(-1,-3,0,-2,-1),(5,-8,3,-7,-1),(6,-6,5,-4,1)])
Y=block(-6,[(3,6),(0,5),(-1,4),(-1,4),(-1,3),(0,2)],[],[(0,0,2,-1,-1),(-2,-3,-1,-2,-1),(2,-6,0,-5,-1),(5,-4,6,-6,-1)])
def move(A,f,e=1):
    return [f(x) for x in A[0]],[(f(h),f(k),s*e) for h,k,s in A[1]]
def attach(A,i,B,j):
    h,l,s=A[1][i]
    H,K,r=B[1][j]
    e=-s*r
    J=lambda p:p if e==1 else p.conj()
    a=(l-h)*(15-s*I*R)*J(K-H).conj()/54
    assert a*a.conj()==Z(1)
    return move(B,lambda p:h+a*J(p-H),e)
def build():
    A={'X':X}
    A['Y']=attach(X,1,Y,3)
    A['G']=attach(A['Y'],0,G,0)
    A['C']=attach(A['G'],1,C,1)
    mid=(A['Y'][1][2][0]+X[1][0][0])/2
    A={k:move(b,lambda x:x-mid) for k,b in A.items()}
    A['B']=attach(A['X'],3,B,1)
    A['L']=attach(A['B'],0,L,1)
    A.update({k.lower():move(b,lambda x:-x) for k,b in A.items()})
    return A
U=(621+33*R+I*(-15+R))/36
V=(-81+7*R+I*(-131-7*R))/12
portrows=[(0,2),(1,3),(2,0),(3,1),(0,0),(1,0),(2,0),(1,1),(2,2),(2,2),
          (1,3),(2,0),(3,1),(0,0),(1,0),(1,1),(0,1),(0,1)]
M={'X':[0,2,8,11,12,15,19,22,25,27], 'Y':[0,3,5,8,10,18,21,22,25,27],
   'G':[1,4,8,12,15,18,21,26,27,28,29,30], 'C':[2,4,7,9,12,15,18,21,26,27,28,29],
   'g':[1,3,4,12,14,15,21,23,27,28,29,30], 'c':[1,3,6,11,14,17,23,25,27,28,29,30],
   'B':[0,2,9,11,17,19,21,22,23,24], 'L':[0,2,9,11,14,16,18,21,22,23]}
def sq(a):
    x,y,z,t=a
    return (x*x+33*y*y+321*z*z+10593*t*t,2*(x*y+321*z*t),2*(x*z+33*y*t),2*(x*t+y*z))
def gap(a):
    b=sq(a[:4]);d=sq(a[4:])
    return (b[0]+3*d[0]-D*D,)+(tuple(x+3*y for x,y in zip(b[1:],d[1:])))
def sign(a):
    if not any(a):return 0
    k=10**14
    while True:
        t=sum(x*isqrt(k*k*b) for x,b in zip(a,basis))
        if abs(t)>sum(map(abs,a)):return 1 if t>0 else -1
        k*=k
def alpha(A):
    p,ports=A
    pts=[x.integer() for x in p+[h for h,k,s in ports]]
    n=len(pts)
    masks=[1<<i for i in range(n)]
    def edge(i,j):
        masks[i]|=1<<j
        masks[j]|=1<<i
    for i,j in combinations(range(n),2):
        if not any(gap(tuple(x-y for x,y in zip(pts[i],pts[j])))):edge(i,j)
    for i,(h,k,s) in enumerate(ports):edge(i+len(p),p.index(k))
    @lru_cache(None)
    def solve(m):
        if not m:return 0
        i=min((i for i in range(n)if m>>i&1),key=lambda j:(m&masks[j]).bit_count())
        yes=1+solve(m&~masks[i])
        if (m&masks[i]).bit_count()<=2:return yes
        return max(yes,solve(m^(1<<i)))
    return solve((1<<n)-1)
def run():
    if not __debug__: raise RuntimeError("Run without -O or -OO")
    for k,H in zip('XYGCBL',[X,Y,G,C,B,L]):
        assert alpha(H)==MARK[k]
        print(k,'augmented maximum',MARK[k])
    A=build()
    used=set()
    P=[]
    marks=set()
    for k in BLOCKS:
        m=M[k] if k in M else M[k.upper()]
        assert len(set(m))==MARK[k] and len(A[k][0])==SIZE[k] and 0<=min(m)<=max(m)<SIZE[k]
        marks.update(len(P)+i for i in m)
        P.extend(A[k][0])
    for (x,y,i,j),(a,b) in zip(JOINS,portrows,strict=True):
        h,l,s=A[x][1][a]
        H,K,r=A[y][1][b]
        shift=i*U+j*V
        assert h==H+shift and not any(gap((l-K-shift).integer()))
        P.append(h)
        used.update([(x,a),(y,b)])
    assert len(used)==36==sum(len(v[1]) for v in A.values())
    P=[p.integer() for p in P]
    assert len(P)==410 and len(marks)==128
    def cmp(a,m):
        return sign((a[0]-m*D,)+a[1:])
    for p in P:
        for a,b in [(p[:4],17),(p[4:],8)]:assert cmp(a,-b)>=0 and cmp(a,b)<=0
    u,v=U.integer(),V.integer()
    assert cmp(u[:4],22)>=0 and cmp(u[4:],1)<=0 and cmp(u[4:],-1)>=0
    assert cmp(v[:4],4)<=0 and cmp(v[:4],-4)>=0 and cmp(v[4:],-14)<=0
    print('Joined ports, coordinate box and period bounds passed')
    for i,j,count in [(0,0,952),(0,1,6),(1,-1,0),(1,0,8),(1,1,0)]:
        step=(i*U+j*V).integer()
        num=0
        for k,x in enumerate(P):
            w=tuple(a-b for a,b in zip(x,step))
            for t,y in enumerate(P):
                if i==j==0 and k>=t:continue
                g=sign(gap(tuple(a-b for a,b in zip(w,y))))
                assert g>=0
                if g==0:
                    num+=1
                    assert k not in marks or t not in marks
        assert num==count
        print('Shift',i,j,'contacts',num)
if __name__=='__main__':run()
