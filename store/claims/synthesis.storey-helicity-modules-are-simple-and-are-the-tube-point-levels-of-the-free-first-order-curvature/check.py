"""The storey's helicity modules and the tube-point levels of the free first-order curvature: exact checks.

Storey side. Monomials a1^k1 a2^k2 b1^k3 b2^k4 in the creation elements of the four oscillators of the stored
model (a: the oscillators whose annihilators are the components along the positive plane of the invariant form;
b: the other two). Helicity s = (Na - Nb)/2, level n = min(Na, Nb), energy |s| + 1 + n. Lowering operators
d/da_i d/db_j, raising operators a_i b_j.

Dictionary. Cl(2,4) with e0, e1, e2, e3, nu, e_- (squares + - - - + -), n_inf = nu + e_-, n_0 = (nu - e_-)/2.
    lambda(a n_inf / 2) = P_a,  lambda(-a n_0) = K_a,  lambda(nu e_- / 2) = D,  lambda(-B/2) = M_B
is a homomorphism for the commutator AB - BA, Z/2 = e0 nu / 2 goes to H = (P_e0 - K_e0)/2, and
e_j e_- goes to P_ej + K_ej.

Field side. Cl(1,3), the constructions of the tube-point theorem: fields are lists of bivector-valued
polynomials (three entries W(s_j) at helicity two, one at helicity one), P_a = -a.d, D = x.d + w,
M_B = -rho(B) + (B.x).d, K_a = -Q(x) a.d + 2 (a.x)(x.d + w) - 2 rho(x ^ a), C_t = T_t K_2 T_{-t/2}.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

import GA
from GA import add, mul, scal, sub
from tp_premise import premise

TUBE_ID = ("synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-"
           "point")
CURV_ID = ("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-"
           "null-momentum")
STOREY_ID = "synthesis.attachment-conformal-energy-is-generated-by-z"

S = GA.sig(1, 3)
ETA = (1, -1, -1, -1)
E = [GA.gen(i) for i in range(4)]
REC = [scal(ETA[i], E[i]) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
ONE = GA.sc(1)
SIG = [mul(E[j], E[0], S) for j in (1, 2, 3)]
HALF = F(1, 2)
Z4 = (0, 0, 0, 0)
UNIT = [tuple(1 if i == j else 0 for i in range(4)) for j in range(4)]
FRAME = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]


# ---------------------------------------------------------------------------------------------------------
# field side: multivector-valued polynomials and the operators of the tube-point theorem (same constructions)
# ---------------------------------------------------------------------------------------------------------

def clean(p):
    out = {}
    for e, c in p.items():
        c = {b: v for b, v in c.items() if v != 0}
        if c:
            out[e] = c
    return out


def padd(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = add(out[e], c) if e in out else c
    return clean(out)


def pscal(a, p):
    return clean({e: scal(a, c) for e, c in p.items()})


def psub(p, q):
    return padd(p, pscal(-1, q))


def pmul(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            c = mul(c1, c2, S)
            out[e] = add(out[e], c) if e in out else c
    return clean(out)


def pder(p, mu):
    out = {}
    for e, c in p.items():
        if e[mu]:
            e2 = tuple(x - (1 if i == mu else 0) for i, x in enumerate(e))
            out[e2] = scal(e[mu], c)
    return clean(out)


def const(c):
    return {Z4: c}


def coord(mu):
    return {UNIT[mu]: ONE}


XV = padd(*[{UNIT[mu]: E[mu]} for mu in range(4)])                    # the position vector x
QP = padd(*[{tuple(2 * u for u in UNIT[mu]): GA.sc(ETA[mu])} for mu in range(4)])   # Q(x)



def adot_x(a):
    return padd(*[{UNIT[mu]: GA.sc(F(a[mu]) * ETA[mu])} for mu in range(4) if a[mu]])


def vec(a):
    return add(*[scal(F(a[mu]), E[mu]) for mu in range(4)])


def ddir(p, a):
    return padd(*[pscal(F(a[mu]), pder(p, mu)) for mu in range(4) if a[mu]])


def euler(p):
    return padd(*[pmul(coord(mu), pder(p, mu)) for mu in range(4)])


def ppow(p, n):
    out = const(ONE)
    for _ in range(n):
        out = pmul(out, p)
    return out


def pcomm(p, q):
    return pscal(HALF, psub(pmul(p, q), pmul(q, p)))


def grade_part(c, g):
    return {b: v for b, v in c.items() if len(b) == g}


def pair_coeff(i, p):
    """(s_i | value) = <s_i v>_0 + <s_i v>_4, coefficient by coefficient: a polynomial with values in span{1, I4}."""
    out = {}
    for e, c in p.items():
        z = mul(SIG[i], c, S)
        out[e] = add(grade_part(z, 0), grade_part(z, 4))
    return clean(out)


def fmap(f, W):
    return [f(c) for c in W]


def fadd(*Ws):
    return [padd(*cs) for cs in zip(*Ws)]


def fsub(W, V):
    return [psub(a, b) for a, b in zip(W, V)]


def fscal(a, W):
    return [pscal(a, c) for c in W]


def fpmul(p, W):
    """Multiplication by a polynomial with values in span{1, I4}."""
    return [pmul(p, c) for c in W]


def fzero(W):
    return all(not c for c in W)


def apply_map(W, b):
    """W(b) for a bivector-valued polynomial b, W commuting with I4."""
    return padd(*[pmul(pair_coeff(i, b), W[i]) for i in range(3)])


def rho(B, W):
    """rho(B) for a bivector-valued polynomial B."""
    if len(W) == 1:
        return [pcomm(B, W[0])]
    return [psub(pcomm(B, W[j]), apply_map(W, pcomm(B, const(SIG[j])))) for j in range(3)]


def Nmap(W):
    if len(W) == 1:
        return [pmul(pmul(XV, W[0]), XV)]
    return [pmul(pmul(XV, apply_map(W, pmul(pmul(XV, const(SIG[j])), XV))), XV) for j in range(3)]


def weight(W):
    return 2 if len(W) == 1 else 3


def P(a, W):
    return fscal(-1, fmap(lambda c: ddir(c, a), W))


def Dil(W):
    return fadd(fmap(euler, W), fscal(weight(W), W))


def K(a, W):
    xa = pscal(HALF, psub(pmul(XV, const(vec(a))), pmul(const(vec(a)), XV)))     # x ^ a
    t1 = fpmul(pscal(-1, QP), fmap(lambda c: ddir(c, a), W))
    t2 = fpmul(pscal(2, adot_x(a)), Dil(W))
    return fadd(t1, t2, fscal(-2, rho(xa, W)))


def Mrot(B, W):
    """Generator of the rotor action for a constant bivector B."""
    Bx = pscal(HALF, psub(pmul(const(B), XV), pmul(XV, const(B))))              # B . x, a vector field
    orb = []
    for c in W:
        terms = []
        for mu in range(4):
            comp = clean({e: {(): GA.dot(v, REC[mu], S)} for e, v in Bx.items()})   # (B.x)^mu
            terms.append(pmul(comp, pder(c, mu)))
        orb.append(padd(*terms))
    return fadd(fscal(-1, rho(const(B), W)), orb)


def grad(W):
    return [padd(*[pmul(const(REC[mu]), pder(c, mu)) for mu in range(4)]) for c in W]


def monomials(n):
    out = []
    for combo in combinations_with_replacement(range(4), n):
        e = [0, 0, 0, 0]
        for i in combo:
            e[i] += 1
        out.append(tuple(e))
    return out


def value_basis(s):
    """Real basis of the values: bivectors (s = 1), or the free curvatures as triples (s = 2)."""
    if s == 1:
        return [[const(b)] for b in SIG] + [[const(mul(I4, b, S))] for b in SIG]
    mats = []
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        m = [[0] * 3 for _ in range(3)]
        m[i][j] = m[j][i] = 1
        mats.append(m)
    mats.append([[1, 0, 0], [0, -1, 0], [0, 0, 0]])
    mats.append([[0, 0, 0], [0, 1, 0], [0, 0, -1]])
    out = []
    for unit in (ONE, I4):
        for m in mats:
            out.append([const(add(*[scal(m[i][j], mul(unit, SIG[i], S)) for i in range(3)] + [{}]))
                        for j in range(3)])
    return out


def general_values(s):
    """Values not restricted to the free curvatures: every map commuting with I4 (s = 2)."""
    if s == 1:
        return value_basis(1)
    out = []
    for unit in (ONE, I4):
        for i in range(3):
            for j in range(3):
                out.append([const(mul(unit, SIG[i], S)) if jj == j else {} for jj in range(3)])
    return out


def flat(W, exps):
    """Coordinates of a field on the monomials exps and the six blades, entry by entry."""
    row = []
    for c in W:
        for e in exps:
            v = c.get(e, {})
            for b in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
                row.append(v.get(b, F(0)))
    return row


def kernel(rows, ncols):
    """Basis of the null space of a rational matrix given by rows."""
    m = [list(r) for r in rows]
    piv_cols = []
    r = 0
    for col in range(ncols):
        piv = next((i for i in range(r, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][col]
        m[r] = [a / pv for a in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col] != 0:
                f = m[i][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        piv_cols.append(col)
        r += 1
        if r == len(m):
            break
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [F(0)] * ncols
        v[fc] = F(1)
        for i, pc in enumerate(piv_cols):
            v[pc] = -m[i][fc]
        basis.append(v)
    return basis


_SOL = {}



def solutions(s, n):
    """A real basis of the homogeneous polynomial solutions of degree n of grad W(B) = 0 (helicity s)."""
    if (s, n) in _SOL:
        return _SOL[(s, n)]
    vals = value_basis(s)
    exps = monomials(n)
    unknowns = [fpmul({e: ONE}, v) for e in exps for v in vals]
    eq_exps = monomials(n - 1) if n else []
    odd = [(0,), (1,), (2,), (3,), (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    if n == 0:
        basis = unknowns
    else:
        cols = []
        for u in unknowns:
            g = grad(u)
            col = []
            for c in g:
                for e in eq_exps:
                    v = c.get(e, {})
                    col.extend(v.get(b, F(0)) for b in odd)
            cols.append(col)
        rows = [[cols[j][i] for j in range(len(cols))] for i in range(len(cols[0]))]
        basis = []
        for v in kernel(rows, len(unknowns)):
            basis.append(fadd(*[fscal(c, u) for c, u in zip(v, unknowns) if c != 0]))
    _SOL[(s, n)] = basis
    return basis


def shift_time(p, t):
    """p(x - t e0) for t a number of span{1, I4}."""
    out = {}
    x0mt = padd(coord(0), const(scal(-1, t)))
    powers = [const(ONE)]
    for e, c in p.items():
        while len(powers) <= e[0]:
            powers.append(pmul(powers[-1], x0mt))
        rest = {(0,) + e[1:]: c}
        out = padd(out, pmul(powers[e[0]], rest))
    return out


def cayley(p_field, n, sgn):
    """C p = T(t e0) K_2 T(-t e0 / 2) p for t = sgn I4: numerator, q and the exponent 2w - 1 + n."""
    w = weight(p_field)
    t = scal(sgn, I4)
    ps = fmap(lambda c: shift_time(c, scal(-HALF, t)), p_field)
    num = [dict() for _ in ps]
    for d in range(n + 1):
        part = [clean({e: c for e, c in comp.items() if sum(e) == d}) for comp in ps]
        if fzero(part):
            continue
        num = fadd(num, fpmul(ppow(QP, n - d), Nmap(part)))
    num = fmap(lambda c: shift_time(c, t), num)
    return num, shift_time(QP, t), 2 * w - 1 + n


def dagger(b):
    """A^dagger = e0 rev(A) e0 on a bivector: fixes e_j e0, reverses I4 e_j e0."""
    return mul(mul(E[0], GA.reverse(b), S), E[0], S)


def h0(V, W):
    """Hermitian form on constant values, antilinear in V for the unit I4: a number of span{1, I4}."""
    tot = {}
    for a, b in zip(V, W):
        va, vb = a.get(Z4, {}), b.get(Z4, {})
        if len(V) == 1:
            z = mul(dagger(va), vb, S)
            tot = add(tot, grade_part(z, 0), grade_part(z, 4))
        else:
            for i in range(3):
                ca = pair_coeff(i, {Z4: va}).get(Z4, {})
                cb = pair_coeff(i, {Z4: vb}).get(Z4, {})
                cbar = add(grade_part(ca, 0), scal(-1, grade_part(ca, 4)))
                tot = add(tot, mul(cbar, cb, S))
    return tot


def bar(a):
    """e0 a e0: the time component kept, the space components reversed."""
    return (a[0], -a[1], -a[2], -a[3])


def scalar_part(z):
    return z.get((), F(0))


def degree(W):
    return max([sum(e) for c in W for e in c] + [0])


def _test_fields(s):
    """Fields of degree at most one with values in every map commuting with I4 (not only solutions)."""
    vals = general_values(s)
    out = [vals[0], vals[-1]]
    picks = [(1, 0), (2, 1), (3, 2), (4 % len(vals), 3), (5 % len(vals), 1)]
    for (iv, mu) in picks:
        out.append(fpmul(coord(mu), vals[iv]))
    out.append(fadd(fpmul(padd(coord(0), pscal(2, coord(3))), vals[1]), fpmul(coord(2), vals[2])))
    return out


def _vf_P(a, q):
    return pscal(-1, ddir(q, a))


def _vf_D(q):
    return euler(q)


def _vf_K(a, q):
    return padd(pmul(pscal(-1, QP), ddir(q, a)), pmul(pscal(2, adot_x(a)), euler(q)))


def _vf_M(B, q):
    Bx = pscal(HALF, psub(pmul(const(B), XV), pmul(XV, const(B))))
    terms = []
    for mu in range(4):
        comp = clean({e: {(): GA.dot(v, REC[mu], S)} for e, v in Bx.items()})
        terms.append(pmul(comp, pder(q, mu)))
    return padd(*terms)


def rat_apply(op, vf, num, q, p):
    """q^(p+1) times X(num / q^p) for a first-order operator X = (vector field) + (multiplier): op is X on
    polynomial fields and vf its vector field on a polynomial with values in span{1, I4}."""
    return fsub(fpmul(q, op(num)), fpmul(pscal(p, vf(q)), num))


# ---------------------------------------------------------------------------------------------------------
# storey side: the oscillator module on monomials (exponents k = (a1, a2, b1, b2))
# ---------------------------------------------------------------------------------------------------------
PAIRS = tuple(product(range(2), repeat=2))


def level_monomials(twos, n):
    na, nb = (n + twos, n) if twos >= 0 else (n, n - twos)
    return [(i, na - i, j, nb - j) for i in range(na + 1) for j in range(nb + 1)]


def lower(i, j, k):
    """d/da_i d/db_j on a monomial: (coefficient, monomial), or None when it vanishes."""
    if k[i] == 0 or k[2 + j] == 0:
        return None
    m = list(k)
    m[i] -= 1
    m[2 + j] -= 1
    return k[i] * k[2 + j], tuple(m)


def raise_(i, j, k):
    m = list(k)
    m[i] += 1
    m[2 + j] += 1
    return tuple(m)


def lowering_kernel_dim(src, tgt):
    """Dimension of the common kernel of the four lowering operators from span(src) to span(tgt)."""
    if not tgt:
        return len(src)
    tix = {m: r for r, m in enumerate(tgt)}
    cols = []
    for k in src:
        col = [F(0)] * (len(PAIRS) * len(tgt))
        for q, (i, j) in enumerate(PAIRS):
            r = lower(i, j, k)
            if r:
                col[q * len(tgt) + tix[r[1]]] = F(r[0])
        cols.append(col)
    return len(src) - GA.rank_of_vectors(cols)


def generated_dim(src, tgt, allowed):
    """Dimension of the span in span(tgt) of the images of src under the raising operators in allowed."""
    tix = {m: r for r, m in enumerate(tgt)}
    rows = []
    for k in src:
        for (i, j) in allowed:
            row = [F(0)] * len(tgt)
            row[tix[raise_(i, j, k)]] = F(1)
            rows.append(row)
    return GA.rank_of_vectors(rows) if rows else 0


def fock_norm(k):
    out = 1
    for e in k:
        for j in range(2, e + 1):
            out *= j
    return out


# ---------------------------------------------------------------------------------------------------------
# the dictionary: Cl(2,4) and the fifteen field operators
# ---------------------------------------------------------------------------------------------------------
S6 = (1, -1, -1, -1, 1, -1)                       # e0, e1, e2, e3, nu, e_-
G6 = [GA.gen(i) for i in range(6)]
NU, EM = 4, 5


def m6(*xs):
    out = xs[0]
    for x in xs[1:]:
        out = mul(out, x, S6)
    return out


def comm6(a, b):
    return sub(m6(a, b), m6(b, a))


NINF = add(G6[NU], G6[EM])
NO = scal(HALF, sub(G6[NU], G6[EM]))
I6 = m6(*G6)
ZC = m6(G6[0], G6[NU])                             # Z = e0 nu
W4 = m6(G6[1], G6[2], G6[3], G6[EM])               # e1 e2 e3 e_-
BLADES2 = [(i, j) for i in range(6) for j in range(i + 1, 6)]


def vec6(a):
    return add(*[scal(F(a[i]), G6[i]) for i in range(4) if a[i]] + [{}])


def biv_p(a):
    return scal(HALF, m6(vec6(a), NINF))


def biv_k(a):
    return scal(-1, m6(vec6(a), NO))


BIV_D = scal(HALF, m6(G6[NU], G6[EM]))


def lam(B, W):
    """The field operator lambda(B) applied to a polynomial field W, for a bivector B of Cl(2,4)."""
    out = [dict() for _ in W]
    for (i, j) in BLADES2:
        c = B.get((i, j), F(0))
        if c == 0:
            continue
        if j < 4:                                   # e_i e_j of spacetime: -2 M
            term = fscal(-2 * c, Mrot(mul(E[i], E[j], S), W))
        elif i < 4:                                 # e_i nu = p - k,  e_i e_- = p + k
            sign = -1 if j == NU else 1
            term = fscal(c, fadd(P(FRAME[i], W), fscal(sign, K(FRAME[i], W))))
        else:                                       # nu e_- = 2 D
            term = fscal(2 * c, Dil(W))
        out = fadd(out, term)
    return out


def rat_lam(B, num, q, p):
    """q^(p+1) times lambda(B) (num / q^p), for the blades with one index among e1, e2, e3 and e_- or two
    among e1, e2, e3."""
    out = [dict() for _ in num]
    for (i, j) in BLADES2:
        c = B.get((i, j), F(0))
        if c == 0:
            continue
        if j < 4:
            Bs = mul(E[i], E[j], S)
            term = fscal(-2 * c, rat_apply(lambda W: Mrot(Bs, W), lambda u: _vf_M(Bs, u), num, q, p))
        else:
            a = FRAME[i]
            term = fscal(c, fadd(rat_apply(lambda W: P(a, W), lambda u: _vf_P(a, u), num, q, p),
                                 rat_apply(lambda W: K(a, W), lambda u: _vf_K(a, u), num, q, p)))
        out = fadd(out, term)
    return out


def proportional(V, W):
    """The rational c with V = c W, or None."""
    c = None
    for cv, cw in zip(V, W):
        for e, x in cw.items():
            for b, y in x.items():
                c = cv.get(e, {}).get(b, F(0)) / y
                break
            break
        if c is not None:
            break
    if c is None or not fzero(fsub(V, fscal(c, W))):
        return None
    return c


def monomials3(n):
    out = []
    for combo in combinations_with_replacement(range(3), n):
        e = [0, 0, 0]
        for i in combo:
            e[i] += 1
        out.append(tuple(e))
    return out


TRACE_FREE = []
for (_i, _j) in ((0, 1), (0, 2), (1, 2)):
    _m = [[0] * 3 for _ in range(3)]
    _m[_i][_j] = _m[_j][_i] = 1
    TRACE_FREE.append(_m)
TRACE_FREE.append([[1, 0, 0], [0, -1, 0], [0, 0, 0]])
TRACE_FREE.append([[0, 0, 0], [0, 1, 0], [0, 0, -1]])


def divergence_rank(n):
    """Rank of the divergence from trace-free symmetric matrices of polynomials of degree n in three
    variables to triples of polynomials of degree n - 1."""
    if n == 0:
        return 0
    src = [(e, m) for e in monomials3(n) for m in TRACE_FREE]
    tgt = monomials3(n - 1)
    tix = {e: r for r, e in enumerate(tgt)}
    cols = []
    for (e, m) in src:
        col = [F(0)] * (3 * len(tgt))
        for k in range(3):
            for j in range(3):
                if m[j][k] and e[j]:
                    e2 = list(e)
                    e2[j] -= 1
                    col[k * len(tgt) + tix[tuple(e2)]] += F(m[j][k] * e[j])
        cols.append(col)
    return GA.rank_of_vectors(cols)


HELICITIES = (2, 1)
TUBE = (1, -1)
CYCLIC = ((1, 2, 3), (2, 3, 1), (3, 1, 2))


# ---------------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------------
def check_helicity_modules_counts_euler_identity_and_kernel_of_the_lowering_operators():
    """Levels 0 to 4 of the modules of helicity 2, -2, 0, 1/2, 1, -1/2, 3/2: dimension (n+1)(n+2|s|+1); the
    common kernel of the four lowering operators is the whole of level 0 and zero above; the raising operators
    carry level n onto level n + 1; sum a_i b_j d/da_i d/db_j = Na Nb; Fock adjointness of raising and lowering."""
    premise(STOREY_ID)
    expected = {4: [(5, 5), (12, 0), (21, 0), (32, 0), (45, 0)],
                -4: [(5, 5), (12, 0), (21, 0), (32, 0), (45, 0)],
                0: [(1, 1), (4, 0), (9, 0), (16, 0), (25, 0)],
                1: [(2, 2), (6, 0), (12, 0), (20, 0), (30, 0)],
                2: [(3, 3), (8, 0), (15, 0), (24, 0), (35, 0)],
                -1: [(2, 2), (6, 0), (12, 0), (20, 0), (30, 0)],
                3: [(4, 4), (10, 0), (18, 0), (28, 0), (40, 0)]}
    ok = True
    for twos, table in expected.items():
        got = []
        for n in range(5):
            src = level_monomials(twos, n)
            tgt = level_monomials(twos, n - 1) if n else []
            got.append((len(src), lowering_kernel_dim(src, tgt)))
            ok = ok and len(src) == (n + 1) * (n + abs(twos) + 1)
            nxt = level_monomials(twos, n + 1)
            ok = ok and generated_dim(src, nxt, PAIRS) == len(nxt)
        ok = ok and got == table
    for k in product(range(4), repeat=4):
        tot = {}
        for (i, j) in PAIRS:
            r = lower(i, j, k)
            if r:
                m = raise_(i, j, r[1])
                tot[m] = tot.get(m, 0) + r[0]
                # <a_i b_j x, y> = <x, d/da_i d/db_j y> on monomials: y = k, x = its lowered monomial
                ok = ok and fock_norm(k) == r[0] * fock_norm(r[1])
        na, nb = k[0] + k[1], k[2] + k[3]
        ok = ok and tot == ({k: na * nb} if na * nb else {})
    # the lowest level of helicity 2 under a1 d/da2: the kernel is the line of a1^4
    low = level_monomials(4, 0)
    cols = []
    for k in low:
        col = [F(0)] * len(low)
        if k[1]:
            col[low.index((k[0] + 1, k[1] - 1, 0, 0))] = F(k[1])
        cols.append(col)
    ok = ok and len(low) - GA.rank_of_vectors(cols) == 1
    GA.check("helicity modules: counts, kernel of the lowering operators = level 0, generation, Euler identity", ok)
    return ok


def check_the_same_test_finds_the_submodules_of_reducible_modules():
    """Controls. (1) All helicities together at total degree d: the kernel of the lowering operators has
    dimension 2 (d + 1), the lowest levels of the two helicities +-d/2, not zero. (2) With one raising operator
    only, the span generated from the lowest level of helicity 2 has dimension 5 on every level, less than
    12, 21, 32: a proper invariant subspace of the smaller algebra is found."""
    premise(STOREY_ID)
    kernels = []
    for d in range(1, 6):
        src = [k for k in product(range(d + 1), repeat=4) if sum(k) == d]
        tgt = [k for k in product(range(d + 1), repeat=4) if sum(k) == d - 2]
        kernels.append(lowering_kernel_dim(src, tgt))
    one = []
    gen = level_monomials(4, 0)
    for n in range(1, 4):
        tgt = level_monomials(4, n)
        one.append((generated_dim(gen, tgt, ((0, 0),)), len(tgt)))
        gen = sorted({raise_(0, 0, k) for k in gen})
    ok = kernels == [4, 6, 8, 10, 12] and one == [(5, 12), (5, 21), (5, 32)]
    GA.check("controls: kernels %s for all helicities together; one raising operator generates %s" % (kernels, one),
             ok)
    return ok


def check_dictionary_between_the_bivectors_of_the_completion_and_the_field_generators():
    """Exact identities of Cl(2,4), the translation of the chart, and lambda([A, B]) = [lambda(A), lambda(B)] on
    a field of degree one (not a solution) for all 105 pairs of the fifteen bivector blades, at both weights."""
    premise(STOREY_ID)
    premise(TUBE_ID)
    ok = (m6(I6, I6) == GA.sc(-1) and m6(ZC, ZC) == GA.sc(-1) and m6(W4, W4) == GA.sc(1)
          and GA.eq(W4, m6(ZC, I6)) and GA.eq(m6(NINF, NINF), {}) and GA.dot(NINF, NO, S6) == 1)
    ok = ok and all(GA.commutes(I6, m6(G6[i], G6[j]), S6) for (i, j) in BLADES2)
    # (e_i e_j)(1 - e1 e2 e3 e_-) = e_i e_j + e_k e_- for cyclic (i, j, k)
    for (i, j, k) in CYCLIC:
        ok = ok and GA.eq(m6(m6(G6[i], G6[j]), sub(GA.sc(1), W4)), add(m6(G6[i], G6[j]), m6(G6[k], G6[EM])))
    # Z/2 = (p_e0 - k_e0)/2 and e_j e_- = p_ej + k_ej
    ok = ok and GA.eq(ZC, sub(biv_p(FRAME[0]), biv_k(FRAME[0])))
    ok = ok and all(GA.eq(m6(G6[j], G6[EM]), add(biv_p(FRAME[j]), biv_k(FRAME[j]))) for j in (1, 2, 3))
    # exp(t p_a) = 1 + t p_a carries X(x) = n_0 + x - Q(x) n_inf / 2 to X(x + t a)
    def chart(x):
        qx = sum(ETA[m] * F(x[m]) ** 2 for m in range(4))
        return add(NO, vec6(x), scal(-qx / 2, NINF))
    x, a, t = (2, 1, -1, 3), (1, 0, 2, -1), F(3, 2)
    rot = add(GA.sc(1), scal(t, biv_p(a)))
    back = sub(GA.sc(1), scal(t, biv_p(a)))
    moved = tuple(F(x[m]) + t * a[m] for m in range(4))
    ok = ok and GA.eq(m6(rot, back), GA.sc(1)) and GA.eq(m6(rot, chart(x), back), chart(moved))
    # the homomorphism on fields
    bad = 0
    for s in HELICITIES:
        W = _test_fields(s)[-1]
        for n1, (i, j) in enumerate(BLADES2):
            A = m6(G6[i], G6[j])
            for (k, l) in BLADES2[n1 + 1:]:
                B = m6(G6[k], G6[l])
                lhs = fsub(lam(A, lam(B, W)), lam(B, lam(A, W)))
                bad += not fzero(fsub(lhs, lam(comm6(A, B), W)))
    ok = ok and bad == 0 and len(BLADES2) == 15
    GA.check("dictionary: e1 e2 e3 e_- = Z I6, translation of the chart, homomorphism on 105 pairs", ok)
    return ok


def check_lowest_level_of_each_tube_point_space_against_the_two_kinds_of_rotation():
    """lambda(e_i e_j + eps e_k e_-), (i, j, k) cyclic, on the lowest level C_t(constants): it vanishes exactly
    for (t, eps) = (-I4, +1) and (+I4, -1), at both weights, on a basis of the constants over span{1, I4}. The
    operator on rational fields used here is tied to the operator lambda of the homomorphism check: on a
    polynomial field W and the polynomial q = Q(x - I4 e0), q^0 lambda(B)(q W) computed both ways agree."""
    premise(TUBE_ID)
    premise(STOREY_ID)
    expected = {(1, 1): False, (1, -1): True, (-1, 1): True, (-1, -1): False}
    got = {}
    ok = True
    q_test = shift_time(QP, I4)
    for s in HELICITIES:
        W = _test_fields(s)[-1]
        for (i, j, k) in CYCLIC:
            for B in (m6(G6[i], G6[j]), m6(G6[k], G6[EM]), add(m6(G6[i], G6[j]), scal(-3, m6(G6[k], G6[EM])))):
                ok = ok and fzero(fsub(rat_lam(B, W, q_test, -1), lam(B, fpmul(q_test, W))))
                ok = ok and not fzero(lam(B, fpmul(q_test, W)))
        vals = value_basis(s)
        half = vals[:len(vals) // 2]
        for sgn in TUBE:
            images = [cayley(v, 0, sgn) for v in half]
            killed = {1: 0, -1: 0}
            for (i, j, k) in CYCLIC:
                for (num, q, pw) in images:
                    rot = rat_lam(m6(G6[i], G6[j]), num, q, pw)
                    tra = rat_lam(m6(G6[k], G6[EM]), num, q, pw)
                    killed[1] += fzero(fadd(rot, tra))
                    killed[-1] += fzero(fsub(rot, tra))
            for eps in (1, -1):
                allz = killed[eps] == len(CYCLIC) * len(images)
                if (sgn, eps) in got:
                    ok = ok and got[(sgn, eps)] == allz
                got[(sgn, eps)] = allz
    ok = ok and got == expected
    GA.check("lowest level of V_t is annihilated by lambda(e_i e_j + eps e_k e_-) exactly for t eps = -I4", ok)
    return ok


def check_polynomial_solutions_generation_slice_data_and_the_casimir_values():
    """Real dimensions of Pol_n for n <= 3; K(Pol_2) spans Pol_3; the restriction to the slice x^0 = 0 is
    injective on Pol_n and obeys the constraint sum_j d_j (s_j | W(s_k)) = 0; the divergence of trace-free
    symmetric data of degree n is onto for n <= 6, kernel (n+1)(n+5); sum_mu eta_mu K_mu P_mu = -2 n (n + 2s)
    on Pol_n, the value n (n + 2s) of Na Nb on level n of the storey."""
    premise(TUBE_ID)
    premise(CURV_ID)
    premise(STOREY_ID)
    dims = {2: (10, 24, 42, 64), 1: (6, 16, 30, 48)}
    casimir = {2: (-10, -24, -42), 1: (-6, -16, -30)}
    ok = True
    for s in HELICITIES:
        ok = ok and tuple(len(solutions(s, n)) for n in range(4)) == dims[s]
        exps = monomials(3)
        rows = [flat(K(a, p), exps) for p in solutions(s, 2) for a in FRAME]
        ok = ok and GA.rank_of_vectors(rows) == dims[s][3]
        for n in range(1, 4):
            sols = solutions(s, n)
            # restriction to the slice: drop every monomial with a power of x^0
            exps_n = [e for e in monomials(n) if e[0] == 0]
            ok = ok and GA.rank_of_vectors([flat(p, exps_n) for p in sols]) == len(sols)
            cas = set()
            for p in sols[:4] + sols[-2:]:
                tot = fadd(*[fscal(ETA[mu], K(FRAME[mu], P(FRAME[mu], p))) for mu in range(4)])
                cas.add(proportional(tot, p))
                if s == 2:
                    for k in range(3):
                        div = padd(*[pder(pair_coeff(j, p[k]), j + 1) for j in range(3)])
                        ok = ok and not div
            ok = ok and cas == {F(casimir[s][n - 1])} and casimir[s][n - 1] == -2 * n * (n + 2 * s)
    ranks = [divergence_rank(n) for n in range(7)]
    kernels = [5 * len(monomials3(n)) - ranks[n] for n in range(7)]
    ok = ok and ranks == [0, 3, 9, 18, 30, 45, 63] and kernels == [(n + 1) * (n + 5) for n in range(7)]
    ok = ok and all(ranks[n] == 3 * len(monomials3(n - 1)) for n in range(1, 7))
    GA.check("Pol_n: dimensions to n = 3, generation 2 -> 3, slice data and divergence, Casimir values", ok)
    return ok


def check_invariant_form_is_positive_on_level_two():
    """The form fixed by invariance from h_0 on the constants, on the generators K_abar K_bbar v of level two
    (a <= b): Gram matrix (1/16) Re h_0(v, P_b P_a K_cbar K_dbar w), symmetric, of signature (42, 0, 58) at
    helicity two and (30, 0, 30) at helicity one; the rank of the generated fields is 42 and 30."""
    premise(TUBE_ID)
    signature = {2: (42, 0, 58), 1: (30, 0, 30)}
    ok = True
    pairs = [(a, b) for a in range(4) for b in range(a, 4)]
    for s in HELICITIES:
        vals = value_basis(s)
        gens = [(a, b, v) for (a, b) in pairs for v in vals]
        img = [K(bar(FRAME[a]), K(bar(FRAME[b]), v)) for (a, b, v) in gens]
        low = [[P(FRAME[b], P(FRAME[a], x)) for x in img] for (a, b) in pairs]
        gram = [[scalar_part(scal(F(1, 16), h0(v, low[pairs.index((a, b))][j]))) for j in range(len(gens))]
                for (a, b, v) in gens]
        ok = ok and all(gram[i][j] == gram[j][i] for i in range(len(gens)) for j in range(i))
        ok = ok and GA.congruence_signature(gram) == signature[s]
        ok = ok and GA.rank_of_vectors([flat(x, monomials(2)) for x in img]) == signature[s][0]
    GA.check("invariant form on level two: positive definite on Pol_2, null on the relations", ok)
    return ok
