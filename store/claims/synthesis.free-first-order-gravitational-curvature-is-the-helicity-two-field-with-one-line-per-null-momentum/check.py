"""The free first-order gravitational curvature as the helicity-two field: exact checks.

Cl(1,3), signature (+,-,-,-), I4 = e0 e1 e2 e3. Stored first-order curvature at momentum k of a symmetric map h:
R_k[h](B) = -1/2 k ^ h(B . k); for a field h(x) it is R[h](B) = -1/2 grad ^ h(B . grad). A real-linear map W of
the six bivectors is held as a 6 x 6 matrix on the blades e0e1, e0e2, e0e3, e1e2, e1e3, e2e3. For bivectors
(A|B) = <AB>_0 + <AB>_4, a number of span{1, I4}.

(ii)  the symmetric maps with sum_a e^a W(e_a ^ b) = 0 are the symmetric maps that commute with I4 and are
      trace-free over span{1, I4}: real dimension 10;
(iv)  at null k the solutions of k W(B) = 0 in that space form one line over span{1, I4}; none off the cone;
(v)   R_k[n+](B) = -1/2 (f1|B) f1 and R_k[nx] = sigma I4 R_k[n+]; the map from the two free directions to the line
      commutes with the rotors fixing k (twice the angle; null rotations trivial on the curvature);
(vi)  the kernel of the Ricci map is the displacements off the cone and has two more directions on it;
(vii) homogeneous polynomial solutions of grad W(B) = 0 of degree n <= 5: 2 (n+1)(n+5) real dimensions, by two routes;
(viii) x W0(x B x) x / Q(x)^p solves the equation exactly for p = 5.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
REC = [scal(ETA[i], E[i]) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
BLADES2 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
BIV = [{b: F(1)} for b in BLADES2]
NB = len(BIV)
HALF = F(1, 2)
ZERO4 = (0, 0, 0, 0)

# null momenta with unit spacelike m1, m2 orthogonal to k and to each other, and the sign sigma of
# I4 = sigma (k ^ n) m1 m2 (n null, n.k = 1, n orthogonal to m1, m2); sigma = -1 when (m1, m2, spatial momentum
# divided by the frequency) is right-handed
NULLS = [((3, 2, 2, 1), ((0, F(1, 3), F(-2, 3), F(2, 3)), (0, F(-2, 3), F(1, 3), F(2, 3)))),
         ((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))),
         ((-5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))),
         ((5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))))]
NONNULL = [(2, 0, 0, 0), (3, 1, 0, 2), (1, 2, 0, 0), (0, 1, 1, 3)]
ROT_HALF = (F(4, 5), F(3, 5))          # cosine and sine of half the rotation angle
NULL_ROT = ((1, 0), (0, 1), (2, -3))    # v = c1 m1 + c2 m2 for the rotors 1 + k v / 2
KERNEL_POWERS = (3, 4, 5, 6)
MAXWELL_POWERS = (2, 3, 4)
KERNEL_SAMPLE = 2                       # basis maps on which the failing exponents are tested
DEGREES = (0, 1, 2, 3, 4, 5)


# ---------------------------------------------------------------------------------------------------------
# algebra helpers
# ---------------------------------------------------------------------------------------------------------
def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def grade(x, g):
    return {b: c for b, c in x.items() if len(b) == g}


def wedge(a, b):
    return scal(HALF, sub(m(a, b), m(b, a)))


def vdot(a, b):
    return GA.dot(a, b, S)


def bdotv(B, a):
    """B . a for a bivector B and a vector a."""
    return grade(scal(HALF, sub(m(B, a), m(a, B))), 1)


def sp(x, y):
    return m(x, y).get((), F(0))


def cpair(x, y):
    """(x|y) = <xy>_0 + <xy>_4 as the pair (scalar part, coefficient of I4)."""
    z = m(x, y)
    return z.get((), F(0)), z.get((0, 1, 2, 3), F(0))


GRAM = [sp(b, b) for b in BIV]          # <B_J B_K>_0 is diagonal on the blades


def bcomp(x):
    return [x.get(b, F(0)) for b in BLADES2]


def from_comp(c):
    return {b: F(v) for b, v in zip(BLADES2, c) if v != 0}


def apply_map(M, B):
    c = bcomp(B)
    return from_comp([sum(M[i][j] * c[j] for j in range(NB)) for i in range(NB)])


JMAT = [[bcomp(m(I4, BIV[j]))[i] for j in range(NB)] for i in range(NB)]      # B -> I4 B


def rank(rows):
    rows = [list(r) for r in rows if any(x != 0 for x in r)]
    return GA.mat_rank(rows) if rows else 0


def kernel(rows, ncols):
    rows = [list(r) for r in rows if any(x != 0 for x in r)]
    if not rows:
        return [[F(1) if i == j else F(0) for i in range(ncols)] for j in range(ncols)]
    return [list(v) for v in GA.field_kernel(rows)]


def flat(M):
    return [x for row in M for x in row]


def unflat(v):
    return [[v[NB * i + j] for j in range(NB)] for i in range(NB)]


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def madd(A, B, c=1):
    return [[A[i][j] + c * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def msc(c, A):
    return [[c * x for x in row] for row in A]


def mdot(x, y):
    return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(4))


# ---------------------------------------------------------------------------------------------------------
# spaces of maps of bivectors
# ---------------------------------------------------------------------------------------------------------
def rows_symmetric():
    out = []
    for i in range(NB):
        for j in range(i + 1, NB):
            r = [F(0)] * (NB * NB)
            r[NB * i + j] += GRAM[i]
            r[NB * j + i] -= GRAM[j]
            out.append(r)
    return out


def rows_commute_with_i4():
    out = []
    for i in range(NB):
        for j in range(NB):
            r = [F(0)] * (NB * NB)
            for k in range(NB):
                r[NB * i + k] += JMAT[k][j]
                r[NB * k + j] -= JMAT[i][k]
            out.append(r)
    return out


def rows_trace_free():
    """sum_J B^J W(B_J) has no scalar and no pseudoscalar part: tr W = 0 and tr(I4 W) = 0."""
    r1, r2 = [F(0)] * (NB * NB), [F(0)] * (NB * NB)
    for i in range(NB):
        r1[NB * i + i] += 1
        for k in range(NB):
            r2[NB * k + i] += JMAT[i][k]
    return [r1, r2]


def rows_contraction(parts):
    """sum_a e^a W(e_a ^ b) for every b, restricted to the grades in parts (1: the Ricci map, 3: the cyclic part)."""
    out = []
    for b in range(4):
        acc = {}
        for a in range(4):
            if a == b:
                continue
            c = bcomp(wedge(E[a], E[b]))
            for j in range(NB):
                if c[j] == 0:
                    continue
                for i in range(NB):
                    for bl, v in m(REC[a], BIV[i]).items():
                        if len(bl) not in parts:
                            continue
                        if bl not in acc:
                            acc[bl] = [F(0)] * (NB * NB)
                        acc[bl][NB * i + j] += v * c[j]
        out.extend(acc.values())
    return out


def space(rows):
    return [unflat(v) for v in kernel(rows, NB * NB)]


WEYL = space(rows_symmetric() + rows_commute_with_i4() + rows_trace_free())


def in_weyl(M):
    return rank([flat(x) for x in WEYL] + [flat(M)]) == len(WEYL)


# ---------------------------------------------------------------------------------------------------------
# symmetric maps of vectors, the stored first-order curvature, rotors
# ---------------------------------------------------------------------------------------------------------
def h_apply(H, v):
    out = {}
    for a in range(4):
        va = vdot(v, E[a])
        for b in range(4):
            if va != 0 and H[a][b] != 0:
                out = add(out, scal(va * H[a][b], E[b]))
    return out


def riem(H, k):
    """matrix of B -> -1/2 k ^ h(B . k)."""
    kv = vec(k)
    cols = [bcomp(scal(-HALF, wedge(kv, h_apply(H, bdotv(BIV[j], kv))))) for j in range(NB)]
    return [[cols[j][i] for j in range(NB)] for i in range(NB)]


def outer(x, y):
    """the symmetric map a -> (a.x) y + (a.y) x."""
    return [[F(x[a]) * F(y[b]) + F(y[a]) * F(x[b]) for b in range(4)] for a in range(4)]


def n_plus(m1, m2):
    return madd(msc(HALF, outer(m1, m1)), msc(HALF, outer(m2, m2)), -1)


def n_cross(m1, m2):
    return outer(m1, m2)


def sym_basis():
    out = []
    for a in range(4):
        for b in range(a, 4):
            H = [[F(0)] * 4 for _ in range(4)]
            H[a][b] = F(1)
            H[b][a] = F(1)
            out.append(H)
    return out


SYM = sym_basis()


def displacements(k):
    return [outer(k, [1 if i == j else 0 for i in range(4)]) for j in range(4)]


def ricci_rows(k):
    """the Ricci map Ric(e_b) = sum_a e^a . R_k[h](e_a ^ e_b) on the ten symmetric maps, one row per map."""
    rows = []
    for H in SYM:
        R = riem(H, k)
        row = []
        for b in range(4):
            img = {}
            for a in range(4):
                if a != b:
                    img = add(img, grade(m(REC[a], apply_map(R, wedge(E[a], E[b]))), 1))
            row.extend(vdot(img, REC[c]) for c in range(4))
        rows.append(row)
    return rows


def rot_vec(R, a):
    return grade(m(R, a, GA.reverse(R)), 1)


def act_h(R, H):
    """(R.h)(a) = R h(R~ a R) R~."""
    Rt = GA.reverse(R)
    out = [[F(0)] * 4 for _ in range(4)]
    for a in range(4):
        img = rot_vec(R, h_apply(H, grade(m(Rt, REC[a], R), 1)))
        for b in range(4):
            out[a][b] = vdot(img, REC[b])
    return out


def act_w(R, M):
    """(R.W)(B) = R W(R~ B R) R~."""
    Rt = GA.reverse(R)
    cols = [bcomp(grade(m(R, apply_map(M, grade(m(Rt, BIV[j], R), 2)), Rt), 2)) for j in range(NB)]
    return [[cols[j][i] for j in range(NB)] for i in range(NB)]


def plane_wave_dim(k):
    """real dimension of {W in WEYL : k W(B) = 0 for every B}, and a basis."""
    kv = vec(k)
    rows = []
    for j in range(NB):
        acc = {}
        for a, Wa in enumerate(WEYL):
            for bl, v in m(kv, apply_map(Wa, BIV[j])).items():
                if bl not in acc:
                    acc[bl] = [F(0)] * len(WEYL)
                acc[bl][a] += v
        rows.extend(acc.values())
    ker = kernel(rows, len(WEYL))
    sols = []
    for v in ker:
        M = [[F(0)] * NB for _ in range(NB)]
        for c, Wa in zip(v, WEYL):
            M = madd(M, msc(c, Wa))
        sols.append(M)
    return len(WEYL) - rank(rows), sols


def handedness(k, m1, m2):
    """determinant of the spatial parts of (m1, m2, spatial momentum divided by the frequency)."""
    a, b, c = m1[1:], m2[1:], [F(x) / F(k[0]) for x in k[1:]]
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def line_data(k, m1, m2):
    kv, f1, f2 = vec(k), m(vec(k), vec(m1)), m(vec(k), vec(m2))
    sig = [s for s in (1, -1) if GA.eq(f2, scal(s, m(I4, f1)))]
    closed = []
    for j in range(NB):
        re, im = cpair(f1, BIV[j])
        closed.append(bcomp(scal(-HALF, add(scal(re, f1), scal(im, m(I4, f1))))))
    closed = [[closed[j][i] for j in range(NB)] for i in range(NB)]
    return kv, f1, f2, sig, closed


# ---------------------------------------------------------------------------------------------------------
# polynomial fields
# ---------------------------------------------------------------------------------------------------------
def monos(n):
    out = []
    for c in combinations_with_replacement(range(4), n):
        e = [0, 0, 0, 0]
        for i in c:
            e[i] += 1
        out.append(tuple(e))
    return out


def dmono(e, mu):
    if e[mu] == 0:
        return None
    f = list(e)
    f[mu] -= 1
    return e[mu], tuple(f)


class Elim:
    """incremental exact row reduction; rows are dicts column -> Fraction."""

    def __init__(self):
        self.piv = {}

    def add(self, row):
        row = {c: F(v) for c, v in row.items() if v != 0}
        while row:
            c = min(row)
            if c not in self.piv:
                pv = row[c]
                self.piv[c] = {cc: v / pv for cc, v in row.items()}
                return True
            f = row[c]
            for cc, v in self.piv[c].items():
                nv = row.get(cc, 0) - f * v
                if nv == 0:
                    row.pop(cc, None)
                else:
                    row[cc] = nv
        return False


def rank_of(rows):
    el = Elim()
    for r in rows:
        el.add(r)
    return len(el.piv)


def solution_dim(values, n):
    """real dimension of the fields sum_a c_a(x) V_a, c_a homogeneous of degree n, with grad(field(B_j)) = 0 for
    every basis bivector B_j; values is a list of maps (6 x 6) or of bivectors (then the field is the bivector)."""
    is_map = isinstance(values[0], list)
    mons = monos(n)
    col = {}
    for a in range(len(values)):
        for e in mons:
            col[(a, e)] = len(col)
    rows = {}
    for a, V in enumerate(values):
        targets = [apply_map(V, B) for B in BIV] if is_map else [V]
        for j, X in enumerate(targets):
            for mu in range(4):
                gx = m(REC[mu], X)
                for e in mons:
                    d = dmono(e, mu)
                    if d is None:
                        continue
                    for bl, v in gx.items():
                        key = (j, bl, d[1])
                        if key not in rows:
                            rows[key] = {}
                        rows[key][col[(a, e)]] = rows[key].get(col[(a, e)], 0) + d[0] * v
    return len(col) - rank_of(rows.values())


def potential_ranks(n):
    """(rank of the curvature map, rank of the Ricci map) on symmetric-map fields homogeneous of degree n + 2,
    for R[h](B) = -1/2 grad ^ h(B . grad)."""
    mons = monos(n + 2)
    col = {}
    for s in range(len(SYM)):
        for e in mons:
            col[(s, e)] = len(col)
    rrows = {}
    for s, H in enumerate(SYM):
        for j in range(NB):
            for mu in range(4):
                hv = h_apply(H, bdotv(BIV[j], REC[mu]))
                for nu in range(4):
                    comp = bcomp(scal(-HALF, wedge(REC[nu], hv)))
                    if not any(comp):
                        continue
                    for e in mons:
                        d1 = dmono(e, mu)
                        d2 = dmono(d1[1], nu) if d1 else None
                        if d2 is None:
                            continue
                        for i in range(NB):
                            if comp[i] != 0:
                                key = (i, j, d2[1])
                                if key not in rrows:
                                    rrows[key] = {}
                                c = col[(s, e)]
                                rrows[key][c] = rrows[key].get(c, 0) + d1[0] * d2[0] * comp[i]
    ricf = {}
    for a in range(4):
        for b in range(4):
            if a == b:
                continue
            cj = bcomp(wedge(E[b], E[a]))
            for j in range(NB):
                if cj[j] == 0:
                    continue
                for i in range(NB):
                    img = grade(m(REC[b], BIV[i]), 1)
                    for c in range(4):
                        v = vdot(img, REC[c]) * cj[j]
                        if v != 0:
                            if (a, c) not in ricf:
                                ricf[(a, c)] = {}
                            ricf[(a, c)][(i, j)] = ricf[(a, c)].get((i, j), 0) + v
    ricrows = {}
    for (i, j, f), r in rrows.items():
        for ac, fun in ricf.items():
            if (i, j) in fun:
                key = (ac, f)
                if key not in ricrows:
                    ricrows[key] = {}
                for c, v in r.items():
                    ricrows[key][c] = ricrows[key].get(c, 0) + fun[(i, j)] * v
    return rank_of(rrows.values()), rank_of(ricrows.values())


def attachment_multiplicity(n, s):
    """the stored multiplicity of the helicity-s module at energy |s| + 1 + n."""
    return (n + 1) * (n + 2 * abs(s) + 1)


# polynomials in x with exponent tuples, for the kernel
def padd(p, q, c=1):
    out = dict(p)
    for e, v in q.items():
        out[e] = out.get(e, 0) + c * v
    return {e: v for e, v in out.items() if v != 0}


def pmul(p, q):
    out = {}
    for e1, v1 in p.items():
        for e2, v2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = out.get(e, 0) + v1 * v2
    return {e: v for e, v in out.items() if v != 0}


def pd(p, mu):
    out = {}
    for e, v in p.items():
        if e[mu]:
            f = list(e)
            f[mu] -= 1
            out[tuple(f)] = out.get(tuple(f), 0) + v * e[mu]
    return out


QP = {tuple(2 if i == mu else 0 for i in range(4)): F(ETA[mu]) for mu in range(4)}      # Q(x)
XV = {(mu,): {tuple(1 if i == mu else 0 for i in range(4)): F(1)} for mu in range(4)}    # the vector x


def mv_pmul(A, B):
    out = {}
    for b1, p1 in A.items():
        for b2, p2 in B.items():
            sgn, bl = GA.blade_mul(b1, b2, S)
            if sgn != 0:
                out[bl] = padd(out.get(bl, {}), pmul(p1, p2), sgn)
    return {b: p for b, p in out.items() if p}


def grad_of_quotient_vanishes(num, p):
    """whether grad (num / Q^p) = 0, num a multivector with polynomial coefficients."""
    tot = {}
    for mu in range(4):
        for bl, pol in num.items():
            dn = padd(pmul(pd(pol, mu), QP), pmul(pol, pd(QP, mu)), -p)
            if dn:
                sgn, b2 = GA.blade_mul((mu,), bl, S)
                tot[b2] = padd(tot.get(b2, {}), dn, sgn * ETA[mu])
    return not any(tot.values())


def inverted_solves(W0, p):
    """whether x W0(x B x) x / Q(x)^p has zero gradient for every basis bivector B."""
    for B in BIV:
        xBx = mv_pmul(mv_pmul(XV, {b: {ZERO4: c} for b, c in B.items()}), XV)
        img = {}
        for i in range(NB):
            pol = {}
            for j in range(NB):
                if W0[i][j] != 0 and BLADES2[j] in xBx:
                    pol = padd(pol, xBx[BLADES2[j]], W0[i][j])
            if pol:
                img[BLADES2[i]] = pol
        if not grad_of_quotient_vanishes(mv_pmul(mv_pmul(XV, img), XV), p):
            return False
    return True


def maxwell_inverted_solves(B, p):
    return grad_of_quotient_vanishes(mv_pmul(mv_pmul(XV, {b: {ZERO4: c} for b, c in B.items()}), XV), p)


# ---------------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------------
def check_free_curvatures_are_the_symmetric_trace_free_maps_that_commute_with_the_pseudoscalar():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    sym = space(rows_symmetric())
    cyc = space(rows_symmetric() + rows_contraction((3,)))
    lin = space(rows_symmetric() + rows_commute_with_i4())
    con = space(rows_symmetric() + rows_contraction((1, 3)))
    ok = len(sym) == 21 and len(cyc) == 20 and len(lin) == 12 and len(WEYL) == 10 and len(con) == 10
    ok = ok and rank([flat(x) for x in WEYL + con]) == 10
    # the curvature of every symmetric map is symmetric and has no cyclic part; it is in the 10-dimensional space
    # exactly when its Ricci map vanishes: two directions beyond the displacements on the cone, none off it
    for k, (m1, m2) in NULLS:
        curv = [riem(H, k) for H in SYM]
        ok = ok and rank([flat(x) for x in cyc] + [flat(R) for R in curv]) == 20
        ok = ok and in_weyl(riem(n_plus(m1, m2), k)) and in_weyl(riem(n_cross(m1, m2), k))
        # the curvatures have rank 6 (kernel: the displacements) and meet the 10-dimensional space in rank 2
        ok = ok and rank([flat(R) for R in curv]) == 6
        ok = ok and rank([flat(x) for x in WEYL] + [flat(R) for R in curv]) == 14
    GA.check("maps of bivectors: 21 symmetric, 20 without cyclic part, 12 commuting with I4; the symmetric maps with "
             "sum_a e^a W(e_a ^ b) = 0 are the 10-dimensional space of symmetric trace-free maps commuting with I4; "
             "the curvature of a symmetric map lies in the 20, and in the 10 for the two free directions", ok)
    return ok


def check_plane_waves_form_one_line_at_null_momentum_and_none_off_the_cone():
    premise("field-theory.fock-space-maxwell-modes")
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    dims, sigmas, ok = [], [], True
    for k, (m1, m2) in NULLS:
        ok = ok and mdot(k, k) == 0 and mdot(k, m1) == 0 and mdot(k, m2) == 0 and mdot(m1, m2) == 0
        ok = ok and mdot(m1, m1) == -1 and mdot(m2, m2) == -1
        d, sols = plane_wave_dim(k)
        dims.append(d)
        kv, f1, f2, sig, closed = line_data(k, m1, m2)
        sigmas.extend(sig)
        # sigma is minus the handedness of (m1, m2, spatial momentum over frequency), m1 and m2 orthogonal to e0
        ok = ok and m1[0] == 0 and m2[0] == 0 and [handedness(k, m1, m2)] == [-s for s in sig]
        # the photon's line: k f = 0, (f|f) = 0, I4-stable
        ok = ok and GA.is_zero(m(kv, f1)) and GA.is_zero(m(kv, f2)) and cpair(f1, f1) == (0, 0)
        # the solutions are spanned over the reals by (f1|.) f1 and I4 (f1|.) f1
        ok = ok and rank([flat(x) for x in sols] + [flat(closed), flat(mmul(JMAT, closed))]) == 2
        ok = ok and rank([flat(closed), flat(mmul(JMAT, closed))]) == 2
    ok = ok and dims == [2, 2, 2, 2] and sigmas == [1, -1, -1, 1]
    ok = ok and [plane_wave_dim(k)[0] for k in NONNULL] == [0, 0, 0, 0]
    GA.check("k W(B) = 0 in the 10-dimensional space: real dimension 2 at four null momenta, spanned by (f|.) f and "
             "I4 (f|.) f with k f = 0, and dimension 0 at four non-null momenta", ok)
    return ok


def check_curvature_of_the_two_free_directions_is_the_line_and_commutes_with_the_stabiliser():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    premise("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel")
    ca, sa = ROT_HALF
    ct, st = ca * ca - sa * sa, 2 * ca * sa
    c2, s2 = ct * ct - st * st, 2 * ct * st
    ok = (ct, st) == (F(7, 25), F(24, 25)) and (c2, s2) == (F(-527, 625), F(336, 625))
    for k, (m1, m2) in NULLS:
        kv, f1, f2, sig, closed = line_data(k, m1, m2)
        sig = sig[0]
        np_, nx_ = n_plus(m1, m2), n_cross(m1, m2)
        Rp, Rx = riem(np_, k), riem(nx_, k)
        # (v) the closed form, the pseudoscalar, and the bijection
        ok = ok and Rp == closed and Rx == msc(sig, mmul(JMAT, Rp)) and rank([flat(Rp), flat(Rx)]) == 2
        # the rotation of m1, m2 by theta
        M1, M2 = vec(m1), vec(m2)
        cands = [add(GA.sc(ca), scal(s * sa, m(M1, M2))) for s in (1, -1)]
        R = [x for x in cands if GA.eq(rot_vec(x, M1), add(scal(ct, M1), scal(st, M2)))][0]
        ok = ok and GA.eq(m(R, GA.reverse(R)), GA.sc(1)) and GA.eq(rot_vec(R, kv), kv)
        ok = ok and act_h(R, np_) == madd(msc(c2, np_), msc(s2, nx_))
        ok = ok and act_h(R, nx_) == madd(msc(-s2, np_), msc(c2, nx_))
        ok = ok and riem(act_h(R, np_), k) == act_w(R, Rp) and riem(act_h(R, nx_), k) == act_w(R, Rx)
        ok = ok and act_w(R, Rp) == madd(msc(c2, Rp), msc(sig * s2, mmul(JMAT, Rp)))
        # the rotors 1 + k v / 2
        disp = [flat(d) for d in displacements(k)]
        for c1, c2v in NULL_ROT:
            V = add(scal(c1, M1), scal(c2v, M2))
            Rv = add(GA.sc(1), scal(HALF, m(kv, V)))
            ok = ok and GA.eq(m(Rv, GA.reverse(Rv)), GA.sc(1)) and GA.eq(rot_vec(Rv, kv), kv)
            for n_, Rn in ((np_, Rp), (nx_, Rx)):
                moved = act_h(Rv, n_)
                diff = madd(moved, n_, -1)
                ok = ok and any(flat(diff)) and rank(disp) == 4 and rank(disp + [flat(diff)]) == 4
                ok = ok and act_w(Rv, Rn) == Rn and riem(moved, k) == Rn
    GA.check("R_k[n+] = -1/2 (f1|.) f1 and R_k[nx] = sigma I4 R_k[n+] at four null momenta; the map from the two free "
             "directions to the line commutes with the rotation of m1, m2 (angle with cosine 7/25: the directions turn "
             "by twice the angle, cosine -527/625, the line by the phase exp(2 sigma I4 theta)) and with the rotors "
             "1 + k v / 2, which move the directions by displacements and fix the curvature", ok)
    return ok


def check_free_first_order_field_modulo_displacements_lives_on_the_cone():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    premise("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel")
    off = [len(SYM) - rank(ricci_rows(k)) for k in NONNULL]
    on = [len(SYM) - rank(ricci_rows(k)) for k, _ in NULLS]
    ok = off == [4, 4, 4, 4] and on == [6, 6, 6, 6]
    ok = ok and all(rank([flat(d) for d in displacements(k)]) == 4 for k in NONNULL)
    ok = ok and all(not any(x for d in displacements(k) for x in flat(riem(d, k))) for k in NONNULL)
    GA.check("kernel of the first-order Ricci map on the ten symmetric maps: dimension 4, the displacements, at four "
             "non-null momenta; dimension 6 at four null momenta", ok)
    return ok


def check_polynomial_solutions_number_n_plus_one_times_n_plus_five():
    premise("field-theory.twistor-attachment")
    sol = [solution_dim(WEYL, n) for n in DEGREES]
    ranks = [potential_ranks(n) for n in DEGREES]
    photon = [solution_dim(BIV, n) for n in DEGREES]
    ok = sol == [10, 24, 42, 64, 90, 120]
    ok = ok and ranks == [(20, 10), (60, 36), (126, 84), (224, 160), (360, 270), (540, 420)]
    ok = ok and [r - q for r, q in ranks] == sol
    ok = ok and photon == [6, 16, 30, 48, 70, 96]
    # over span{1, I4} these are the stored multiplicities of the helicity-two and helicity-one modules
    ok = ok and [2 * attachment_multiplicity(n, 2) for n in DEGREES] == sol
    ok = ok and [2 * attachment_multiplicity(n, 1) for n in DEGREES] == photon
    GA.check("homogeneous polynomial solutions of grad W(B) = 0 of degree 0 to 5: real dimension 10, 24, 42, 64, 90, "
             "120, equal to rank(curvature) - rank(Ricci) on potentials of degree n + 2 and to twice (n+1)(n+5); for "
             "grad F = 0 on bivector fields 6, 16, 30, 48, 70, 96, twice (n+1)(n+3)", ok)
    return ok


def check_inverted_constant_solution_has_exponent_five():
    premise("field-theory.imported-standard-field-theory")
    good = [p for p in KERNEL_POWERS if all(inverted_solves(W0, p) for W0 in WEYL)]
    none = [p for p in KERNEL_POWERS if not any(inverted_solves(W0, p) for W0 in WEYL[:KERNEL_SAMPLE])]
    maxwell = [p for p in MAXWELL_POWERS if all(maxwell_inverted_solves(B, p) for B in BIV)]
    ok = good == [5] and none == [3, 4, 6] and maxwell == [3]
    GA.check("x W0(x B x) x / Q(x)^p has zero gradient for all ten basis maps W0 and all six B exactly for p = 5 "
             "among 3, 4, 5, 6; the Maxwell kernel x F x / Q(x)^p exactly for p = 3 among 2, 3, 4", ok)
    return ok


if __name__ == "__main__":
    check_free_curvatures_are_the_symmetric_trace_free_maps_that_commute_with_the_pseudoscalar()
    check_plane_waves_form_one_line_at_null_momentum_and_none_off_the_cone()
    check_curvature_of_the_two_free_directions_is_the_line_and_commutes_with_the_stabiliser()
    check_free_first_order_field_modulo_displacements_lives_on_the_cone()
    check_polynomial_solutions_number_n_plus_one_times_n_plus_five()
    check_inverted_constant_solution_has_exponent_five()
