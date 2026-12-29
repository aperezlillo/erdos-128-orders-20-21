"""Auxiliary Fourier certificate for a packing of radius 1/2 red disks."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
from runpy import run_path
_DATA = run_path(str(Path(__file__).with_name("check.py")))
EXTRA, BQ, LOCAL = (_DATA[k] for k in ("EXTRA", "BQ", "LOCAL"))

V = [-32918083, 3824298, 2279058, -3785906, 1546460, -789864,
     829086, -1101819, 454564, -569920, 207340, -271957, 383256, -216888]
N = 13
DEN = 10**6*factorial(N)
PI_LO, PI_HI = F(314,100), F(22,7)

def polynomial(sign):
    return [(-2)**k*(factorial(N)//factorial(k))*
            sum(comb(j,k)*v*sign**j for j,v in enumerate(V) if j>=k)
            for k in range(N+1)]

def shift(poly,a,d):
    # Return coefficients of d^N P((a+t)/d).
    u = [c*d**(N-i) for i,c in enumerate(poly)]
    for j in range(N):
        for i in range(N-1,j-1,-1):
            u[i] += a*u[i+1]
    return u

def floor_bound(poly,a,b,d):
    f = shift(poly,a,d)
    return F(f[0]+sum(min(0,c)*(b-a)**j for j,c in enumerate(f[1:],1)),DEN*d**N)

def exp_upper(b,d):
    # Sum through power 99, double the degree-100 term to dominate the tail.
    assert 0<=b<=25*d
    M=10**30
    v=2*M
    for j in range(100,0,-1):
        v=M+(v*b+d*j-1)//(d*j)
    return F(v,M)

def certify(poly,l,h,d,radial):
    assert d<=2**22
    if radial:
        n=l//d
        assert n in (2,3,4) and h<=(n+1)*d
        k=F(2*n+1,2)
        u=max(F(l,d)-k,k-F(h,d),0)
        z=(F(1,4)-u*u)/(4*k*F(l,d))
        value=floor_bound(poly,l*l,h*h,d*d)
        if value>0 and value**2*(1-z) > (4*(F(11,2)-k)*exp_upper(h*h,d*d))**2*z:
            return 1
    elif floor_bound(poly,l,h,d)>0:
        return 1
    return (certify(poly,2*l,l+h,2*d,radial)
            +certify(poly,l+h,2*h,2*d,radial))

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    P=polynomial(1)
    Q=polynomial(-1)
    assert all(c>0 for c in shift(P,25,1))
    assert all(c<0 for c in shift(Q,25,1))
    print("Fourier intervals",certify([-c for c in Q],0,25,1,False))
    print("Radial intervals",sum(certify(P,j,j+1,1,True) for j in (2,3,4)))
    beta=0
    for a in [79,81,85,99]:
        x=F(a,100)
        t=(1+x)*(1-x)**3
        j=0
        while (j+1)**2 <= 100000**2*t:
            j+=1
        assert EXTRA[a*a]>0
        beta+=EXTRA[a*a]*F(8*j,300000)/PI_HI
    delta=F(273,1000)
    assert BQ>beta and 2*LOCAL > delta*PI_HI*(BQ-beta)
    assert Q[0]<0 and DEN*3*PI_LO+P[0] > delta*PI_LO*Q[0]
    print("Density inequalities verified")

if __name__ == '__main__':
    main()
