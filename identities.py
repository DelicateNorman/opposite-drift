"""Exact checks on the critical branch and the cone constraint."""
import sympy as sp

t = sp.symbols("t", nonnegative=True)
a = sp.sqrt(sp.Rational(2, 5)) * sp.exp(-t / 4)
q, c = a * (1 + t / 8), a * (sp.Rational(1, 2) + t / 8)
p2 = 1 - q**2 - 2 * c**2
m = c - q / 4
checks = [
    sp.diff(q, t) + c / 4,
    sp.diff(c, t) + c / 2 - q / 4,
    sp.diff(p2, t) - 2 * c * m,
    sp.diff(p2 / 16 - m**2, t) - m * (c - q / 2),
    (p2 / 16 - m**2).subs(t, 0),
    2 * sp.integrate(c**2, (t, 0, sp.oo)) - 1,
    2 * sp.integrate(t**2 * c**2, (t, 0, sp.oo)) - sp.Rational(112, 5),
    sp.limit(sp.exp(t / 2) * (q**2 + c**2) / 2 / t**2, t, sp.oo) - sp.Rational(1, 160),
]
assert all(sp.simplify(v) == 0 for v in checks)
print(len(checks), "identities verified")
