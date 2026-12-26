"""Independent integration in the physical frame: both cavities and the final output port."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_hermitenorm


def pulse(t):
    if t >= 0:
        return 0.25
    a = np.exp(t / 4) * np.sqrt(0.4)
    q = a * (1 - t / 8)
    c = a * (0.5 - t / 8)
    return (c - q / 4) / np.sqrt(1 - q * q - 2 * c * c)


def run(sigma, h=100):
    # Simultaneous Gauss-Hermite nodes for a single static Gaussian offset.
    x, w = roots_hermitenorm(20)
    w = w / w.sum()
    d = 1j * sigma * x
    init = np.zeros((5, len(w)), complex)
    init[0] = 1

    def rhs(t, y):
        q, c, r, b, _ = y.reshape(init.shape)
        u, v = pulse(t), pulse(-t)
        return np.array(
            [
                -d * q - u * c,
                u * q - c / 2,
                d * r + v * b,
                c - b / 2 - v * r,
                abs(c - b) ** 2,
            ]
        ).ravel()

    y = init.ravel()
    for interval in [(-h, 0), (0, h)]:
        s = solve_ivp(
            rhs, interval, y, method="DOP853", rtol=2e-12, atol=1.0e-16, max_step=0.28
        )
        assert s.success
        y = s.y[:, -1]
    q, c, r, b, lost = y.reshape(init.shape)
    leakage = abs(q) ** 2 + abs(c) ** 2 + abs(b) ** 2 + lost.real
    assert np.max(abs(leakage + abs(r) ** 2 - 1)) < 2e-11
    stable = w @ (leakage + abs(1 - r) ** 2) / 4
    assert abs(stable - w @ (1 - r.real) / 2) < 1e-11
    return stable


if __name__ == "__main__":
    for s in [1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
        val = run(s) / s**2
        print(f"sigma {s:g}, E/sigma^2 {val:.10f}")
    assert abs(val - 29.44979556) < 3e-6
