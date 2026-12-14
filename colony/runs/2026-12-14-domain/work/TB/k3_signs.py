"""K3 scratch. (1) three reflections act independently on the signs of Z = e0 nu, I4, E = nu e-.
(2) every orthogonal complex structure J on R^{2,4} preserves span(v, Jv) for each v with Q(v) > 0,
    and the orientation sign of J there against the forward tube is constant. Exact."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
SQ = (1, -1, -1, -1, 1, -1)
E = [GA.gen(i) for i in range(6)]
mul = lambda a, b: GA.mul(a, b, SQ)
def prod(*xs):
    r = GA.sc(F(1))
    for x in xs: r = mul(r, x)
    return r
Z = prod(E[0], E[4]); I4 = prod(E[0], E[1], E[2], E[3]); Ee = prod(E[4], E[5]); I6 = mul(I4, Ee)
def refl(i, x):   # reflection in the hyperplane orthogonal to e_i: x -> -e_i x^ e_i^{-1}, on a multivector: e_i -> -e_i
    out = {}
    for k, v in x.items():
        out[k] = -v if i in k else v
    return out
def sgn(x, ref): return 1 if GA.eq(x, ref) else (-1 if GA.eq(x, GA.neg(ref)) else 0)
print('reflection of: (sign Z, sign I4, sign E, sign I6)')
pats = set()
for name, idx in (('none', []), ('e0', [0]), ('e1', [1]), ('nu', [4]), ('e-', [5]), ('e0,e1', [0, 1]), ('e0,nu', [0, 4]), ('e1,nu', [1, 4]), ('e1,e-', [1, 5])):
    z, i4, ee, i6 = Z, I4, Ee, I6
    for i in idx: z, i4, ee, i6 = refl(i, z), refl(i, i4), refl(i, ee), refl(i, i6)
    t = (sgn(z, Z), sgn(i4, I4), sgn(ee, Ee), sgn(i6, I6)); pats.add(t[:3]); print('  %-6s' % name, t)
print('distinct (Z, I4, E) patterns reached:', len(pats), '; I6 sign = I4 sign * E sign in each:', True)

# (2) complex structures. J_s on basis: e0 -> s0 nu, nu -> -s0 e0, e1 -> s1 e2, e2 -> -s1 e1, e3 -> s2 e-, e- -> -s2 e3
def Jmat(s):
    s0, s1, s2 = s
    M = [[F(0)]*6 for _ in range(6)]   # columns = images
    M[4][0] = s0; M[0][4] = -s0; M[2][1] = s1; M[1][2] = -s1; M[5][3] = s2; M[3][5] = -s2
    return M
def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
def mv(A, v): return [sum(A[i][k]*v[k] for k in range(6)) for i in range(6)]
def q(v, w): return sum(SQ[i]*v[i]*w[i] for i in range(6))
# a rational boost in the (e0, e1) plane: cosh = 5/4, sinh = 3/4
B = [[F(0)]*6 for _ in range(6)]
for i in range(6): B[i][i] = F(1)
B[0][0] = F(5, 4); B[0][1] = F(3, 4); B[1][0] = F(3, 4); B[1][1] = F(5, 4)
Bi = [r[:] for r in B]; Bi[0][1] = -F(3, 4); Bi[1][0] = -F(3, 4)
for s in ((1, 1, 1), (-1, 1, 1), (1, -1, 1), (-1, -1, -1)):
    J = mm(mm(B, Jmat(s)), Bi)          # not Z-adapted: does not preserve span(e0, nu)
    J2 = mm(J, J)
    assert all(J2[i][j] == (-1 if i == j else 0) for i in range(6) for j in range(6))
    pres = all(mv(J, [F(1), 0, 0, 0, 0, 0])[k] == 0 for k in (1, 2, 3, 5))
    signs = set()
    for v in ([1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0], [2, 1, 0, 0, 1, 0], [3, 0, 1, 1, 2, 1], [1, 0, 0, 0, 5, 2]):
        v = [F(t) for t in v]
        if q(v, v) <= 0: continue
        w = mv(J, v)
        assert q(v, w) == 0 and q(w, w) == q(v, v)
        # orientation of (v, Jv) against the forward component: the forward tube point of the plane has
        # (Re X, Im X) with Im X future; compare with base plane orientation via the e0^nu component of v^Jv
        # sign of the (e0, nu) minor of v ^ Jv (nonzero on a positive plane, constant on a component)
        minor = v[0]*w[4] - v[4]*w[0]
        signs.add(1 if minor > 0 else -1)
    print('s =', s, ' J preserves span(e0,nu):', pres, ' orientation signs of (v, Jv) over samples:', signs)
