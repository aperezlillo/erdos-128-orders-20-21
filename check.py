"""Finite integer certificate for the nonspherical transfer.
Python 3.10+ without optimization. Nothing is read from the reference output.
"""
from math import comb

# L, C, A, first odd d to check, last odd d to check.
ROWS = [(12,45,19,19,19), (13,52,22,21,21),
        (16,76,34,25,25), (17,85,39,25,27),
        (18,95,45,25,27), (19,105,50,27,29),
        (20,115,54,29,31), (21,126,61,31,33),
        (22,138,71,31,33), (23,150,80,31,33)]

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
                margins=[]
                for k in range(len(part)+1):
                    head,tail=part[:k],part[k:]
                    remaining=z-sum(head)
                    count=N-R-z-sum(2*(L-2)+(L-3)*x for x in head)
                    u=4+sum(tail[:2])
                    F=max(0,min(2*L-9,(u-1)*L-3*comb(u,2)))
                    M=max(tail,default=0)
                    B=3*remaining
                    numerator=((L-3)**2*sum(x*x for x in tail)
                               +2*(L-3)*M*B+B*B)
                    upper=2*(L-2)*(U+B)+numerator//4
                    margins.append(max(0,count)*F-upper)
                margin=max(margins)
                if margin<=0:
                    raise RuntimeError((L,d,z,U,N,part,margins))
                if worst is None or margin<worst:
                    worst=margin
    print(L,d,H,cases,worst)

if __name__=="__main__":
    print("L d H lists least-margin")
    for L,C,A,d1,d2 in ROWS:
        for d in range(d1,d2+1,2):
            test(L,C,A,d)
