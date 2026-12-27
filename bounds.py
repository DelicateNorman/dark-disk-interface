"""Identities, rational bounds and numerical margins for the three estimates."""

import sympy as s
import numpy as np
from scipy.integrate import quad
from scipy.special import j0, j1
from math import pi

r, k, z = s.symbols("r k z", positive=True)
R = s.Rational
weight = -r * s.cos(r) / 2
assert s.integrate(weight, (r, 0, s.pi)) == 1
assert s.integrate(weight * r, (r, 0, s.pi)) == s.pi
w = s.integrate(weight * s.sin(k * r) / (k * r), (r, 0, s.pi), conds="none")
assert s.trigsimp(w - (1 + s.cos(s.pi * k)) / (2 * (1 - k**2))) == 0
assert s.limit(w, k, 1) == 0
for q in (0.23, 1, 1.02, 1.5, 2, 3, 3.0004, 5, 8.14, 27.7):
    # Integrate the three-dimensional sinc and the one-coordinate marginal separately.
    y = quad(lambda x: -x * np.cos(x) * np.sinc(q * x / pi) / 2, 0, pi, epsabs=2e-14)[0]
    v = quad(lambda x: np.sin(x) * np.cos(q * x) / 2, 0, pi, epsabs=2e-14)[0]
    assert abs(y - v) < 1e-13
    if q >= 1:
        assert y < 1e-14
print("signed kernel, normalization and projection: OK")
a = 2 / s.sqrt(3) / s.pi
area = s.sqrt(3) / 2
assert s.simplify(s.pi * (1 / s.pi) ** 2 / area - a) == 0
assert s.simplify(4 * s.pi / s.sqrt(3) * area / 2 - s.pi) == 0
print(
    "fill, lower relative perimeter, upper gap ratio:",
    *(s.N(t, 14) for t in [a, 4 * a * (1 - a), s.pi / (4 * a * (1 - a))]),
)
j = 1 - z + z**2 / 4 - z**3 / 36
h = 1 - z / 2 + z**2 / 12 - z**3 / 144
assert h.subs(z, R(4, 3)) > R(1, 3)
poly = s.cancel(144 * (j + (2 * z - 1) * h - z / 2) / z)
assert s.expand(poly - 144 + 120 * z - 21 * z**2 + 2 * z**3) == 0
assert 42 * R(4, 3) < 120 and poly.subs(z, R(4, 3)) > 0
assert s.expand(j + (2 * z - 1) - z / 2 - z * (-(z**2) + 9 * z + 18) / 36) == 0
assert R(2, 3) / (1 - R(4, 27)) < 1
print("Bessel bounds and tail: OK")
eps = R(1, 100000)
assert (4 / s.sqrt(6)) * (R(1, 3)) * s.sqrt(3) / (6 * s.sqrt(2)) > R(1, 10)
assert 16 * (R(8, 9) + 1 / s.sqrt(3)) / (1 - (16 * 99 + 35) * eps) < 25
assert R(8, 9) + 99 * eps * 25 < R(92, 100)
assert 1 - R(92, 100) ** 2 > R(15, 100)
assert (1 + R(15, 100) / 625) / (1 + 2 * eps) > 1 + R(2, 10000)
print("coercivity constants: OK")

# Independently sample the barycentric estimates, including edges and thin triangles.
margins = []
smallest = []
for i in range(121):
    for b in range(121 - i):
        alpha = np.array([120 - i - b, i, b]) / 120.0
        if max(alpha) == 1:
            continue
        corner = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, np.sqrt(0.75)]])
        p = alpha @ corner - corner
        x = 4 / np.sqrt(3) * np.linalg.norm(p, axis=1)
        h = 2 * j1(x) / x
        # Cauchy-Schwarz norm of the angular tail evaluated via Parseval.
        tail = np.sqrt(np.maximum(0, 1 - j0(x) ** 2 - 2 * j1(x) ** 2) / 3)
        margins.append(np.sum(alpha * (j0(x) - tail) / h))
        pair = np.delete(p * (4 / np.sqrt(6) * h[:, None]), np.argmax(alpha), axis=0)
        smallest.append(np.min(np.linalg.svd(pair, compute_uv=False)))
assert min(margins) > 1 / 9 and min(smallest) > 0.1
print(
    "sampled frequency triangles", len(margins), "margins", min(margins), min(smallest)
)
