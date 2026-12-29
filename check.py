"""Integer certificate. Standard Python, no downloads or packages."""
from collections import Counter

S = 10**7
COEFF = (34555986, -47278539, -45404581, -29781808, -23507786,
         -9057481, 8737714, 20803630, 22931977, 20991612, 16636261,
         12805651, 9161617, 5613178, 318648, -833539, 21695845,
         18615418, 14605087, 11608016, 7594873, 4695418, 1334181)
PAIRS = ([(0, 0)] + [(0, i) for i in range(2, 9)]
         + [(0, i) for i in range(10, 18)] + [(9, i) for i in range(2, 9)])
EXTRA = {10000: -119526327, 79**2: 3136671, 81**2: 15844135,
         85**2: 10582084, 99**2: 61961481}
LOCAL = 19999960

def square(i, j):
    a, b = i % 9 - j % 9, i // 9 - j // 9
    return a*a + a*b + b*b

def words():
    unit = [(i, j) for i in range(18) for j in range(i) if square(i,j) == 1]
    vertex = {}
    edges = []
    for w in range(1<<18):
        if any((w >> i) & (w >> j) & 1 for i,j in unit):
            continue
        x = tuple((w >> i) & 1 for i in range(18))
        left, right = x[0:8]+x[9:17], x[1:9]+x[10:18]
        a = vertex.setdefault(left, len(vertex))
        b = vertex.setdefault(right, len(vertex))
        z = sum(c*(x[i]*x[j] + x[17-i]*x[17-j]) for c,(i,j) in zip(COEFF,PAIRS))
        empty = sum(not any(x[r:r+8]) for r in (0, 1, 9, 10))
        edges.append((a, b, z - LOCAL, empty))
    return len(vertex), edges

def cycle(n, edges, cost):
    p = [0]*n
    for _ in range(n):
        change = False
        for a,b,v,e in edges:
            t = p[a] + v + cost*e
            if t < p[b]:
                p[b] = t
                change = True
        if not change:
            return all(p[b] - p[a] <= v+cost*e for a,b,v,e in edges)
    return False

SCALE = 10**32
ORDER = 26
STEP = 8
PARTS = 8
END = 900
DEN = 10000*STEP**2
BQ = 48990000

def advance(m,d,f,g):
    """Polynomial approximant in u on t=(m+u)/STEP with 0<=u<=1."""
    a = [f,g]
    if m == 0:
        for j in range(2,ORDER+1):
            a.append((-d*a[j-2])//(j*j*DEN))
    else:
        for j in range(ORDER-1):
            num = DEN*(j+1)**2*a[j+1] + d*(m*a[j]+(a[j-1] if j else 0))
            a.append((-num)//(DEN*m*(j+1)*(j+2)))
    a.extend([0,0,0])
    R = 0
    for j in range(ORDER+2):
        r = (DEN*(m*(j+1)*(j+2)*a[j+2]+(j+1)**2*a[j+1])
             + d*(m*a[j]+(a[j-1] if j else 0)))
        if not m and not j:
            assert r == 0
        R += abs(r)
    return sum(a), sum(j*c for j,c in enumerate(a)), a, R

def kernel():
    assert len(PAIRS)==len(COEFF)==23
    w = Counter(EXTRA)
    for (i,j), c in zip(PAIRS,COEFF):
        w[10000*square(i,j)] += c
    const = w.pop(0)
    assert const == 34555986
    assert min(w)*11**2 >= DEN
    assert all(c>=0 or d==10000 for d,c in EXTRA.items())
    # exact upper bound for sum of absolute coefficients times r^(-1/2)
    tail = 0
    for d,c in w.items():
        v=1
        while v**4*d < 10000*100**4:
            v+=1
        tail += v*abs(c)
    assert tail+100*30*const < 100*30*BQ
    # second derivative and linear interpolation error
    curvature = sum(abs(c)*d for d,c in w.items())
    div = 10000*2*8*(STEP*PARTS)**2
    print("scaled tail, second derivative numerator:", tail, curvature)
    f = {d:(SCALE,0) for d in w}
    total = 0
    best = 0
    for m in range(END*STEP):
        poly = [const*SCALE]+[0]*ORDER
        for d,c in w.items():
            v,g,p,R = advance(m,d,*f[d])
            f[d] = (v,g)
            total += abs(c)*R
            for j in range(ORDER+1):
                poly[j] += c*p[j]
        for x in range(PARTS):
            y=0
            for a in reversed(poly):
                y = a + (y*x+PARTS-1)//PARTS
            best=max(y,best)
    best=max(best,const*SCALE+sum(c*f[d][0] for d,c in w.items()))
    print("grid max, residual numerator:",best,total)
    assert (best*DEN+11*total)*div + curvature*SCALE*DEN < BQ*DEN*SCALE*div

if __name__ == '__main__':
    if not __debug__: raise SystemExit("Run without -O or -OO")
    n, E = words()
    assert n == 595 and len(E)==1278 and cycle(n,E,48000000)
    print("local potential checked on", n, "vertices and", len(E), "edges")
    kernel()
    assert 20*BQ < 49*LOCAL and 4*48000000 < 10*LOCAL
    print("verified")
