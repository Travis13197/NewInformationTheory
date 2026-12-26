"""P6: four-reading value reversal and a visible-law one-flip diagnostic."""
from collections import Counter
from math import isclose, log2, sqrt
import numpy as np
from scipy.stats import binom


def entropy(weights):
    return -sum(p * log2(p) for p in weights if p > 0)


def compare(values):
    assert isclose(sum(values) / len(values), 0.5)
    rate = entropy(count / len(values) for count in Counter(values).values())
    value = 1 - sum(entropy((x, 1 - x)) for x in values) / len(values)
    return rate, value


def main():
    first = compare([0, 0, 1, 1])
    second = compare([0.3, 0.4, 0.6, 0.7])
    assert first == (1, 1)
    assert second[0] == 2 and isclose(second[1], 0.0738792531573)
    print(f'P6 value reversal: {first}; ({second[0]}, {second[1]:.8f})')

    p = 0.25
    print('One random flip: visible joint-law TV tends to zero; exact label match stays zero.')
    for n in (16, 64, 256, 1024):
        k = np.arange(n + 1)
        ratio = k / n * (1 - p) / p + (1 - k / n) * p / (1 - p)
        ideal = binom.pmf(k, n, p)
        distance = float(ideal @ np.abs(ratio - 1) / 2)
        bound = abs(1 - 2 * p) / (2 * sqrt(n * p * (1 - p)))
        assert isclose(float(ideal @ ratio), 1, abs_tol=1e-12)
        assert 0 < distance <= bound + 1e-12
        print(f'  n={n}: visible TV={distance:.8f}; upper bound={bound:.8f}; exact-label-match=0')


if __name__ == '__main__':
    main()
