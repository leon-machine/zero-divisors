"""Equal-time relations of the densities of the scalar field and of the Maxwell field, as identities between
Hamiltonian flows on polynomial data.  For free fields every flow is a linear map A_F of the field data,
A_F(z) = {z, F}, and A_{F,G} = [A_F, A_G] = A_F A_G - A_G A_F."""
from fractions import Fraction as F
from closure import Poly, ZERO, ONE

X = [Poly.var(i) for i in range(3)]


def d(f, i):
    out = {}
    for e, c in f.d.items():
        if e[i]:
            ee = list(e); ee[i] -= 1
            out[tuple(ee)] = out.get(tuple(ee), 0) + c * e[i]
    return Poly(out)


def rnd(seed, deg=3):
    n = seed
    f = ZERO
    for a in range(deg + 1):
        for b in range(deg + 1 - a):
            for c in range(deg + 1 - a - b):
                n = (n * 37 + 11) % 103
                co = F((n % 9) - 4, 1 + (n % 5))
                if co:
                    f = f + (X[0] ** a if False else ONE) * co * mono(a, b, c)
    return f


def mono(a, b, c):
    r = ONE
    for _ in range(a): r = r * X[0]
    for _ in range(b): r = r * X[1]
    for _ in range(c): r = r * X[2]
    return r


def eq(a, b):
    return (a - b).is_zero()


def curl(V):
    return [d(V[2], 1) - d(V[1], 2), d(V[0], 2) - d(V[2], 0), d(V[1], 0) - d(V[0], 1)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def div(V):
    return d(V[0], 0) + d(V[1], 1) + d(V[2], 2)


# ---------------- scalar field: z = (phi, w), E = w^2/2 + (d phi)^2/2 + m^2 phi^2/2, P_i = w d_i phi
MS = F(3, 2)


def sE(N):
    def A(z):
        phi, w = z
        return (N * w, sum((d(N * d(phi, i), i) for i in range(3)), ZERO) - N * phi * MS)
    return A


def sP(xi):
    def A(z):
        phi, w = z
        return (sum((xi[i] * d(phi, i) for i in range(3)), ZERO), sum((d(xi[i] * w, i) for i in range(3)), ZERO))
    return A


def sS(Th):
    """flow of int Th_ij S_ij, S_ij = d_i phi d_j phi + delta_ij (w^2/2 - (d phi)^2/2 - m^2 phi^2/2)."""
    tr = Th[0][0] + Th[1][1] + Th[2][2]
    def A(z):
        phi, w = z
        dw = ZERO
        for i in range(3):
            for j in range(3):
                dw = dw + d((Th[i][j] + Th[j][i]) * d(phi, j), i)
            dw = dw - d(tr * d(phi, i), i)
        dw = dw + tr * phi * MS
        return (tr * w, dw)
    return A


def comm(A, B):
    def C(z):
        a, b = A(B(z)), B(A(z))
        return tuple(x - y for x, y in zip(a, b))
    return C


def zeq(a, b):
    return all(eq(x, y) for x, y in zip(a, b))


def lin(*terms):
    def A(z):
        out = None
        for c, T in terms:
            v = T(z)
            v = tuple(x * c for x in v)
            out = v if out is None else tuple(x + y for x, y in zip(out, v))
        return out
    return A


N, M = rnd(1, 2), rnd(2, 2)
xi = [rnd(3, 2), rnd(4, 2), rnd(5, 2)]
eta = [rnd(6, 2), rnd(7, 2), rnd(8, 2)]
z = (rnd(9), rnd(10))
v = [N * d(M, i) - M * d(N, i) for i in range(3)]
print("scalar DS1 {E[N],E[M]} = P[N dM - M dN]:", zeq(comm(sE(N), sE(M))(z), sP(v)(z)))
xdN = sum((xi[i] * d(N, i) for i in range(3)), ZERO)
Th = [[N * d(xi[j], i) for j in range(3)] for i in range(3)]
print("scalar DS2 {E[N],P[xi]} = -E[xi.dN] + S[N d_i xi_j]:",
      zeq(comm(sE(N), sP(xi))(z), lin((-1, sE(xdN)), (1, sS(Th)))(z)))
br = [sum((eta[k] * d(xi[i], k) - xi[k] * d(eta[i], k) for k in range(3)), ZERO) for i in range(3)]
print("scalar DS3 {P[eta],P[xi]} = P[eta.d xi - xi.d eta]:", zeq(comm(sP(eta), sP(xi))(z), sP(br)(z)))

# ---------------- Maxwell: z = (E1,E2,E3,B1,B2,B3); {E_i(x), B_j(y)} = -eps_ijk d_k delta
def mflow(e, b):
    """flow of a functional with gradients e = dG/dE, b = dG/dB: dE = curl b, dB = -curl e."""
    return tuple(curl(b)) + tuple(-c for c in curl(e))


def mE(N):
    def A(z):
        E, B = list(z[:3]), list(z[3:])
        return mflow([N * x for x in E], [N * x for x in B])
    return A


def mP(xi):
    """P_i = -(E x B)_i: G = -int xi.(E x B): dG/dE = -(B x xi), dG/dB = -(xi x E)."""
    def A(z):
        E, B = list(z[:3]), list(z[3:])
        return mflow([-c for c in cross(B, xi)], [-c for c in cross(xi, E)])
    return A


def mS(Th):
    tr = Th[0][0] + Th[1][1] + Th[2][2]
    def A(z):
        E, B = list(z[:3]), list(z[3:])
        e = [sum((-(Th[i][j] + Th[j][i]) * E[j] for j in range(3)), ZERO) + tr * E[i] for i in range(3)]
        b = [sum((-(Th[i][j] + Th[j][i]) * B[j] for j in range(3)), ZERO) + tr * B[i] for i in range(3)]
        return mflow(e, b)
    return A


z = tuple(rnd(20 + i) for i in range(6))
print("Maxwell translation: P[const xi] moves E by xi.dE - xi div E:",)
c = [ONE * 2, ONE * (-1), ONE * 3]
out = mP(c)(z)
print("   ", all(eq(out[i], sum((c[k] * d(z[i], k) for k in range(3)), ZERO) - c[i] * div(list(z[:3]))) for i in range(3)))
print("Maxwell DS1:", zeq(comm(mE(N), mE(M))(z), mP(v)(z)))
r1 = comm(mE(N), mP(xi))(z)
r2 = lin((-1, mE(xdN)), (1, mS(Th)))(z)
print("Maxwell DS2:", zeq(r1, r2))
if not zeq(r1, r2):
    # is the difference proportional to div E, div B ?
    zz = z
    print("   nonzero comps:", [not eq(a, b) for a, b in zip(r1, r2)])
r1 = comm(mP(eta), mP(xi))(z); r2 = mP(br)(z)
print("Maxwell DS3:", zeq(r1, r2), [not eq(a, b) for a, b in zip(r1, r2)])

print("--- on fields with div E = div B = 0")
a = [rnd(30 + i, 4) for i in range(3)]; b = [rnd(40 + i, 4) for i in range(3)]
z = tuple(curl(a)) + tuple(curl(b))
print("div:", div(list(z[:3])).is_zero(), div(list(z[3:])).is_zero())
print("Maxwell DS1:", zeq(comm(mE(N), mE(M))(z), mP(v)(z)))
r1 = comm(mE(N), mP(xi))(z)
r2 = lin((-1, mE(xdN)), (1, mS(Th)))(z)
print("Maxwell DS2:", zeq(r1, r2))
r1 = comm(mP(eta), mP(xi))(z); r2 = mP(br)(z)
print("Maxwell DS3:", zeq(r1, r2))
