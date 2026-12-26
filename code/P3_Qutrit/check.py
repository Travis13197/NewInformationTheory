"""P3: qutrit endpoints, finite curve comparison and signed-mean check."""
import numpy as np


def endpoint(x):
    m = np.array([1/6, 1/3, 1/2])
    a, b = np.sqrt(x), 1j * np.sqrt(1/12 - 2*x)
    d = np.array([[0, a, b], [a, 0, a], [-b, a, 0]])
    plus, minus = np.diag(m) + d, np.diag(m) - d
    for rho in (plus, minus):
        assert np.linalg.eigvalsh(rho).min() > -1e-12 and np.isclose(rho.trace(), 1)
    s = np.linspace(-1, 1, 1001)
    curve = np.abs(np.linalg.eigvalsh(s[:, None, None] * np.diag(m) + d)).sum(axis=1)
    # Solve (mL+Lm)/2 = D in the eigenbasis of m.
    L = 2*d / (m[:, None] + m[None, :])
    gain = float(np.trace(np.diag(m) @ L @ L).real / 4)
    c2 = float(np.trace(plus @ minus @ plus @ minus).real)
    assert np.isclose(gain, 41/360 + 9*c2/20)
    return curve, gain


def main():
    u, g0 = endpoint(0)
    v, g1 = endpoint(1/24)
    assert np.max(np.abs(u-v)) < 1e-12
    assert np.allclose([g0, g1, (g1-g0)/2], [1/8, 2/15, 1/240])
    print(f'P3: 1001 points agree to 1e-12; gains={g0:.9f}, {g1:.9f}; radius={(g1-g0)/2:.9f}')


if __name__ == '__main__':
    main()
