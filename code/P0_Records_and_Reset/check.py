"""P0: exact enumeration of the two-bit coordinate lottery, v=1/2."""
from fractions import Fraction as F
from itertools import product
from math import isclose, log2


def main():
    blind = stored = full = F(0)
    for bits in product((0, 1), repeat=2):
        for query in (0, 1):
            # The real event uses independent noise. Its probability is 1/4 or 3/4.
            q = F(1 + 2 * bits[query], 4)
            sample = F(0)
            for index in (0, 1):
                hit = index == query
                sample += (bits[index] if hit else F(1, 2)) / F(2)
                prediction = q if hit else F(1, 2)
                noise = q * (1 - q)
                blind += (noise + (q - F(1, 2))**2) / 16
                stored += (noise + (q - prediction)**2) / 16
                full += noise / 16
            assert sample == q
    assert (blind, stored, full) == (F(8, 32), F(7, 32), F(6, 32))
    gain = (1 + .75 * log2(.75) + .25 * log2(.25)) / 2
    assert isclose(gain, 0.09436093777043)
    print('P0: all 8 sampling laws match; Brier (blind, one bit, both):',
          blind, stored, full, f'log gain={gain:.8f} bit')


if __name__ == '__main__':
    main()
