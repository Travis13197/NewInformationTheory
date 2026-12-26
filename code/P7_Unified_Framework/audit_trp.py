# -*- coding: utf-8 -*-
"""TRP v2.3 finite counterexamples and consistency checks.
This checks the stated posteriors, rankings, restricted-reference blind swap,
and probability-rule compositions. It does not prove general theorems.
Run: python -X utf8 audit_trp.py
"""
from math import log2
import numpy as np


def h2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def values(a):
    a = np.asarray(a, dtype=float)
    assert len(a) == 6 and np.all((0 <= a) & (a <= 1))
    mu = float(np.mean(a))
    G = float(np.mean((a - mu) ** 2))
    g = h2(mu) - float(np.mean([h2(x) for x in a]))
    return G, g


def blind_exposure(q, a, classes):
    """An allowed deterministic permutation witness: preserve q and class."""
    q, a, classes = map(np.asarray, (q, a, classes))
    m = len(q)
    assert np.isclose(q.sum(), 1) and np.all(q > 0)
    # K(y,z): source y is replaced by output z.
    K = np.zeros((m, m))
    for cls in np.unique(classes):
        idx = np.flatnonzero(classes == cls)
        # Reverse the ordered posterior list within each uniformly weighted class.
        # In this example this is a class-preserving maximizing witness.
        for j, y in enumerate(idx):
            z = idx[-1 - j]
            K[y, z] = 1
    assert np.allclose(K.sum(axis=1), 1)
    assert np.allclose(q @ K, q)  # uniform weights inside each class here
    joint = q[:, None] * K
    # TV between (X,Z) and (X,Y), where rows are old y and columns are labels.
    Jxy = np.zeros((2, m))
    Jxz = np.zeros((2, m))
    for y in range(m):
        Jxy[1, y] += q[y] * a[y]
        Jxy[0, y] += q[y] * (1 - a[y])
        for z in range(m):
            Jxz[1, z] += joint[y, z] * a[y]
            Jxz[0, z] += joint[y, z] * a[y] * 0 + joint[y, z] * (1 - a[y])
    # Each joint law is (X, output); original law uses Y as name.
    return 0.5 * np.abs(Jxy - Jxz).sum()


def main():
    A = (.2, .2, .2, .8, .8, .8)
    B = (0., 1., .5, .5, .5, .5)
    GA, gA = values(A)
    GB, gB = values(B)
    assert GA > GB and gA < gB
    assert abs(GA - .09) < 1e-12 and abs(GB - 1/12) < 1e-12
    assert abs(gA - (1-h2(.2))) < 1e-12 and abs(gB - 1/3) < 1e-12
    print('Two-value rank reversal:')
    print(f'  A: G={GA:.9f}, g={gA:.9f} bit')
    print(f'  B: G={GB:.9f}, g={gB:.9f} bit')
    print('  conclusion: no single strictly order-preserving scalar can retain both strict rankings.')

    # Small finite restricted example. All q are uniform within old classes.
    q = np.array([.125] * 8)
    classes = np.array([0,0,0,0,1,1,1,1])
    a = np.array([0., .25, .75, 1., 0., .25, .75, 1.])
    med = .5
    omega_mid = 2 * np.mean(np.abs(a - med))
    omega_wit = blind_exposure(q, a, classes)
    assert abs(omega_mid - omega_wit) < 1e-12
    print('Restricted blind-swap witness:')
    print(f'  median formula={omega_mid:.9f}, explicit class-preserving permutation TV={omega_wit:.9f}')

    # The hierarchy cannot be reversed: strengthening the accepted target
    # narrows a feasible price set, but changing the free-operation class is distinct.
    accepted_loose = {'a', 'b', 'c'}
    accepted_strict = {'a'}
    costs = {'a': (1,2), 'b': (0,1), 'c': (2,0)}
    P_loose = {c for c in costs if c in accepted_loose}
    P_strict = {c for c in costs if c in accepted_strict}
    assert P_strict <= P_loose
    # Widened protocol may add a cheaper conversion: set inclusion can reverse.
    free_old = {'identity'}
    free_new = {'identity', 'communicate'}
    feasible_old = {'identity'}
    feasible_new = {'identity', 'communicate'}
    assert feasible_old <= feasible_new and len(feasible_new) >= len(feasible_old)
    print('Price-set nesting: stricter target narrows a fixed protocol set; adding operations can enlarge it.')
    print('Finite checks passed; no proof of TRP completeness or cross-resource equivalence.')


if __name__ == '__main__':
    main()
