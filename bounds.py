"""Ball Taylor proof for the coefficient of the critical matched pulse."""

import json
import re
import sys
from fractions import Fraction
from flint import arb as A, arb_series as Series, ctx

H, N = 160, 22


def shape(t):
    a = (A(2) / 5).sqrt() * (-t / 4).exp()
    return a * (1 + t / 8), a * (A(1) / 2 + t / 8)


def jet(t, state, sign):
    # Independent variable r=|time|. sign=-1 denotes the incoming branch.
    q, c = shape(t)
    u = (
        Series([A(1) / 4])
        if sign == 1
        else (c - q / 4) / (1 - q * q - 2 * c * c).sqrt()
    )
    a, b = [state[0]], [state[1]]
    for i in range(N):
        ax = sum(u[i - j] * a[j] for j in range(i + 1))
        bx = sum(u[i - j] * b[j] for j in range(i + 1))
        a.append(-sign * bx / (i + 1))
        b.append(sign * (ax - b[i] / 2 + c[i]) / (i + 1))
    return Series(a), Series(b)


def val(s, d):
    v = A(0)
    for i in reversed(range(N)):
        v = v * d + s[i]
    return v


def advance(pair, rem, d):
    y = tuple(val(s, d) + d**N * r[N] for s, r in zip(pair, rem))
    return tuple(v.mid() for v in y), sum(v.rad() for v in y)


def step(t, tc, info, sign, d):
    center, radius = info
    if not radius < A(1) / 4:
        raise ValueError("wrapping")
    y, r = advance(jet(t, center, sign), jet(tc, (A(0, 2), A(0, 2)), sign), d)
    return y, r + radius


def box(info):
    pt, r = info
    return tuple(A(x, r.upper()) for x in pt)


def cost(t, p, m):
    _, c = shape(t)
    v = t * c - (p[1] - m[1]) / 2
    return 2 * v * v


def moment(h):
    # Integral from h to infinity of r^2 c(r)^2, using incomplete Gamma.
    j = 2 * (-h / 2).exp()
    total = A(0)
    for n in range(1, 5):
        j = 2 * h**n * (-h / 2).exp() + 2 * n * j
        if n >= 2:
            total += j * {2: 16, 3: 8, 4: 1}[n] / 160
    return total


def enclosure(div=8):
    ctx.prec = 200
    ctx.cap = N + 1
    h = A(1) / div

    def point(i):
        return Series([i * h, 1])

    def cell(i):
        return Series([i * h + A(h / 2, h / 2), 1])

    n = H * div
    any_state = (A(0, 1), A(0, 1))
    earlier = [((A(0), A(0)), A(0))]
    for i in reversed(range(n)):
        earlier.append(step(point(i + 1), cell(i), earlier[-1], -1, -h))
    state = earlier[-1]
    J = A(0)
    for i in range(n):
        t = point(i)
        tc = cell(i)
        p = jet(t, box(state), 1)
        m = jet(t, box(earlier[n - i]), -1)
        pr = jet(tc, any_state, 1)
        mr = jet(tc, any_state, -1)
        b = cost(t, p, m)
        br = cost(tc, pr, mr)
        J += sum(b[j] * h ** (j + 1) / (j + 1) for j in range(N)) + br[N] * h ** (
            N + 1
        ) / (N + 1)
        state = step(t, tc, state, 1, h)
    q, c = shape(A(H))
    tail = (q * q + c * c).sqrt()
    endpoint = sum(abs(x).upper() for x in box(state))
    # Interior norm error <= tail. Exterior norm <= sum of 3 terms.
    outer = (2 * moment(A(H))).sqrt() + endpoint + tail + 2 * (A(2).sqrt() + 1) * tail
    print("finite J", J, "endpoint", endpoint, "omitted input", tail, "outer", outer)
    if not J > 1 or not outer < A(1) / 10:
        raise ValueError("insufficient precision")
    return (J.sqrt() - tail) ** 2, (J.sqrt() + tail) ** 2 + outer**2


def parse(s):
    def unique(pairs):
        if len(pairs) != len(dict(pairs)):
            raise ValueError("duplicate")
        return dict(pairs)

    d = json.loads(s, object_pairs_hook=unique)
    if (
        not isinstance(d, dict)
        or set(d) != {"pulse", "lower", "upper"}
        or d["pulse"] != "critical"
    ):
        raise ValueError("wrong pulse or fields")

    def dec(x):
        if not isinstance(x, str) or not re.fullmatch(
            r"(?:0|[1-9][0-9]?)\.[0-9]{1,18}", x
        ):
            raise ValueError("bad decimal")
        return Fraction(x)

    a, b = map(dec, (d["lower"], d["upper"]))
    if not 0 < a < b < 100:
        raise ValueError("invalid interval")
    return a, b


def verify(s, bounds):
    a, b = parse(s)
    left, r = bounds
    if not (left * a.denominator > a.numerator and r * b.denominator < b.numerator):
        raise ValueError("not enclosed")
    print("CERTIFIED for critical pulse only:", float(a), float(b))


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as f:
        data = f.read()
    parse(data)
    verify(data, enclosure())
