"""Finite consistency tests, independent of the C++ score search."""
from itertools import combinations

def T(n):
    return n*n//4

def margins(n):
    return tuple(T(n-12)-T(n-s)-36 for s in (13,14,15,16))

if not __debug__:
    raise RuntimeError("Enable assertions")
assert margins(157) == (36,108,179,250)
assert margins(158) == (37,109,181,252)
for n in range(158,100001):
    assert T(n-12)-36 == T(n)-6*n
    assert 5*(T(n)-6*n) >= n*n
    assert all(x>=y for x,y in zip(margins(n),(37,109,171,215)))
print("Scalar checks passed for n from 158 to 100000")
print("Necessary correction targets at 157 and 158",margins(157),margins(158))

# Six-vertex complement in the exceptional s=15 case.
edges=list(combinations(range(6),2))
def independent(g,s):
    return all(not (row & s) for i,row in enumerate(g) if s>>i&1)
count=max_alpha=max_edges=0
for mask in range(1<<15):
    graph=[0]*6
    for i,(u,v) in enumerate(edges):
        if mask>>i&1:
            graph[u]|=1<<v
            graph[v]|=1<<u
    if any(graph[u]&graph[v] for u,v in edges if graph[u]>>v&1):
        continue
    parts={s for s in range(64) if independent(graph,s)}
    if any((63^s) in parts for s in parts):
        continue
    count+=1
    max_edges=max(max_edges,mask.bit_count())
    max_alpha=max(max_alpha,max(s.bit_count() for s in parts))
assert (count,max_alpha,max_edges)==(612,3,7)
print("Six-vertex non-bipartite triangle-free graphs", count, "max alpha", max_alpha, "max edges", max_edges)
