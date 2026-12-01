"""R1 recomputation C (second entity): the mixed system with SYMBOLIC constants f0, c, z, m2 (sympy, exact), in
index form with eta = diag(1,-1,-1,-1), at rational momenta. Independent of the entity's GA engine and of its
sampled constants. Also: the z = 0 case and stored model C; the Yukawa strength of the massive mode."""
import itertools
import sympy as sp

f0, c, z, m2 = sp.symbols("f0 c z m2")
eta = sp.diag(1, -1, -1, -1)
R4 = range(4)


def low(p):
    return sp.Matrix([eta[i, i] * p[i] for i in R4])


def Qf(p):
    return sum(eta[i, i] * p[i] ** 2 for i in R4)


def pair(A, B):
    # <A, B> = A_{mu nu} B^{mu nu}
    return sum(A[m, n] * B[m, n] * eta[m, m] * eta[n, n] for m in R4 for n in R4)


def tr(A):
    return sum(eta[m, m] * A[m, m] for m in R4)


def G(h, p):
    pl = low(p)
    Q = Qf(p)
    hp = sp.Matrix([sum(h[m, n] * p[m] for m in R4) for n in R4])   # (h(p))_nu, covariant
    php = sum(hp[n] * p[n] for n in R4)
    tau = tr(h)
    return sp.Matrix(4, 4, lambda m, n: sp.Rational(1, 2) * (Q * h[m, n] + tau * pl[m] * pl[n]
                                                            - pl[m] * hp[n] - hp[m] * pl[n])
                     - sp.Rational(1, 2) * eta[m, n] * (Q * tau - php))


def Cp(p):
    pl = low(p)
    return Qf(p) * eta - pl * pl.T


def Rsc(h, p):
    return -tr(G(h, p))


def system(h, chi, p):
    return (f0 * G(h, p) + 2 * c * Cp(p) * chi, z * (Qf(p) - m2) * chi + c * Rsc(h, p))


hs = sp.symbols("h0:10")
GEN = sp.zeros(4, 4)
k = 0
for m in R4:
    for n in range(m, 4):
        GEN[m, n] = GEN[n, m] = hs[k]
        k += 1
chi1, chi2 = sp.symbols("chi1 chi2")
ok = {}
P1 = [3, 1, 0, 2]   # Q = 4
P2 = [0, 1, 2, 2]   # Q = -9
for p in (P1, P2):
    Q = Qf(p)
    ok.setdefault("G[id] = -C_p", []).append(sp.simplify(G(eta, p) + Cp(p)) == sp.zeros(4, 4))
    ok.setdefault("R[h] = <h, C_p>", []).append(sp.expand(Rsc(GEN, p) - pair(GEN, Cp(p))) == 0)
    ok.setdefault("C_p(p) = 0", []).append(all(sp.expand(sum(Cp(p)[m, n] * p[m] for m in R4)) == 0 for n in R4))
    # (iii) frame change, symbolic constants
    a = 2 * c / f0
    X = system(GEN + a * chi1 * eta, chi1, p)
    zeta = z + 6 * c ** 2 / f0
    ok.setdefault("(iii) frame change", []).append(
        sp.simplify(X[0] - f0 * G(GEN, p)) == sp.zeros(4, 4)
        and sp.simplify(X[1] - ((zeta * Q - z * m2) * chi1 + c * Rsc(GEN, p))) == 0)
    # symmetry of the form <h1, M1> + 2 chi1 M2
    hs2 = sp.symbols("g0:10")
    GEN2 = sp.zeros(4, 4)
    k = 0
    for m in R4:
        for n in range(m, 4):
            GEN2[m, n] = GEN2[n, m] = hs2[k]
            k += 1
    A1 = system(GEN2, chi2, p)
    A2 = system(GEN, chi1, p)
    ok.setdefault("symmetric form", []).append(
        sp.expand(pair(GEN, A1[0]) + 2 * chi1 * A1[1] - pair(GEN2, A2[0]) - 2 * chi2 * A2[1]) == 0)
    # exchange with a conserved source T = Pi S Pi and a second one T1
    pl = low(p)
    Pi = sp.eye(4) - sp.Matrix(4, 4, lambda m, n: p[m] * pl[n]) / Q        # mixed projector
    S0 = sp.Matrix([[2, 1, 0, 3], [1, 4, -1, 0], [0, -1, 5, 2], [3, 0, 2, 1]])
    S1 = sp.Matrix([[1, 0, 2, 0], [0, 2, 0, 1], [2, 0, 3, 0], [0, 1, 0, 5]])
    T = Pi.T * S0 * Pi
    T1 = Pi.T * S1 * Pi
    assert all(sp.expand(sum(T[m, n] * p[m] for m in R4)) == 0 for n in R4)
    hp_ = 2 * (T - sp.Rational(1, 2) * eta * tr(T)) / (f0 * Q)
    chi = (c * tr(T) / f0) / (zeta * Q - z * m2)
    h = hp_ + 2 * c / f0 * chi * eta
    X = system(h, chi, p)
    ok.setdefault("(iii) solution solves", []).append(sp.simplify(X[0] - T) == sp.zeros(4, 4) and sp.simplify(X[1]) == 0)
    B = pair(T1, T) - sp.Rational(1, 2) * tr(T1) * tr(T)
    beta_p = c ** 2 / (f0 * zeta) * Q / (Q - z * m2 / zeta)
    ok.setdefault("(iii) exchange", []).append(sp.simplify(sp.Rational(1, 2) * pair(T1, h) - (B + beta_p * tr(T1) * tr(T)) / (f0 * Q)) == 0)
    # (iv) massless: model A with beta = -6 c^2/(z f0 + 6 c^2)
    beta = -6 * c ** 2 / (z * f0 + 6 * c ** 2)
    hA = h.subs(m2, 0)
    SA = T + beta / 3 * tr(T) * (eta - pl * pl.T / Q)
    ok.setdefault("(iv) model A", []).append(sp.simplify(f0 * G(hA, p) - SA) == sp.zeros(4, 4))
    # (v) elimination, general j
    j = sp.Symbol("j")
    left = z * f0 * (Q - m2) * G(GEN, p) - 2 * c ** 2 * Cp(p) * Rsc(GEN, p)
    # from the system: f0 G + 2c C chi = T, z(Q - m2) chi = j - c R  =>  z(Q-m2) T = left + 2 c C j
    Tsys = system(GEN, (j - c * Rsc(GEN, p)) / (z * (Q - m2)), p)[0]
    ok.setdefault("(v) elimination", []).append(sp.simplify(z * (Q - m2) * Tsys - left - 2 * c * Cp(p) * j) == sp.zeros(4, 4))
    # z = 0 (excluded by (N)): scalar block a constant -w; chi = c R / w; then G + (2 c^2/(f0 w)) C R = T/f0,
    # model C exactly with constant mu = 2 c^2/(f0 w)
    wv = sp.Symbol("w")
    first = f0 * G(GEN, p) + 2 * c * Cp(p) * (c * Rsc(GEN, p) / wv)
    mu = 2 * c ** 2 / (f0 * wv)
    ok.setdefault("z = 0 gives model C exactly", []).append(
        sp.simplify(first / f0 - (G(GEN, p) + mu * Cp(p) * Rsc(GEN, p))) == sp.zeros(4, 4))

# Yukawa strength at spatial momentum: two bodies at rest, factor on the stored exchange
# entity system: 1 + 2 beta_p ; stored model C: 1 + (1/3) Q/(Q - 1/(3 mu))
Qs = sp.Symbol("Q")
zeta = z + 6 * c ** 2 / f0
beta_p = c ** 2 / (f0 * zeta) * Qs / (Qs - z * m2 / zeta)
strength = sp.simplify(2 * c ** 2 / (f0 * zeta))
print("Yukawa strength of the mixed system (coefficient of Q/(Q - M^2)):", sp.factor(strength),
      "; model C has 1/3; equal iff z f0 = 0:", sp.solve(sp.Eq(strength, sp.Rational(1, 3)), z))
print("massive pole of the mixed system: Q =", sp.simplify(z * m2 / zeta))
# (vi) velocities at p = e0
p = [1, 0, 0, 0]
sig = eta - sp.Matrix(4, 4, lambda m, n: (1 if m == n == 0 else 0))
s_, x_ = sp.symbols("s x")
X = system(s_ * sig, x_, p)
form = sp.expand(pair(s_ * sig, X[0]) + 2 * x_ * X[1]).subs(m2, 0)
Mf = sp.Matrix([[sp.diff(form, s_, 2) / 2, sp.diff(form, s_, x_) / 2], [sp.diff(form, s_, x_) / 2, sp.diff(form, x_, 2) / 2]])
print("(vi) form matrix:", Mf, " det:", sp.factor(Mf.det()), " inverse cross:", sp.factor(Mf.inv()[0, 1]))
# (vii) conformal value
v = sp.Symbol("v")
for p in (P1, P2, [1, 0, 0, 1]):
    X = system(2 * eta, -v, p)
    sol = sp.solve(list(X[0]) + [sp.expand(X[1])], [f0, c, m2], dict=True)
    print("(vii) at p =", p, ":", sol)
for kk, vv in ok.items():
    print(kk, all(vv))
