"""Construct the 21-vertex example discussed by qper74 and count induced edges."""
from itertools import combinations
from collections import Counter

def example():
    # 3 copies per cycle vertex, 1 per shadow, one apex.
    g = [0]*21
    def link(i,j):
        g[i] |= 1<<j
        g[j] |= 1<<i
    for i in range(5):
        link(15+i,20)
        for u in range(3*i,3*i+3):
            for j in ((i-1)%5,(i+1)%5):
                link(u,15+j)
                for v in range(3*j,3*j+3):
                    link(u,v)
    return g


if __name__ == '__main__':
    g = example()
    if any(g[i]&g[j] for i,j in combinations(range(21),2) if g[i]>>j&1):
        raise ValueError('triangle')
    counts = Counter()
    best = 100
    for s in combinations(range(21),10):
        mask=sum(1<<i for i in s)
        edges=sum((mask&g[i]).bit_count() for i in s)//2
        counts[edges]+=1
        best=min(best,2*edges+min((mask&g[i]).bit_count() for i in range(21) if not mask>>i&1))
    print(sum(counts.values()),min(counts),counts[min(counts)],best)
    if sum(counts.values()) != 352716 or min(counts)!=6 or counts[6]!=45 or best!=16:
        raise ValueError('unexpected minimum')
