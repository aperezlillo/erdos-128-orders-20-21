"""17 lines, 35 orthogonal pairs. Run with Python 3, no dependencies."""
from itertools import combinations, product

V = range(17)

def compatible(p, q):
    return len({a*b for a, b in zip(p, q)} - {0}) != 1

def signs(T):
    # Outside the triangle, orient each line by its first nonzero coordinate.
    domains = {}
    for i in set(V) - set(T):
        choices = [(0,) if j in A[i] else (-1, 1) for j in T]
        domains[i] = [p for p in product(*choices) if next(x for x in p if x) == 1]

    def assign(D):
        if not D:
            return True
        i = min(D, key=lambda x: len(D[x]))
        for p in D[i]:
            E = D.copy()
            del E[i]
            for j in A[i] & E.keys():
                E[j] = [q for q in E[j] if compatible(p, q)]
            if assign(E):
                return True
        return False

    return assign(domains)

def check():
    global count, survivors
    count += 1
    assert all(len(A[i]) == degree[i] for i in V)
    assert all(len(A[i] & A[j]) <= 1 for i, j in combinations(V, 2))
    for i in V:
        for j, k in combinations(A[i], 2):
            if k in A[j] and i < min(j, k) and not signs((i, j, k)):
                return
    survivors += 1

def flip(i, j):
    A[i] ^= {j}
    A[j] ^= {i}

def complete():
    active = {i for i in B if len(A[i]) < degree[i]}
    if not active:
        check()
        return
    i = max(active, key=lambda j: degree[j] - len(A[j]))
    # No new neighbour can have a common neighbour with an old one.
    candidates = active - {i} - A[i]
    for j in A[i]:
        for k in A[j]:
            candidates -= A[k]
    for S in combinations(candidates, degree[i] - len(A[i])):
        if any(A[u] & A[v] for u, v in combinations(S, 2)):
            continue
        for j in S:
            flip(i, j)
        complete()
        for j in S:
            flip(i, j)

B = range(6, 17)
for t in range(3):
    count = survivors = 0
    A = [set() for i in V]
    for j in range(1,6):
        flip(0, j)
    for j in range(1, t+1):
        flip(2*j-1, 2*j)
    k = 6
    for j in range(1,6):
        for _ in range(4 - len(A[j])):
            if k < 17:
                flip(j, k)
            k += 1
    if k <= 17:
        for h in (6, 14):
            degree = [5]+[4]*16
            degree[h] = 5
            complete()
    print(f"triangles through 0: {t}, graphs: {count}, survivors: {survivors}")
    assert survivors == 0
