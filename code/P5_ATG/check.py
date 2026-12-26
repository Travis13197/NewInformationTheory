"""P5: tie rule (Table 2) and parity of a fixed permutation (G.3)."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod


def tv(q, n):
    r = q*(q-1)//2
    routes = []
    for p in permutations(range(q)):
        inversions = sum(p[i] > p[j] for i, j in combinations(range(q), 2))
        routes.append(((-1)**inversions, p))
    total = 0
    for counts in product(range(n+1), repeat=q):
        if sum(counts) != n:
            continue
        multiplicity = factorial(n) // prod(factorial(k) for k in counts)
        diff = sum(sign * prod(x**k for x, k in zip(p, counts)) for sign, p in routes)
        total += multiplicity * abs(diff)
    # Each route averages over q!/2 permutations; TV carries another factor 1/2.
    return F(total, factorial(q) * r**n)


def main():
    p, a = F(2, 3), F(1, 3)
    success = (1+p*a)/2
    gains = [p*a*a/4] + [p*p*a*a/(16*w*(1-w)) for w in [F(1, 2), 1-p/2]]
    assert success == F(11, 18) and gains == [F(1, 54), F(1, 81), F(1, 72)]
    print('P5: success', success, 'Brier gains', *gains)
    for q, expected in [(3, F(2, 9)), (4, F(5, 324))]:
        r = q*(q-1)//2
        values = [tv(q, n) for n in range(1, r+1)]
        assert values == [0]*(r-1) + [expected]
        print(f'q={q} TV for lengths 1..{r}:', *values)


if __name__ == '__main__':
    main()
