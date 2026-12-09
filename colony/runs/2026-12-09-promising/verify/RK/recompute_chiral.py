"""Referee RK: independent check of clauses (i) and (iv) of the chiral-couplings entity with 4x4 Dirac matrices
(Weyl representation, signature +---, gamma5 = i g0 g1 g2 g3, exact Gaussian rationals), not with GA.py.
Dictionary: the entity's e (Q(e) = 1, anticommuting with spacetime vectors) <-> gamma5; its scalar part <.>_0 <-> tr/4.
Also: the counts of (iii)(b),(c) from hypercharges and weights by hand-coded representation theory."""
from fractions import Fraction as F


class Cx:
    __slots__ = ("r", "i")

    def __init__(self, r, i=0):
        self.r, self.i = F(r), F(i)

    def __add__(s, o):
        o = o if isinstance(o, Cx) else Cx(o)
        return Cx(s.r + o.r, s.i + o.i)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, Cx) else Cx(o)
        return Cx(s.r - o.r, s.i - o.i)

    def __mul__(s, o):
        o = o if isinstance(o, Cx) else Cx(o)
        return Cx(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)

    __rmul__ = __mul__

    def __eq__(s, o):
        o = o if isinstance(o, Cx) else Cx(o)
        return s.r == o.r and s.i == o.i


def mat(rows):
    return [[x if isinstance(x, Cx) else Cx(x) for x in r] for r in rows]


def mm(*Ms):
    R = Ms[0]
    for M in Ms[1:]:
        R = [[sum((R[a][t] * M[t][b] for t in range(4)), Cx(0)) for b in range(4)] for a in range(4)]
    return R


def madd(*Ms):
    return [[sum((M[a][b] for M in Ms), Cx(0)) for b in range(4)] for a in range(4)]


def msc(c, M):
    c = c if isinstance(c, Cx) else Cx(c)
    return [[c * x for x in r] for r in M]


def tr(M):
    return sum((M[a][a] for a in range(4)), Cx(0))


I2 = [[1, 0], [0, 1]]
Z2 = [[0, 0], [0, 0]]
sig = [[[0, 1], [1, 0]], [[0, Cx(0, -1)], [Cx(0, 1), 0]], [[1, 0], [0, -1]]]


def block(A, B, C, D):
    return mat([list(A[0]) + list(B[0]), list(A[1]) + list(B[1]), list(C[0]) + list(D[0]), list(C[1]) + list(D[1])])


def neg2(A):
    return [[Cx(0) - (x if isinstance(x, Cx) else Cx(x)) for x in r] for r in A]


g0 = block(Z2, I2, I2, Z2)
gs = [block(Z2, s, neg2(s), Z2) for s in sig]
G = [g0] + gs
ONE = mat([[int(a == b) for b in range(4)] for a in range(4)])
g5 = msc(Cx(0, 1), mm(G[0], G[1], G[2], G[3]))
ETA = (1, -1, -1, -1)


def slash(v):
    return madd(*[msc(F(v[m]) * ETA[m], G[m]) for m in range(4)]) if any(v) else msc(0, ONE)


def dot(a, b):
    return sum(F(a[m]) * b[m] * ETA[m] for m in range(4))


def checks():
    ok = True
    # Clifford relations
    for m in range(4):
        for n in range(4):
            ok = ok and madd(mm(G[m], G[n]), mm(G[n], G[m])) == msc(2 * (ETA[m] if m == n else 0), ONE)
        ok = ok and madd(mm(G[m], g5), mm(g5, G[m])) == msc(0, ONE)
    ok = ok and mm(g5, g5) == ONE
    # (i) off shell: Pi((p - p')(V + A g5)) identity
    cases = [((5, 1, 2, 2), 4, (5, 4, 0, 0), 3, 2, 7), ((3, -1, 2, 5), 2, (1, 4, -2, 3), 5, -3, 1)]
    for p, m, pp, mp, V, A in cases:
        P = madd(slash(p), msc(m, ONE))
        PP = madd(slash(pp), msc(mp, ONE))
        VA = madd(msc(V, ONE), msc(A, g5))
        VmA = madd(msc(V, ONE), msc(-A, g5))
        lhs = mm(PP, slash([p[i] - pp[i] for i in range(4)]), VA, P)
        rhs = madd(msc((F(m) - mp) * V, mm(PP, P)), msc(-(F(m) + mp) * A, mm(PP, g5, P)),
                   msc(dot(p, p) - F(m) ** 2, mm(PP, VmA)), msc(-(dot(pp, pp) - F(mp) ** 2), mm(VA, P)))
        ok = ok and lhs == rhs
    # (iv): tr[u (v + a g5)(l + m) w (v + a g5)(l' + m)] = 4 * [(v^2 + a^2) N_V/4 - 2 a^2 m^2 u.w] + pseudoscalar part
    # (the pseudoscalar part: tr(g5 u l w l') = -4 i eps(u, l, w, l') in this rep; it is the I5 part)
    loops = [((3, 1, -2, 5), (1, 2, 0, -1), 2, 3, -2, (1, 0, 2, -1), (0, 3, 1, 1)),
             ((2, 0, 7, 1), (4, -1, 1, 3), 5, 1, 4, (2, -1, 0, 4), (1, 1, -3, 0))]
    defect = []
    for l, k, m, v, a, u, w in loops:
        lp = [l[i] - k[i] for i in range(4)]
        ins = madd(msc(v, ONE), msc(a, g5))
        L = madd(slash(l), msc(m, ONE))
        Lp = madd(slash(lp), msc(m, ONE))
        full = tr(mm(slash(u), ins, L, slash(w), ins, Lp))
        NV = tr(mm(slash(u), L, slash(w), Lp))
        eps_part = tr(mm(g5, slash(u), slash(l), slash(w), slash(lp)))
        # real part: (v^2 + a^2) NV - 8 a^2 m^2 u.w ; the rest is v a times the pseudoscalar trace (times -2)
        ok = ok and full == NV * (F(v) ** 2 + F(a) ** 2) + Cx(-8 * F(a) ** 2 * F(m) ** 2 * dot(u, w)) \
            + eps_part * (-2 * F(v) * F(a)) * Cx(1) * Cx(1)
        # contraction with k
        con = tr(mm(slash(k), ins, L, slash(w), ins, Lp))
        D, Dp = dot(l, l) - F(m) ** 2, dot(lp, lp) - F(m) ** 2
        ok = ok and con == Cx((F(v) ** 2 + F(a) ** 2) * 4 * (D * dot(w, lp) - Dp * dot(w, l))
                              - 8 * F(a) ** 2 * F(m) ** 2 * dot(k, w))
        defect.append(-8 * F(a) ** 2 * F(m) ** 2 * dot(k, w))
    return ok, defect


def counts():
    # left-handed components of the particle half: (name, su3 dim, su2 dim, Y, slot number n)
    comps = [("nu^c", 1, 1, F(0), 0), ("u^c", 3, 1, F(-2, 3), 0), ("Q", 3, 2, F(1, 6), 1), ("L", 1, 2, F(-1, 2), 1),
             ("e^c", 1, 1, F(1), 2), ("d^c", 3, 1, F(1, 3), 2)]
    dims = sum(c[1] * c[2] for c in comps)
    # colour-invariant Dirac pairings: slot 1 with even slot, su3: 3 x 3bar or 1 x 1 (u^c, d^c are 3bar)
    forms = []
    for a in comps:
        for b in comps:
            if a[4] == 1 and a[4] != b[4] and b[4] % 2 == 0 and a[1] == b[1]:
                forms.append((a[0], b[0], a[2] * b[2], -(a[3] + b[3])))
    return dims, forms


if __name__ == "__main__":
    ok, defect = checks()
    print("matrix checks of (i) and (iv):", ok, "defects", defect)
    dims, forms = counts()
    print("dim particle half", dims, "colour-invariant Dirac forms", forms,
          "total dimension", sum(f[2] for f in forms))
