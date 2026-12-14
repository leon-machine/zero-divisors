"""I3 scratch. (b) Green's ansatz for the commutator lift, one degree of freedom, orders p = 2, 3.
Each copy: polynomials in x_a, q_a = x_a (multiplication), d_a = d/dx_a, [d_a, q_a] = 1.
Klein factor k_a = (-1)^(degree in x_a). Copy a of a generator: K_1 ... K_{a-1} times (alpha q_a + beta d_a).
The sum zhat(alpha, beta) = sum_a of these. A((a,b),(a',b')) = b a' - a b' is the antisymmetric form
(so that [zhat_1copy(psi), zhat_1copy(phi)] = A(psi, phi))."""
from fractions import Fraction as F
from itertools import product


def padd(a, b, c=1):
    out = dict(a)
    for m, v in b.items():
        out[m] = out.get(m, 0) + c * v
        if out[m] == 0:
            del out[m]
    return out


def op_q(a, f):
    out = {}
    for m, v in f.items():
        mm = list(m); mm[a] += 1
        out[tuple(mm)] = v
    return out


def op_d(a, f):
    out = {}
    for m, v in f.items():
        if m[a]:
            mm = list(m); mm[a] -= 1
            out[tuple(mm)] = v * m[a]
    return out


def op_klein(a, f):
    return {m: v * (-1) ** m[a] for m, v in f.items()}


def copy(a, psi, f):
    al, be = psi
    g = padd({k: al * v for k, v in op_q(a, f).items()}, {k: be * v for k, v in op_d(a, f).items()})
    for b in range(a):
        g = op_klein(b, g)
    return {k: v for k, v in g.items() if v != 0}


def zhat(p, psi, f):
    out = {}
    for a in range(p):
        out = padd(out, copy(a, psi, f))
    return out


def A(psi, phi):
    return psi[1] * phi[0] - psi[0] * phi[1]


def test(p, deg):
    monos = [m for m in product(range(deg + 1), repeat=p) if sum(m) <= deg]
    psis = [(F(1), F(0)), (F(0), F(1)), (F(2), F(3)), (F(1), F(-1))]
    ok_tri, number, anti = True, True, True
    for m in monos:
        f = {m: F(1)}
        for psi in psis:
            for phi in psis:
                # cross anticommutators of different copies vanish
                for a in range(p):
                    for b in range(p):
                        if a != b:
                            s = padd(copy(a, psi, copy(b, phi, f)), copy(b, phi, copy(a, psi, f)))
                            anti = anti and not s
                # bracket [zhat psi, zhat phi] f  versus  p A f
                br = padd(zhat(p, psi, zhat(p, phi, f)), zhat(p, phi, zhat(p, psi, f)), -1)
                number = number and br == {k: p * A(psi, phi) * v for k, v in f.items() if p * A(psi, phi) * v}
                for chi in psis:
                    def anticomm(g):
                        return padd(zhat(p, psi, zhat(p, phi, g)), zhat(p, phi, zhat(p, psi, g)))
                    lhs = padd(anticomm(zhat(p, chi, f)), zhat(p, chi, anticomm(f)), -1)
                    rhs = padd({k: 2 * A(phi, chi) * v for k, v in zhat(p, psi, f).items()},
                               {k: 2 * A(psi, chi) * v for k, v in zhat(p, phi, f).items()})
                    rhs = {k: v for k, v in rhs.items() if v != 0}
                    ok_tri = ok_tri and lhs == rhs
    print('order', p, 'monomials', len(monos), '| copies anticommute:', anti, '| trilinear relation holds:', ok_tri,
          '| bracket is the number p A:', number)
    # energy: (1/2){d, q} summed = sum_a (x_a d_a + 1/2): lowest value p/2 on the constant
    one = {tuple([0] * p): F(1)}
    q, d = (F(1), F(0)), (F(0), F(1))
    e = padd(zhat(p, d, zhat(p, q, one)), zhat(p, q, zhat(p, d, one)))
    print('   (1/2){d, q} on the constant:', {k: v / 2 for k, v in e.items()})


for p in (1, 2, 3):
    test(p, 3)
