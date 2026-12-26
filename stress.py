"""Exploratory signed and asymmetric matched profiles, with grid feasibility checks."""

import numpy as np
from scipy.integrate import simpson


def fast(t):
    r = np.abs(t)
    a = np.sqrt(0.4) * np.exp(-r / 4)
    q = a * (1 + r / 8)
    c = a * (0.5 + r / 8)
    d = -np.sign(t) * a * r / 32
    s = q * q + c * c
    return c, d, np.where(t < 0, 1 - s, s), np.where(t > 0, 1 - s, s)


def odd(t, b):
    x = np.abs(t) / b
    a = np.sqrt(2 / b) * np.exp(-x)
    s = (0.5 + x + x * x) * np.exp(-2 * x)
    return (
        np.sign(t) * a * x,
        a * (1 - x) / b,
        np.where(t < 0, 1 - s, s),
        np.where(t > 0, 1 - s, s),
    )


def mix(t, eta, dist):
    f, d, s, left = fast(t + eta * dist)
    g, e, r, m = fast(t - (1 - eta) * dist)
    v = np.hypot(np.sqrt(1 - eta) * f, np.sqrt(eta) * g)
    return (
        v,
        ((1 - eta) * d * f + eta * e * g) / v,
        (1 - eta) * s + eta * r,
        (1 - eta) * left + eta * m,
    )


def response(c, u, h):
    a = b = 0.0
    values = [0.0]
    for i in range(0, len(c) - 2, 2):
        # Step length 2h; controls sampled at both ends and midpoint.
        def rhs(j, x, y):
            return -u[j] * y, u[j] * x - y / 2 + c[j]

        k, ell = rhs(i, a, b)
        m, n = rhs(i + 1, a + h * k, b + h * ell)
        p, q = rhs(i + 1, a + h * m, b + h * n)
        r, s = rhs(i + 2, a + 2 * h * p, b + 2 * h * q)
        a += h * (k + 2 * m + 2 * p + r) / 3
        b += h * (ell + 2 * n + 2 * q + s) / 3
        values.append(b)
    return np.array(values)


def trial(t, data):
    h = t[1] - t[0]
    f, d, s, left = data
    u = (f / 2 + d) / np.sqrt(s - f * f)
    v = (f / 2 - d) / np.sqrt(left - f * f)
    cap = max(np.max(abs(u)), np.max(abs(v)))
    if not cap <= 0.250000001:
        return cap, None
    z = response(f, u, h)
    y = response(f[::-1], v[::-1], h)[::-1]
    t = t[::2]
    f = f[::2]
    assert abs(simpson(f * f, x=t) - 1) < 2.0e-7
    assert abs(simpson(t * f * f, x=t)) < 1.0e-7
    return cap, simpson((t * f - (z - y) / 2) ** 2, x=t)


if __name__ == "__main__":
    for n in (8000, 16000):
        t = np.linspace(-160, 160, 2 * n + 1)
        for name, data in (
            [("fast", fast(t))]
            + [(f"odd {b}", odd(t, b)) for b in [4, 6, 8]]
            + [
                (f"mixture {a},{b}", mix(t, a, b))
                for a in [0.2, 0.5]
                for b in [0.2, 2.0, 6.0]
            ]
        ):
            cap, j = trial(t, data)
            print(n, name, "grid cap", round(cap, 8), "J", j)
