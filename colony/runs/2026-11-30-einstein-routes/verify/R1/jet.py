"""Minimal exact jet calculus on R^3 (referee R1's own route, independent of the entities' symbol engines).

A field u has jet symbols u_abc = d_x^a d_y^b d_z^c u. Densities are sympy polynomials (rational coefficients) in
jet symbols. D(i, e) is the total derivative; euler(u, L) the Euler operator; a density linear in a field u is a
total divergence iff euler(u, L) == 0.
"""
import itertools
import sympy as sp

MAXO = 7
_SYM = {}
_INFO = {}


def J(name, alpha=(0, 0, 0)):
    key = (name, tuple(alpha))
    if key not in _SYM:
        s = sp.Symbol("%s_%d%d%d" % ((name,) + tuple(alpha)))
        _SYM[key] = s
        _INFO[s] = key
    return _SYM[key]


def shift(s, i):
    name, a = _INFO[s]
    b = list(a)
    b[i] += 1
    assert sum(b) <= MAXO, "jet order exceeded"
    return J(name, b)


def D(i, e):
    e = sp.expand(e)
    out = 0
    for s in e.free_symbols:
        if s in _INFO:
            out += sp.diff(e, s) * shift(s, i)
    return sp.expand(out)


def Dmulti(alpha, e):
    for i, n in enumerate(alpha):
        for _ in range(n):
            e = D(i, e)
    return e


def euler(name, L):
    L = sp.expand(L)
    out = 0
    for s in L.free_symbols:
        if s in _INFO and _INFO[s][0] == name:
            a = _INFO[s][1]
            out += (-1) ** sum(a) * Dmulti(a, sp.diff(L, s))
    return sp.expand(out)


def subst_field(L, name, E):
    """replace the field `name` (all its jets) by the expression E (a density in other jets)."""
    L = sp.expand(L)
    rep = {}
    for s in L.free_symbols:
        if s in _INFO and _INFO[s][0] == name:
            rep[s] = Dmulti(_INFO[s][1], E)
    return sp.expand(L.xreplace(rep))


def sym_field(prefix):
    """symmetric 3x3 field: components prefix+'ij' with i <= j."""
    return [[J("%s%d%d" % (prefix, min(i, j), max(i, j))) for j in range(3)] for i in range(3)]


def comp_names(prefix):
    return ["%s%d%d" % (prefix, i, j) for i in range(3) for j in range(i, 3)]


def d(i, e):
    return D(i, e)


def degree_in(e, prefixes):
    """total degree of each term in the jets of fields whose names start with one of prefixes."""
    raise NotImplementedError


def truncate(e, names, maxdeg, var=None):
    """keep the terms of total degree <= maxdeg in the jets of the fields in `names`."""
    e = sp.expand(e)
    syms = [s for s in e.free_symbols if s in _INFO and _INFO[s][0] in names]
    if not syms:
        return e
    t = sp.Symbol("_t")
    e2 = sp.expand(e.xreplace({s: t * s for s in syms}))
    p = sp.Poly(e2, t)
    out = 0
    for (k,), c in p.terms():
        if k <= maxdeg:
            out += c
    return sp.expand(out)


def part_of_degree(e, names, k):
    e = sp.expand(e)
    syms = [s for s in e.free_symbols if s in _INFO and _INFO[s][0] in names]
    t = sp.Symbol("_t")
    e2 = sp.expand(e.xreplace({s: t * s for s in syms}))
    return sp.expand(sp.Poly(e2, t).coeff_monomial(t ** k)) if syms else (e if k == 0 else 0)
