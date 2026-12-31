"""Finite integer certificate for the nonspherical transfer.
Python 3.10+ without optimization. Nothing is read from the reference output.
"""
from math import comb

def partitions(n, top):
    if n == 0:
        yield ()
        return
    for m in range(1,min(top,n)+1):
        for rest in partitions(n-m,m):
            yield (m,)+rest

def test(L,C,A,d):
    S = C*d-A
    R = d+2
    H = ((L+1)*(L*L-L-1)*R-(4*L-6)*S)//(L-3)
    worst = None
    cases = 0
    for z in range(H//(L+1)+1):
        candidates = []
        for W in range(min(H-z*(L+1),R*(L-1))+1):
          for M in range((W+R-1)//R,min(L-1,W)+1):
            q,h=divmod(max(0,W-2*M),R-2)
            loss=M*(M-1)+(R-2)*q*(q-1)+2*h*q
            D=((L-1)**2*W-(L-2)*loss)//(2*L-3)
            N=(2*S-D+L)//(L+1)
            p=max(0,2*N-L*R+W+z)
            if p>R or p*(p+L-1-R)>W+3*z:
                continue
            if (2*L-3)*N+(L-2)*W+(L-3)*z>(L*L-L-1)*R:
                continue
            candidates.append((W,N,M))
        if not candidates:
            continue
        U=max(w for w,n,m in candidates)
        N=min(n for w,n,m in candidates)
        M=max(m for w,n,m in candidates)
        for total in range(z+1):
            for part in partitions(total,total):
                if total+2*len(part)>R:
                    continue
                cases+=1
                T=U+3*z-2*sum(part)
                a=L-2
                options=[]
                for v in range(3,5+sum(part[:2])):
                    f=max((v-1)*a-1-3*comb(v,2),(v-2)*a-2-2*comb(v,2))
                    if f<=min(U,M*v)+3*z-2*sum(part):
                        options.append(f)
                assert N > R+z
                if not options:continue
                F=min(options)
                value=2*a*T
                for m in part:
                    b=a*m
                    y=min(F,b//2)
                    value+=y*(b-y)
                margin=(N-R-z)*F-value
                if F<=0 or margin<=0: raise ValueError((L,d,z,part,F,margin,U,N,M))
                if worst is None or margin<worst:
                    worst=margin
    print(L,d,H,cases,worst)

def construction():
    from itertools import combinations, product
    rays = [(1,0,0), (0,1,0), (0,0,1), (0,3,2), (0,1,2), (0,1,-2),
            (1,0,1), (-1,0,1), (-2,-1,0), (-2,1,0), (1,-1,3), (-1,-1,3)]
    rays += [(1,s,t) for s,t in product((-1,1), repeat=2)]
    def dot(u,v):
        return u[0]*v[0]+2*u[1]*v[1]+u[2]*v[2]
    assert all(dot(u,v)**2 < dot(u,u)*dot(v,v) for u,v in combinations(rays,2))
    assert sum(dot(u,v)==0 for u,v in combinations(rays,2)) == 31
    assert dot(rays[3],rays[10]) == 0
    assert all(sum(dot(u,rays[i])==0 for u in rays)==3 for i in [3,10])
    print("16 distinct lines, 31 perpendicular pairs, designated lines perpendicular of degree 3")

if __name__ == '__main__':
    construction()
    print('L d H lists least-margin')
    test(20,115,54,27)
    test(23,150,80,29)
    for d in range(33,47,2):
        test(25,175,97,d)
