"""P4 Theorem 2: lossless half turn, three saved outcomes, deterministic bins."""
from math import cos, isclose, pi, sqrt


def main():
    r, v, f = .8, .75, .9
    early = r*r * v*v * f*(1-f)
    assert isclose(early, .0324)
    for m, expected in [(1, 0), (2, .25), (4, (2+sqrt(2))/8)]:
        ratio = cos(pi/(2*m))**2 / 2
        assert isclose(ratio, expected, abs_tol=1e-14)
        print(f'P4: bins={m} ratio={ratio:.6f} gain={early*ratio:.8f}')
    print(f'limit={early/2:.8f} early={early:.8f}')
    # The separate damped example in Table 1 has gamma*T=ln(2).
    damped_early = early / 4
    assert isclose(damped_early / (1 + .5), .0054)


if __name__ == '__main__':
    main()
