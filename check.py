"""Finite checks for the two-planting argument, using standard Python only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def choose2(n):
    return n * (n - 1) // 2


def check(condition):
    if not condition:
        raise AssertionError("finite check failed")


def census(n):
    """Count labelled graphs by edge count, chromatic number and independent sets."""
    edges = list(combinations(range(n), 2))
    edge_masks = [sum(1 << j for j, (u, v) in enumerate(edges)
                      if s >> u & 1 and s >> v & 1) for s in range(1 << n)]
    histogram = Counter()
    for graph in range(1 << len(edges)):
        independent = [mask & graph == 0 for mask in edge_masks]
        count = [0] * (n + 1)
        for subset, valid in enumerate(independent):
            count[subset.bit_count()] += valid
        # The class of the first remaining vertex can be any independent
        # subset containing it. Minimize the number of remaining classes.
        memo = {0: 0}

        def chi(remaining):
            if remaining in memo:
                return memo[remaining]
            if independent[remaining]:
                return 1
            first = remaining & -remaining
            free = remaining ^ first
            subset, best = free, n
            while True:
                colour = first | subset
                if independent[colour]:
                    best = min(best, 1 + chi(remaining ^ colour))
                if not subset:
                    break
                subset = (subset - 1) & free
            memo[remaining] = best
            return best

        histogram[(graph.bit_count(), chi((1 << n) - 1), tuple(count))] += 1
    return histogram


def cdf(pmf, k):
    return sum((mass for x, mass in pmf.items() if x <= k), Fraction(0))


def moments(v, h, b):
    mu = comb(v, h) / (b ** choose2(h))
    relative_variance = sum(
        comb(h, i) * comb(v - h, h - i) * (b ** choose2(i) - 1)
        for i in range(2, h + 1)) / comb(v, h)
    return mu, relative_variance


def graphs():
    total, comparisons, checks = 0, 0, 0
    data = [census(v) for v in range(7)]
    for v, table in enumerate(data):
        check(sum(table.values()) == 1 << choose2(v))
        total += sum(table.values())
    for p in (Fraction(1, 5), Fraction(1, 2), Fraction(9, 10)):
        b = 1 / (1 - p)
        laws, tv = [], {}
        for v, table in enumerate(data):
            rows = [(x, t, multiplicity * p ** e * (1 - p) ** (choose2(v) - e))
                    for (e, x, t), multiplicity in table.items()]
            law = Counter()
            for x, _, mass in rows:
                law[x] += mass
            check(sum(law.values()) == 1)
            laws.append(law)
            for h in range(1, v + 1):
                mu, rv = moments(v, h, b)
                check(sum(t[h] * mass for _, t, mass in rows) == mu)
                check(sum((t[h] / mu - 1) ** 2 * mass for _, t, mass in rows) == rv)
                dist = sum(abs(t[h] / mu - 1) * mass for _, t, mass in rows) / 2
                check(4 * dist ** 2 <= rv)
                tv[v, h] = dist
                planted = Counter()
                for x, t, mass in rows:
                    planted[x] += mass * t[h] / mu
                for z in range(-2, v + 2):
                    left = cdf(laws[v - h], z)
                    check(left <= cdf(planted, z + 1))
                    check(left <= cdf(law, z + 1) + dist)
                    comparisons += 1
        for a in (2, 3):
            D = a * (a - 1)
            for n in range(7 - D):
                eps = sum(tv[v, a] for v in range(n + a, n + D + 1, a))
                eta = sum(tv[v, a - 1] for v in range(n + a - 1, n + D + 1, a - 1))
                for k in range(-a - 1, n + D + 2):
                    diff = cdf(laws[n], k) - cdf(laws[n + D], k + a)
                    check(diff <= min(eta, eps - laws[n][k + 1]))
                    checks += 1
    print("Labelled simple graphs through order 6 =", total)
    print("Single planting CDF tests (three edge probabilities) =", comparisons)
    print("Two planting CDF tests on graphs =", checks)


def histograms(boxes, balls):
    if boxes == 1:
        yield (balls,)
        return
    for first in range(balls + 1):
        for rest in histograms(boxes - 1, balls - first):
            yield (first,) + rest


def distributions():
    """Unrelated laws on {0,...,4} with a common denominator of six.

    Y already includes the translation by -a. Compute minimal errors in
    the two CDF inequalities, then check every possible selected set.
    """
    items = list(histograms(5, 6))
    sets = [indices for size in range(6) for indices in combinations(range(5), size)]
    count, separated = 0, 0
    for x in items:
        selected = [(s, sum(x[i] for i in s)) for s in sets]
        for y in items:
            d = [sum(x[:i]) - sum(y[:i]) for i in range(5)]  # k=i-1
            eta = max(d)
            eps = max(d[i] + x[i] for i in range(5))
            change = sum(i * (y[i] - x[i]) for i in range(5))
            check(sum(d) == change)
            for s, weight in selected:
                check(change <= len(s) * eps - weight + (5 - len(s)) * eta)
                count += 1
                if len(s) >= 2 and max(s) - min(s) + 1 != len(s):
                    separated += 1
    print("Selective CDF sums over all pairs of test laws =", count)
    print("Of these, tests with gaps in selected sets =", separated)


def variances():
    """Check exact finite majorants behind (7), far outside census sizes."""
    runs = 0
    for b in (Fraction(3, 2), Fraction(2), Fraction(10)):
        for exponent in (10, 20, 40):
            v = b.numerator ** exponent * (10 ** exponent if b < 2 else 1)
            # Testing the majorants only; no asymptotic phase assumption.
            for h in (2 * exponent - 2, 2 * exponent - 1, 2 * exponent):
                mu, rv = moments(v, h, b)
                upper = Fraction(0)
                for i in range(2, h + 1):
                    cost = Fraction(comb(h, i) * comb(v - h, h - i), comb(v, h))
                    cost *= b ** choose2(i) - 1
                    if 2 * i <= h:
                        bound = Fraction(h * h, v) ** i * b ** choose2(i)
                    else:
                        d = h - i
                        bound = (h * v) ** d / (mu * b ** (choose2(h) - choose2(i)))
                        check(4 * (choose2(h) - choose2(i)) >= d * (3 * h - 2))
                    check(cost <= bound)
                    upper += bound
                check(rv <= upper)
                runs += 1
    print("Exact hypergeometric majorant tests =", runs)


def telescoping():
    runs = 0
    for a in range(2, 26):
        D = a * (a - 1)
        for length in (D + 1, 2 * D - 1, 3 * D, 9 * D + 3):
            seq = [(k * k * k - 13 * k + 5) % 211 for k in range(length)]
            check(sum(seq[k + D] - seq[k] for k in range(length - D))
                  == sum(seq[-D:]) - sum(seq[:D]))
            runs += 1
    print("Block sum identities =", runs)


if __name__ == "__main__":
    graphs()
    distributions()
    variances()
    telescoping()
