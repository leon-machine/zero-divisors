"""Exact rational and rational-interval tools for the real texture with no 120 (work copy; the entity's check
carries its own copy)."""
from fractions import Fraction as Fr

class Iv(object):
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi=None):
        lo = Fr(lo); hi = lo if hi is None else Fr(hi)
        assert lo <= hi
        self.lo, self.hi = lo, hi
    def __add__(self, o):
        o = iv(o); return Iv(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__
    def __neg__(self): return Iv(-self.hi, -self.lo)
    def __sub__(self, o): return self + (-iv(o))
    def __rsub__(self, o): return iv(o) - self
    def __mul__(self, o):
        o = iv(o); p = (self.lo*o.lo, self.lo*o.hi, self.hi*o.lo, self.hi*o.hi)
        return Iv(min(p), max(p))
    __rmul__ = __mul__
    def inv(self):
        assert self.lo > 0 or self.hi < 0
        return Iv(1/self.hi, 1/self.lo)
    def __truediv__(self, o): return self*iv(o).inv()
    def __rtruediv__(self, o): return iv(o)*self.inv()
    def sq(self):
        if self.lo >= 0: return Iv(self.lo**2, self.hi**2)
        if self.hi <= 0: return Iv(self.hi**2, self.lo**2)
        return Iv(0, max(self.lo**2, self.hi**2))
    def within(self, lo, hi): return Fr(lo) <= self.lo and self.hi <= Fr(hi)
    def width(self): return self.hi - self.lo
    def __repr__(self): return "[%.12g, %.12g]" % (float(self.lo), float(self.hi))

def iv(x): return x if isinstance(x, Iv) else Iv(x)

def trunc(x, k=40):
    """outward rounding of an interval to denominators 10^k (keeps the numbers short)."""
    s = 10**k
    lo = Fr((x.lo*s).__floor__(), s); hi = Fr((x.hi*s).__ceil__(), s)
    return Iv(lo, hi)

J3 = [[Fr(1)]*3 for _ in range(3)]
def texture(c0, c1, c2):
    """J + c0 E + c1 O1 + c2 O2."""
    c0, c1, c2 = Fr(c0), Fr(c1), Fr(c2)
    return [[1 + c1, Fr(1), 1 + c2], [Fr(1), 1 - c1, 1 - c2], [1 + c2, 1 - c2, 1 + c0]]
def mmul(A, B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def light_matrix(b0, b1, b2, rho):
    """N = G (Pi + J/(3 rho)) G, the light matrix in units d^2/alpha."""
    G = texture(b0, b1, b2); rho = Fr(rho)
    K = [[(1 if i == j else 0) - Fr(1, 3) + 1/(3*rho) for j in range(3)] for i in range(3)]
    return mmul(mmul(G, K), G)
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))
def adj3(M):
    c = [[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != i]; s = [k for k in range(3) if k != j]
            c[j][i] = (-1)**(i + j)*(M[r[0]][s[0]]*M[r[1]][s[1]] - M[r[0]][s[1]]*M[r[1]][s[0]])
    return c
def invariants(M):
    tr = M[0][0] + M[1][1] + M[2][2]; A = adj3(M)
    return tr, A[0][0] + A[1][1] + A[2][2], det3(M)
def charval(M, x):
    tr, e2, d = invariants(M); return x**3 - tr*x**2 + e2*x - d
def isolate(M, guesses, digits=30):
    """rational brackets of the three eigenvalues from approximate guesses; each bracket has a sign change of the
    characteristic polynomial and the three are disjoint, so each holds exactly one eigenvalue."""
    tr, e2, d = invariants(M)
    p = lambda x: x**3 - tr*x**2 + e2*x - d
    out = []
    for g in guesses:
        g = Fr(g).limit_denominator(10**(digits + 5)); h = Fr(1, 10**digits)*max(1, abs(g))
        lo, hi = g - h, g + h
        k = 0
        while p(lo)*p(hi) > 0:
            h *= 4; lo, hi = g - h, g + h; k += 1
            assert k < 60
        if p(lo) == 0: hi = lo
        elif p(hi) == 0: lo = hi
        out.append(Iv(lo, hi))
    s = sorted(out, key=lambda t: t.lo)
    assert s[0].hi < s[1].lo and s[1].hi < s[2].lo
    return out
def projector(M, lam):
    """adj(lam - M)/p'(lam) as an interval matrix: the projector on the eigenline of a simple eigenvalue."""
    tr, e2, d = invariants(M); A = adj3(M); lam = iv(lam)
    l2 = lam.sq()
    dp = 3*l2 - 2*tr*lam + e2
    P = [[(l2*(1 if i == j else 0) + lam*(M[i][j] - (tr if i == j else 0)) + A[i][j])/dp for j in range(3)] for i in range(3)]
    return P
def overlap2(P, Q):
    return sum((P[i][j]*Q[j][i] for i in range(3) for j in range(3)), Iv(0))
def absiv(x):
    if x.lo >= 0: return x
    if x.hi <= 0: return -x
    return Iv(0, max(-x.lo, x.hi))

W = dict(D21=(Fr(73, 10**6), Fr(77, 10**6)), D31=(Fr(245, 10**5), Fr(255, 10**5)),
         s12=(Fr(275, 1000), Fr(345, 1000)), s23=(Fr(430, 1000), Fr(597, 1000)), s13=(Fr(2023, 10**5), Fr(2409, 10**5)),
         mt=(Fr(594, 10**4), Fr(596, 10**4)), em=(Fr(483, 10**5), Fr(484, 10**5)))

def analyse(a, b, rho, eg, ng, ordering='NO', digits=30):
    """a, b: rational triples; rho rational; eg, ng: approximate eigenvalues (charged sorted e, mu, tau by modulus;
    light matrix sorted by modulus). Returns enclosures of every observable."""
    Me = texture(*a); N = light_matrix(b[0], b[1], b[2], rho)
    le = isolate(Me, eg, digits); ln = isolate(N, ng, digits)
    Pe = [projector(Me, l) for l in le]; Pn = [projector(N, l) for l in ln]
    me = [absiv(l) for l in le]; mn = [absiv(l) for l in ln]
    if ordering == 'NO':
        order = [0, 1, 2]
    else:
        order = [1, 2, 0]   # nu1, nu2 the heavy pair, nu3 the lightest
    m = [mn[k] for k in order]; Pn = [Pn[k] for k in order]
    U2 = [[trunc(overlap2(Pe[i], Pn[j])) for j in range(3)] for i in range(3)]
    s13 = U2[0][2]; s12 = U2[0][1]/(1 - s13); s23 = U2[1][2]/(1 - s13)
    D21 = m[1].sq() - m[0].sq()
    D31 = (m[2].sq() - m[0].sq()) if ordering == 'NO' else (m[1].sq() - m[2].sq())   # IO: |Dm32|
    light = m[0] if ordering == 'NO' else m[2]
    return dict(em=me[0]/me[1], mt=me[1]/me[2], s12=s12, s23=s23, s13=s13, D21=D21, D31=D31, light=light,
                msum=m[0] + m[1] + m[2], U2=U2, signs=[(1 if l.lo > 0 else (-1 if l.hi < 0 else 0)) for l in ln], m=m,
                esigns=[(1 if l.lo > 0 else -1) for l in le])
def verdict(o, light_max=None):
    """exact tests: every dimensionless observable inside its stored window; a scale exists putting both splittings
    in their windows; the smallest lightest mass (eV) over those scales, as an upper bound, and the sum."""
    ok = (o['em'].within(*W['em']) and o['mt'].within(*W['mt']) and o['s12'].within(*W['s12'])
          and o['s23'].within(*W['s23']) and o['s13'].within(*W['s13']))
    # scale^2 window: s2 in (max(lo21/D21, lo31/D31), min(hi21/D21, hi31/D31)), certified with interval ends
    s2lo = max(W['D21'][0]/o['D21'].lo, W['D31'][0]/o['D31'].lo)      # an upper bound of the true lower end
    s2hi = min(W['D21'][1]/o['D21'].hi, W['D31'][1]/o['D31'].hi)      # a lower bound of the true upper end
    scale_ok = o['D21'].lo > 0 and o['D31'].lo > 0 and s2lo < s2hi
    return ok, scale_ok, s2lo, s2hi
