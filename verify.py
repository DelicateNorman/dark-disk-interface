"""Check periodic phase-gap witnesses with small exact moment corrections."""

from fractions import Fraction as Q
from math import isqrt
import json
import sys
from flint import arb as A, arb_mat as Mat, ctx

ctx.prec = 256
pi = A.pi()


def rat(x):
    assert type(x) in (str, int)
    return Q(x)


def ball(q):
    return A(q.numerator) / q.denominator


def vec(v):
    x, y = v
    return rat(x), rat(y)


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def sub(u, v):
    return u[0] - v[0], u[1] - v[1]


def edges(t):
    return zip(t, t[1:] + t[:1])


def side(p, q, r):
    return cross(sub(q, p), sub(r, p))


def clear(t, other):
    return any(all(side(p, q, r) <= 0 for r in other) for p, q in edges(t))


def on_torus(p):
    return p[0] % 1, p[1] % 1


def geometry(triangles, b):
    u, v = b
    area = Q(0)
    live = {}
    for i, t in enumerate(triangles):
        assert len(t) == 3 and side(*t) > 0
        assert all(0 <= x <= 1 for p in t for x in p)
        for s in triangles[:i]:
            assert clear(t, s) or clear(s, t)
        area += side(*t) / 2
        for p, q in edges(t):
            d = sub(q, p)
            key = on_torus(p), d
            reverse = on_torus(q), sub(p, q)
            if reverse in live:
                del live[reverse]
            else:
                assert key not in live
                live[key] = (p, q)
    length = A(0)
    for p, q in live.values():
        x, y = sub(p, q)
        length += ball(sum((x * u[i] + y * v[i]) ** 2 for i in range(2))).sqrt()
    return area, length, list(live.values())


def distance_sq(p, a, b):
    d = sub(b, a)
    s = max(Q(0), min(Q(1), dot(d, sub(p, a)) / dot(d, d)))
    w = sub(sub(p, a), (s * d[0], s * d[1]))
    return dot(w, w)


def modes(b, K):
    u, v = b
    H = dot(u, u) + dot(v, v)
    M = isqrt((K * K * H / 36).__floor__()) + 1
    result = []
    for x in range(M + 1):
        for y in range(-M, M + 1):
            if x == 0 and y <= 0:
                continue
            L = sum((x * v[i] - y * u[i]) ** 2 for i in range(2))
            norm2 = (2 * pi) ** 2 * ball(L / cross(u, v) ** 2)
            if norm2 < ball(K * K):
                result.append((x, y))
            else:
                assert norm2 > ball(K * K)
    return result


def moment(k, boundary):
    # Positive exponential via the divergence theorem.
    re, im = A(0), A(0)
    for p, q in boundary:
        u, v = dot(p, k), dot(q, k)
        weight = (
            ball(cross(k, sub(q, p))) * ball(v - u).sinc_pi() / (2 * pi * dot(k, k))
        )
        s, c = ball(u + v).sin_cos_pi()
        re += weight * s
        im -= weight * c
    return re, im


def column(p, sign, low):
    ans = [A(sign)]
    for k in low:
        s, c = ball(2 * dot(p, k)).sin_cos_pi()
        ans.extend([sign * c, sign * s])
    return ans


def certify(data):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    u, v = map(vec, data["columns"])
    det = cross(u, v)
    assert det > 0
    K = rat(data["cutoff"])
    assert K > 0
    triangles = [[vec(p) for p in t] for t in data["triangles"]]
    area, P, boundary = geometry(triangles, (u, v))
    low = modes((u, v), K)
    r = [ball(area) - 2 / (pi * A(3).sqrt())]
    for k in low:
        r.extend(moment(k, boundary))
    cols = []
    trial = []
    centers = []
    rho = rat(data["radius"])
    delta = ball(rat(data["slack"]))
    assert rho > 0 and delta > 0
    for x, y, t in data["patches"]:
        p = vec((x, y))
        assert all(rho < z < 1 - rho for z in p)
        assert all(dot(sub(p, q), sub(p, q)) > 4 * rho * rho for q in centers)
        centers.append(p)
        assert all(distance_sq(p, a, b) > rho * rho for a, b in boundary)
        inside = any(all(side(a, b, p) >= 0 for a, b in edges(t0)) for t0 in triangles)
        cols.append(column(p, -1 if inside else 1, low))
        trial.append([ball(rat(t))])
    assert len(cols) >= len(r)
    W = Mat(cols)
    V = W.transpose()
    gram = V * W
    assert gram.det() > 0
    R = W * gram.inv()
    T = Mat(trial)
    X = T - R * (Mat([[e] for e in r]) + V * T)
    for i in range(len(cols)):
        d = delta * sum(abs(R[i, j]) for j in range(len(r)))
        assert X[i, 0] > d and X[i, 0] + d < pi * ball(rho * rho)
    for k in low:
        assert (
            len(cols)
            * pi
            * ball(rho**2)
            * (2 * pi * ball(dot(k, k)).sqrt() * ball(rho))
            < delta
        )
    P += len(cols) * 2 * pi * ball(rho) * ball(dot(u, u) + dot(v, v)).sqrt()
    return low, ball(K * det) / P


if __name__ == "__main__":
    if len(sys.argv) == 3:
        ctx.prec = max(256, int(sys.argv[2]))
        pi = A.pi()
    with open(sys.argv[1]) as f:
        low, ratio = certify(json.load(f))
    print("annihilated reciprocal indices up to sign:", low)
    print("certified lower bound on K/s, rounded as an interval:", ratio)
    if ratio > pi:
        print("strict counterexample certified")
    else:
        sys.exit("No strict violation certified.")
