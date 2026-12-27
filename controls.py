"""Independent checks and deliberately damaged certificates."""

from copy import deepcopy
from verify import Q, A, pi, certify, geometry, moment, modes, vec, ball, json
from flint import acb


def segment(k, left, r):
    if k == 0:
        return acb(ball(r - left))
    u = acb(0, 2 * pi * k)
    return ((u * ball(r)).exp() - (u * ball(left)).exp()) / u


def reject(name, f):
    bad = deepcopy(example)
    f(bad)
    try:
        certify(bad)
    except AssertionError:
        print(name, "rejected")
    else:
        raise RuntimeError(name)


with open("calibration.json") as src:
    example = json.load(src)
low, score = certify(example)
assert low == [(1, 0)] and A("3.14149") < score < pi
print("calibration, below pi:", score.str(14))
reject("next peak included", lambda d: d.update(cutoff="3.15"))
reject("wrong ordering", lambda d: d["triangles"][0].reverse())
reject("overlap", lambda d: d["triangles"].append(d["triangles"][0]))
reject("overlapping patches", lambda d: d["patches"].append(d["patches"][1]))
reject("boundary patch", lambda d: d["patches"][2].__setitem__(0, "1/2"))
reject("uncertified moments", lambda d: d.update(slack="1/10000000000000000000000"))
reject("infeasible correction", lambda d: d.update(radius="1/100000000"))
reject(
    "singular frame",
    lambda d: d["patches"].__setitem__(
        slice(None), [["1/4", str(j) + "/8", "1/100000000000000"] for j in range(1, 6)]
    ),
)
reject("missing second strip", lambda d: d.update(triangles=d["triangles"][:2]))
a, b, c, d = Q(1, 7), Q(2, 3), Q(2, 9), Q(8, 9)
p, q, r, t = (a, c), (b, c), (b, d), (a, d)
ar, P, B = geometry([[p, q, r], [r, t, p]], (vec([1, 0]), vec([0, 1])))
assert ar == (b - a) * (d - c) and P.overlaps(2 * ball(b - a + d - c))
for x in range(-5, 6):
    for y in range(-5, 6):
        if (x, y) != (0, 0):
            exact = segment(x, a, b) * segment(y, c, d)
            value = acb(*moment((x, y), B))
            assert value.overlaps(exact) and value.rad() < A("1e-60")
print("120 independent rectangle integrals")
u, v = vec([2, 1]), vec(["1/2", 4])
indices = modes((u, v), Q(14))
# Use the explicit inverse transpose instead of the general routine.
plain = [
    (i, j)
    for i in range(80)
    for j in range(-80, 80)
    if (i > 0 or j > 0)
    and (2 * pi) ** 2
    * ball(((4 * i - j) ** 2 + (2 * j - Q(i, 2)) ** 2) / Q(15, 2) ** 2)
    < 196
]
assert plain == indices
print(len(indices), "oblique reciprocal representatives")
