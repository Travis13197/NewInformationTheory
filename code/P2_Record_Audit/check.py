"""P2: exact rational retention and paired design power, not observations."""
from fractions import Fraction as F
from math import isclose
import numpy as np
from scipy.stats import binom


def power(n, direction):
    # Conditional one-sided rejection: P_{1/2}(B > cutoff | j) <= .025.
    j = np.arange(n + 1)
    cutoff = binom.ppf(.975, j, .5)
    return float(binom.pmf(j, n, .25) @ binom.sf(cutoff, j, direction))


def main():
    # The 15 Hadamard contrasts have equal audit weight. Prediction uses squared bias.
    selective = [F(0)] + [F(1)] * 14
    uniform = [F(14, 15)] * 15
    assert sum(selective) / 15 == sum(uniform) / 15 == F(14, 15)
    assert selective[0]**2 == 0 and uniform[0]**2 == F(196, 225)
    print('P2: audit=14/15; selected variance fractions: 0 and 196/225')
    for n, expected in [(473, .88332272), (499, .90033844)]:
        null, alternative = power(n, .5), power(n, 259 / 400)
        assert null <= .025 and isclose(alternative, expected, abs_tol=1e-7)
        print(f'n={n} null={null:.6f} power={alternative:.6f}')


if __name__ == '__main__':
    main()
