"""P1 B6: compare seven cyclic triples with all 35 triples exactly."""
from fractions import Fraction as F
from itertools import combinations

N = range(7)
FLOOR = F(1, 14)
WHEEL = [{(i + j) % 7 for j in (0, 1, 3)} for i in N]
ALL = [set(triple) for triple in combinations(N, 3)]


def score(settings, pair, prior):
    assert sum(prior) == 1 and min(prior) >= FLOOR
    total = F(0)
    for triple in settings:
        if len(pair & triple) == 1:
            mass = sum(prior[i] for i in triple)
            p = (1 + mass) / 3  # symmetric bit error = 1/3
            total += FLOOR / (18 * p * (1 - p))
    return total / len(settings)


def main():
    base = F(100, 10989)
    for i, j in combinations(N, 2):
        pair = {i, j}
        prior = [FLOOR if k in pair else F(6, 35) for k in N]
        assert score(WHEEL, pair, prior) == score(ALL, pair, prior) == base
    new = [FLOOR if k in {0, 1, 3} else F(11, 56) for k in N]
    a, b = [score(schedule, {0, 1}, new) for schedule in (WHEEL, ALL)]
    assert a == F(16, 1763) and b == F(560464, 61484625) and a < base < b
    print('P1: 21 standard comparisons:', base, '; changed background:', a, b)


if __name__ == '__main__':
    main()
