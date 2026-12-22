"""Dressings of rearranged masses in the lattice model of first-order gravity: exact checks.

The gauge is h(e_0) = 0, so h has six components on the cubic lattice: h_11, h_22, h_33 on sites, h_12, h_13, h_23 on
plaquettes.  s_i, b_i are the forward and backward differences, Delta_i = b_i s_i.  A function of finite support is a
dict {site: number}; a field is a dict {(component, site): number}.  Fractions only.

(i)   the fields D h, h of finite support, are exactly the functions with no monopole and no dipole: the generators,
      and the rank on a box;
(ii)  one mass moved along an axis, dressed on a ray along the axis or across it;
(iii) the curvature stays within one site of the ray and does not end;
(iv)  the closed line of the periodic lattice of 729 sites;
(v)   a recoil partner on the axis;
(vi)  the dressed detection commutes with the constraint and with the curvature off the line.
"""
from fractions import Fraction as F

import GA

AX = (0, 1, 2)
E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
PAIRS = [(0, 1), (0, 2), (1, 2)]
COMP = {(0, 0): 0, (1, 1): 1, (2, 2): 2, (0, 1): 3, (1, 0): 3, (0, 2): 4, (2, 0): 4, (1, 2): 5, (2, 1): 5}
SQ11 = GA.sig(1, 1)


def shift(x, o, sign=1, L=None):
    y = tuple(a + sign * b for a, b in zip(x, o))
    return y if L is None else tuple(c % L for c in y)


def clean(f):
    return {k: v for k, v in f.items() if v != 0}


def plus(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, 0) + v
    return clean(out)


def times(c, f):
    return clean({k: c * v for k, v in f.items()})


def fwd(i, f, L=None):
    """(s_i f)(x) = f(x + e_i) - f(x)."""
    out = {}
    for x, v in f.items():
        y = shift(x, E[i], -1, L)
        out[y] = out.get(y, 0) + v
        out[x] = out.get(x, 0) - v
    return clean(out)


def bwd(i, f, L=None):
    """(b_i f)(x) = f(x) - f(x - e_i)."""
    out = {}
    for x, v in f.items():
        y = shift(x, E[i], 1, L)
        out[x] = out.get(x, 0) + v
        out[y] = out.get(y, 0) - v
    return clean(out)


def lap1(i, f, L=None):
    return bwd(i, fwd(i, f, L), L)


def part(h, i, j):
    c = COMP[(i, j)]
    return {x: v for (cc, x), v in h.items() if cc == c}


def field(**parts):
    """field(h11={site: value}, h12=...)"""
    out = {}
    for name, f in parts.items():
        c = COMP[(int(name[1]) - 1, int(name[2]) - 1)]
        for x, v in f.items():
            out[(c, x)] = v
    return clean(out)


def D_of(h, L=None):
    """D h = 2 sum_{i<j} b_i b_j h_ij - sum_i sum_{k != i} Delta_k h_ii."""
    acc = {}
    for i, j in PAIRS:
        acc = plus(acc, times(2, bwd(i, bwd(j, part(h, i, j), L), L)))
    for i in AX:
        for k in AX:
            if k != i:
                acc = plus(acc, times(-1, lap1(k, part(h, i, i), L)))
    return acc


def curvature(h, L=None):
    out = {}
    for i in AX:
        j, k = [m for m in AX if m != i]
        g = plus(times(F(1, 2), plus(lap1(k, part(h, j, j), L), lap1(j, part(h, k, k), L))),
                 times(-1, bwd(j, bwd(k, part(h, j, k), L), L)))
        out.update({(COMP[(i, i)], x): v for x, v in g.items()})
    for i, j in PAIRS:
        k = 3 - i - j
        g = plus(times(-1, lap1(k, part(h, i, j), L)), fwd(i, bwd(k, part(h, j, k), L), L),
                 fwd(j, bwd(k, part(h, i, k), L), L), times(-1, fwd(i, fwd(j, part(h, k, k), L), L)))
        out.update({(COMP[(i, j)], x): v / 2 for x, v in g.items()})
    return clean(out)


def moments(f):
    return [sum(f.values())] + [sum(v * x[i] for x, v in f.items()) for i in AX]


def axis_field(phi):
    """h_11 = phi/2, h_22 = h_33 = -phi/2: D of it is Delta_1 phi."""
    half = times(F(1, 2), phi)
    return field(h11=half, h22=times(-1, half), h33=times(-1, half))


def dist_to_axis_ray(x, start):
    """largest coordinate distance from x to the ray {(n, 0, 0): n >= start}."""
    return max(abs(x[1]), abs(x[2]), max(0, start - x[0]))


def check_dressable_rearrangements_are_those_without_monopole_and_dipole():
    o = {(0, 0, 0): F(1)}
    ok = True
    # the generators: every b_i b_j and every Delta_i is D of a field at one site
    for i, j in PAIRS:
        h = {(COMP[(i, j)], (0, 0, 0)): F(1, 2)}
        ok = ok and D_of(h) == bwd(i, bwd(j, o))
    for i in AX:
        h = {(COMP[(m, m)], (0, 0, 0)): (F(1, 2) if m == i else F(-1, 2)) for m in AX}
        ok = ok and D_of(h) == lap1(i, o)
        # Delta_i is a shift of b_i b_i
        ok = ok and lap1(i, o) == {shift(x, E[i], -1): v for x, v in bwd(i, bwd(i, o)).items()}
    # a box of 27 sites: the fields whose D stays in the box give every function on it with the four moments zero
    box = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
    rows, images = [], 0
    for c in range(6):
        for x in box:
            im = D_of({(c, x): F(1)})
            if im and all(y in box for y in im):
                images += 1
                ok = ok and moments(im) == [0, 0, 0, 0]
                rows.append([im.get(y, F(0)) for y in box])
    ok = ok and GA.mat_rank(rows) == 23 and images == 45
    GA.check("each b_i b_j and each Delta_i at a site is D of a field at that site; on a box of 27 sites the 45 unit "
             "fields whose D stays in the box give a space of dimension 23 = 27 - 4", ok)
    return ok


def check_one_mass_moved_alone_is_dressed_on_a_ray():
    ok = True
    n = 12
    # along the axis: from 0 to d, phi = -min(x, d) for x >= 0, cut at n: the cut shows only at the far end
    for d in (1, 2, 5):
        phi = {(x, 0, 0): F(-min(x, d)) for x in range(1, n)}
        got = D_of(axis_field(phi))
        near = {x: v for x, v in got.items() if x[0] < n - 1}
        far = {x: v for x, v in got.items() if x[0] >= n - 1}
        ok = ok and near == {(d, 0, 0): 1, (0, 0, 0): -1} and far == {(n - 1, 0, 0): d, (n, 0, 0): -d}
    # across the axis: one step along the first axis, dressed on a ray along the second
    h12 = {(0, y, 0): F(-1, 2) for y in range(n)}
    got = D_of(field(h12=h12))
    ok = ok and {x: v for x, v in got.items() if x[1] < n} == {(1, 0, 0): 1, (0, 0, 0): -1}
    ok = ok and {x: v for x, v in got.items() if x[1] >= n} == {(1, n, 0): -1, (0, n, 0): 1}
    # along a path with a bend, a step back and a climb: one field at one site for each step, telescoping
    steps = [(1, 1), (1, 1), (0, 1), (2, 1), (0, -1), (0, -1), (2, -1), (1, 1), (1, 1)]
    y, f = (0, 0, 0), {}
    for j, s in steps:
        if j == 0:
            piece = axis_field({shift(y, E[0]): F(1)} if s == 1 else {y: F(-1)})
        else:
            at = y if s == 1 else shift(y, E[j], -1)
            piece = {(COMP[(0, j)], at): F(s, 2)}
        f = plus(f, times(-1, piece))
        y = shift(y, E[j], s)
    end = {y: F(1), shift(y, E[0]): F(-1)}
    ok = ok and y == (-1, 4, 0) and D_of(f) == plus({(1, 0, 0): F(1), (0, 0, 0): F(-1)}, end)
    GA.check("a mass moved by 1, 2 or 5 sites is dressed by the field with phi = -min(x, d) on the ray from the old "
             "site, and a mass moved by one site by h_12 = -1/2 on a ray across the motion; the only other value of "
             "D is at the cut", ok)
    return ok


def bianchi_and_trace_hold(c):
    """C_i[G[h]] = s_i G_ii + sum_j b_j G_ij = 0 and tr G[h] = -D[h]/2 for the unit field in component c."""
    h = {(c, (0, 0, 0)): F(1)}
    Gh = curvature(h)
    for i in AX:
        acc = fwd(i, part(Gh, i, i))
        for j in AX:
            if j != i:
                acc = plus(acc, bwd(j, part(Gh, i, j)))
        if acc != {}:
            return False
    return Gh != {} and plus(*[part(Gh, i, i) for i in AX]) == times(F(-1, 2), D_of(h))


# the 15 components of the curvature on a cross-section of the plateau for d = 2: component, offset across the ray, value
SECTION = {
    (0, (-1, 0)): F(1, 2), (0, (0, -1)): F(1, 2), (0, (0, 0)): F(-2), (0, (0, 1)): F(1, 2),
    (0, (1, 0)): F(1, 2), (1, (0, -1)): F(-1, 2), (1, (0, 0)): F(1), (1, (0, 1)): F(-1, 2),
    (2, (-1, 0)): F(-1, 2), (2, (0, 0)): F(1), (2, (1, 0)): F(-1, 2), (5, (-1, -1)): F(1, 2),
    (5, (-1, 0)): F(-1, 2), (5, (0, -1)): F(-1, 2), (5, (0, 0)): F(1, 2)}


def check_the_curvature_follows_the_ray():
    n, d = 14, 2
    phi = {(x, 0, 0): F(-min(x, d)) for x in range(1, n)}
    f = axis_field(phi)
    G = curvature(f)
    ok = all(dist_to_axis_ray(x, 1) <= 1 for (_, x) in G)

    def section(m):
        return {(c, (x[1], x[2])): v for (c, x), v in G.items() if x[0] == m}
    # the same at every site whose two neighbours along the ray lie where phi is constant: from d + 1 to n - 2
    same = [m for m in range(-n, 2 * n) if section(m) == SECTION]
    ok = ok and same == list(range(3, 13)) == list(range(d + 1, n - 1)) and len(SECTION) == 15
    ok = ok and [m for m in range(-n, 2 * n) if section(m)] == list(range(0, 15))
    # no trace on the plateau, and the pairing of the field with its curvature on a cross-section is d^2
    ok = ok and all(sum(v for (c, y), v in SECTION.items() if c in AX and y == z) == 0 for (_, z) in SECTION)
    weight = [1, 1, 1, 2, 2, 2]
    ok = ok and sum(weight[c] * f.get((c, (6,) + y), 0) * v for (c, y), v in SECTION.items()) == 4
    ok = ok and all(bianchi_and_trace_hold(c) for c in range(6))
    GA.check("the curvature of the ray's field lies within one site of the ray, repeats unchanged on 15 components of "
             "every cross-section of the plateau, and has no trace there; its pairing with the field is d^2 = 4 on each "
             "cross-section; C_i[G[h]] = 0 and tr G[h] = -D[h]/2 for the six unit fields", ok)
    return ok


def closed_line(L):
    """phi on the closed line with Delta_1 phi = delta_1 - delta_0: slope 1/L everywhere but on the link crossed."""
    return {(x, 0, 0): F((x - 1) % L, L) for x in range(L)}


def check_on_the_periodic_lattice_the_line_closes():
    L = 9
    phi = closed_line(L)
    f = axis_field(phi)
    ok = D_of(f, L) == {(1, 0, 0): 1, (0, 0, 0): -1} and len(clean(phi)) == 8 and len(f) == 24
    G = curvature(f, L)
    on = {(x[1], x[2]) for (_, x) in G}
    ok = ok and all(min(y, L - y) <= 1 and min(z, L - z) <= 1 for y, z in on)
    ok = ok and len(G) == 158 and 6 * L ** 3 == 4374
    GA.check("on the periodic lattice of 729 sites one mass moved by one site is dressed on a closed line of 9 sites "
             "(8 with a nonzero value); its curvature is nonzero on 158 of the 4374 components, all within one "
             "site of the line", ok)
    return ok


def check_a_recoil_partner_on_the_axis_makes_the_dressing_finite():
    # mass 1 goes from 0 to 2 and mass 2 from 7 to 6: the centre stays
    sigma = {(2, 0, 0): F(1), (0, 0, 0): F(-1), (6, 0, 0): F(2), (7, 0, 0): F(-2)}
    ok = moments(sigma) == [0, 0, 0, 0]
    phi = {(1, 0, 0): F(-1), (2, 0, 0): F(-2), (3, 0, 0): F(-2), (4, 0, 0): F(-2), (5, 0, 0): F(-2), (6, 0, 0): F(-2)}
    ok = ok and D_of(axis_field(phi)) == sigma
    # with the partner left in place the same segment does not close
    ok = ok and moments({(2, 0, 0): F(1), (0, 0, 0): F(-1)}) == [0, 2, 0, 0]
    GA.check("mass 1 moved by 2 and mass 2 moved by -1 on one axis are dressed on the six sites between them", ok)
    return ok


# elements of the algebra of two arrangements with Weyl operators of the field: {field key: element of Cl(1,1)}
def key(f):
    return tuple(sorted(f.items()))


def op_mul(a, b):
    out = {}
    for ka, ma in a.items():
        for kb, mb in b.items():
            k = key(plus(dict(ka), dict(kb)))
            out[k] = GA.add(out.get(k, {}), GA.mul(ma, mb, SQ11))
    return {k: m for k, m in out.items() if m}


def op_add(*xs):
    out = {}
    for a in xs:
        for k, m in a.items():
            out[k] = GA.add(out.get(k, {}), m)
    return {k: m for k, m in out.items() if m}


def bracket_with_field(linear, a):
    """[linear(h), a] for a linear functional of h: W(f) contributes linear(f)."""
    return {k: GA.scal(linear(dict(k)), m) for k, m in a.items() if linear(dict(k)) != 0}


def check_the_dressed_detection_of_one_mass_is_an_observable():
    L = 9
    f = axis_field(closed_line(L))
    e1, e2 = GA.gen(0), GA.gen(1)
    v, w = GA.scal(F(1, 2), GA.add(e1, e2)), GA.scal(F(1, 2), GA.sub(e1, e2))
    P1, P2 = GA.mul(v, w, SQ11), GA.mul(w, v, SQ11)
    ok = GA.eq(GA.add(P1, P2), GA.sc(1)) and GA.eq(GA.mul(v, v, SQ11), {})
    p, q, g = F(3, 5), F(4, 5), F(2)
    zero = key({})
    X = {key(times(g, f)): v, key(times(-g, f)): GA.neg(w)}
    U = op_add({zero: GA.sc(p)}, {k: GA.scal(q, m) for k, m in X.items()})
    Ui = op_add({zero: GA.sc(p)}, {k: GA.scal(-q, m) for k, m in X.items()})
    ok = ok and op_mul(U, Ui) == {zero: GA.sc(1)}
    O = op_mul(op_mul(Ui, {zero: P1}), U)
    bare_U = {zero: GA.add(GA.sc(p), GA.scal(q, GA.sub(v, w)))}
    new, old = {(1, 0, 0): F(1)}, {(0, 0, 0): F(1)}

    def constraint(a, s):
        """[ (D h)(s) - g rho_s , a ], rho_s = new_s P1 + old_s P2."""
        rho = {zero: GA.scal(-g, GA.add(GA.scal(new.get(s, 0), P1), GA.scal(old.get(s, 0), P2)))}
        minus = {k: GA.neg(m) for k, m in op_mul(a, rho).items()}
        return op_add(bracket_with_field(lambda h: D_of(h, L).get(s, 0), a), op_mul(rho, a), minus)
    sites = [(x, y, 0) for x in range(L) for y in range(2)]
    ok = ok and all(constraint(O, s) == {} for s in sites) and constraint(bare_U, (0, 0, 0)) != {}
    # the curvature: the commutator is g p q G[f] X, so it vanishes exactly where G[f] does
    G = curvature(f, L)
    k0 = min(G)
    value = bracket_with_field(lambda h: curvature(h, L).get(k0, 0), O)
    ok = ok and value == {k: GA.scal(g * p * q * G[k0], m) for k, m in X.items()}
    off = (0, (4, 4, 4))
    ok = ok and off not in G and bracket_with_field(lambda h: curvature(h, L).get(off, 0), O) == {}
    GA.check("the detection of one mass on two sites, dressed on the closed line, commutes with the constraint at the "
             "sites tried, the bare one does not; its commutator with a curvature component is g p q G[f] X", ok)
    return ok
