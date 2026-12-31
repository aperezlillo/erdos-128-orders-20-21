"""15 lines, 29 orthogonal pairs. Run with Python 3, no dependencies."""
from itertools import combinations, product

V = range(15)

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

def degrees(i):
    if i == 15:
        if all(sum(degree[j]-1 for j in A[x]) <= 14 for x in V):
            complete()
        return
    if i == D+1:
        # Attach consecutive vertices of B to the neighbours of 0.
        edges = []
        j = i
        for v in range(1, D+1):
            for _ in range(degree[v] - len(A[v])):
                edges.append((v, j))
                j += 1
        if j > 15:
            return
        for u, v in edges:
            flip(u, v)
    # Sort degrees within matched pairs, unmatched neighbours and each group of B.
    low = 3
    if (i <= 2*t and i % 2 == 0) or (2*t+1 < i <= D) or (i > D+1 and A[i] == A[i-1]):
        low = degree[i-1]
    for d in range(low, D+1):
        if remaining[d]:
            degree[i] = d
            # Also order the matched pairs lexicographically.
            if 4 <= i <= 2*t and i % 2 == 0 and degree[i-3:i-1] > degree[i-1:i+1]:
                continue
            remaining[d] -= 1
            degrees(i+1)
            remaining[d] += 1
    if i == D+1:
        for u, v in edges:
            flip(u, v)

for g in range(2):
    for f in range(6-3*g):
        remaining = {3: 2+f+2*g, 4: 13-2*f-3*g, 5: f, 6: g}
        D = max(x for x in remaining if remaining[x])
        B = range(D+1, 15)
        remaining[D] -= 1
        count = survivors = 0
        for t in range(D//2+1):
            A = [set() for i in V]
            degree = [D]*15
            for j in range(1, D+1):
                flip(0, j)
            for j in range(1, t+1):
                flip(2*j-1, 2*j)
            degrees(1)
        print(f"degree 6: {g}, degree 5: {f}, graphs: {count}, survivors: {survivors}")
        assert survivors == 0
