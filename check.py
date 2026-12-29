"""Exhaust both examples and check all maximal independent supports for extensions."""
from itertools import combinations
from math import comb

def inspect(masks, weights, k):
    labels = [i for i, size in enumerate(weights) for _ in range(size)]
    n = len(labels)
    rows = [sum(1 << j for j, b in enumerate(labels) if masks[a] >> b & 1)
            for a in labels]
    for i, a in enumerate(rows):
        if a >> i & 1:
            raise ValueError("loop")
        for j, b in enumerate(rows):
            if ((a >> j) ^ (b >> i)) & 1:
                raise ValueError("asymmetry")
            if (a >> j) & 1 and a & b:
                raise ValueError("triangle")
    best = n*n
    freq = checked = 0
    cover = [0]*n
    for group in combinations(range(n), k):
        used = cost = 0
        for i in group:
            cost += (used & rows[i]).bit_count()
            used |= 1 << i
        checked += 1
        if cost < best:
            best, freq, cover = cost, 0, [0]*n
        if cost == best:
            freq += 1
            for i in group:
                cover[i] |= used & rows[i]
    if checked != comb(n,k):
        raise ValueError("incomplete")
    print(n, k, checked, best, freq, "all edges covered", rows==cover)
    if cover != rows:
        raise ValueError("edge not covered")
    return best

if __name__ == "__main__":
    graph = [340,424,673,594,1161,1094,2089,2070,3587,268,304,448]
    weights = [1,1,2,2,2,2,2,2,3,2,2,2]
    if inspect(graph, weights, 11) != 8:
        raise ValueError("wrong minimum")
    masks22 = [336,360,416,146,41,22,131,76,7]
    sizes22 = [3,2,3,2,3,2,2,3,2]
    if inspect(masks22, sizes22, 11) != 9:
        raise ValueError("wrong minimum at 22")

    # Neighbours of a new vertex must form an independent set. Enumerate
    # maximal independent supports in the nine-class base. All twins of a
    # chosen vertex can be added, so whole classes suffice.
    from itertools import product
    labels = [i for i, size in enumerate(sizes22) for _ in range(size)]
    deg = [sum(w for j,w in enumerate(sizes22) if row >> j & 1)
           for row in masks22]
    print("edges at 22", sum(deg[j] for j in labels)//2)
    costs = []
    for v in product(*(range(w+1) for w in sizes22)):
        if sum(v)==10:
            cost = sum(v[i]*v[j] for i,j in combinations(range(9),2)
                       if masks22[i] >> j & 1)
            if cost<=8:
                costs.append((cost,v))
    for support in range(1,1<<9):
        if any(bool(row & support) == bool(support >> i & 1)
               for i,row in enumerate(masks22)):
            continue
        best = min(e + sum(x for i,x in enumerate(v) if support >> i & 1)
                   for e,v in costs)
        print("extension",support,best)
        if best>6:
            raise ValueError("unexcluded extension")
