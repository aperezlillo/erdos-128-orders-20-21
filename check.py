"""Audit the order-20 classification. Uses no external graph packages or stored labels."""
import itertools
from collections import Counter
from pathlib import Path


def require(condition):
    if not condition:
        raise ValueError('verification failed')


def identify(g):
    # Quotient by equal open neighbourhoods. Recognise Petersen as KG(5,2).
    blocks = list(dict.fromkeys(g))
    size = len(blocks)
    require(size in (5,10) and all(g.count(v) == 20//size for v in blocks))
    adj = [{j for j,y in enumerate(blocks) if (x >> g.index(y)) & 1} for x in blocks]
    if size == 5:
        model = [{(i-1)%5, (i+1)%5} for i in range(5)]
    else:
        pairs = list(map(set,itertools.combinations(range(5), 2)))
        model = [{j for j,y in enumerate(pairs) if x.isdisjoint(y)} for x in pairs]

    def match(mapping):
        u = len(mapping)
        if u == size:
            return True
        for v in range(size):
            if v not in mapping and all((j in adj[u]) == (w in model[v])
                                        for j,w in enumerate(mapping)):
                if match(mapping+[v]):
                    return True
        return False

    require(match([]))
    return 'C5' if size == 5 else 'Petersen'


def inspect(g,k):
    n = len(g)
    vertices = range(n)
    require(all(0 <= g[i] < 1<<n and not (g[i]>>i)&1 for i in vertices))
    edges=set()
    for i,j in itertools.combinations(vertices,2):
        adjacent = (g[i]>>j)&1
        require(adjacent == (g[j]>>i)&1)
        require(bool(adjacent) != bool(g[i]&g[j]))
        if adjacent:
            edges.add((i,j))
    best = n*n
    freq = Counter()
    coverage = Counter()
    for part in itertools.combinations(vertices,k):
        mask = sum(1<<j for j in part)
        cost = sum((g[j]&mask).bit_count() for j in part)//2
        freq[cost] += 1
        if cost <= best:
            if cost < best:
                best = cost
                coverage.clear()
            inside = edges.intersection(itertools.combinations(part,2))
            require(len(inside)==cost)
            coverage.update(inside)
    return len(edges),best,freq[best],set(coverage.values()),len(edges-coverage.keys())


def audit(path):
    found = {}
    for line in Path(path).read_text().splitlines():
        n,data = line.split()
        if int(n)!=20:
            continue
        g = list(map(int,data.split(',')))
        require(len(g)==20)
        name = identify(g)
        require(name not in found)
        found[name] = inspect(g,10)
    require(found == {'Petersen': (60,8,540,{72},0), 'C5': (80,8,60,{6},0)})
    for name in sorted(found):
        print(name,found[name])


if __name__ == '__main__':
    audit('audit7.graphs')
