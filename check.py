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
            q,h = divmod(max(0,W-L+1),R-1)
            loss=(R-1)*comb(q,2)+h*q
            D=((L-1)**2*W-(L-2)*loss)//(2*L-3)
            N=(2*S-D+L)//(L+1)
            p=max(0,2*N-L*R+W+z)
            if p>R or p*(p+L-1-R)>W+3*z:
                continue
            if (2*L-3)*N+(L-2)*W+(L-3)*z>(L*L-L-1)*R:
                continue
            candidates.append((W,N))
        if not candidates:
            continue
        U=max(w for w,n in candidates)
        N=min(n for w,n in candidates)
        for total in range(z+1):
            for part in partitions(total,total):
                if total+2*len(part)>R:
                    continue
                cases+=1
                T=U+3*z-2*sum(part)
                a=L-2
                F=min(max((v-1)*a-1-3*comb(v,2),(v-2)*a-2-2*comb(v,2)) for v in range(3,5+sum(part[:2])))
                value=2*a*T
                for m in part:
                    b=a*m
                    y=min(F,b//2)
                    value+=y*(b-y)
                margin=(N-R-z)*F-value
                if F<=0 or margin<=0:raise ValueError((L,d,z,part,F,margin))
                if worst is None or margin<worst:
                    worst=margin
    print(L,d,H,cases,worst)

def construction():
    from itertools import combinations, product
    rays=[v for v in product((-1,0,1), repeat=3) if v>(0,0,0)] + [(2,1,1)]
    block=rays+[tuple(-i for i in v) for v in rays]
    plane=[v for j in range(6) for v in ((1,j),(-j,1),(-1,-j),(j,-1))]
    def cost(points):
        return sum(sum(i*j for i,j in zip(x,y))!=0 for x,y in combinations(points,2))
    assert len(set(block))==28 and cost(block)==274
    extra=[(1,6),(-6,1)]
    assert [cost(plane+extra[:i]) for i in range(3)]==[252,276,300]
    print('Construction: 274 + 252 per plane + 24 per extra point')

if __name__=='__main__':
    construction()
    print('L d H lists least-margin')
    test(19,105,50,25)
    test(21,126,61,29)
    test(22,138,71,29)
    for d in range(33,45,2):
        test(24,162,88,d)
