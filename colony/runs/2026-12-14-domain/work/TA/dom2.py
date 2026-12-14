from dom import *
Z0 = mul(e0, nu)
def comm(a, b): return g.sub(mul(a, b), mul(b, a))
def Xc(x, y): return g.add(ReX(x, y), mul(I7, ImX(x, y)))
x, y = st(F(1, 2), 1, 0, F(-1, 3)), st(2, 1, 0, 0)
z = Zm(x, y)
print('Z X(m) = -I7 X(m):', eq(mul(z, Xc(x, y)), g.neg(mul(I7, Xc(x, y)))),
      ' Z X(mbar) = +I7 X(mbar):', eq(mul(z, Xc(x, g.neg(y))), mul(I7, Xc(x, g.neg(y)))),
      ' {X, Xbar}:', clean(g.add(mul(Xc(x, y), Xc(x, g.neg(y))), mul(Xc(x, g.neg(y)), Xc(x, y)))), '4Q(y)=', 4 * Q(y))
# equivariance under rotors: translation, dilation, boost, and the inversion-type rotor exp(t e0 nO)
def rot_apply(Rr, Rinv, A): return mul(Rr, A, Rinv)
def tube_of(Xcx):
    """normalise a complex null vector c X(m): return (x, y)."""
    # coefficient of n0: X = n0 + m - Q(m)/2 ninf ; n0 = (nu - em)/2, ninf = nu + em.  <X, ninf> = 1
    re = {b: c for b, c in Xcx.items() if len(b) == 1}
    im = g.neg(mul(I7, g.sub(Xcx, re)))  # Xc = re + I7 im  => im = -I7 (Xc - re)
    im = {b: c for b, c in im.items() if c != 0}
    a, b = ip(re, NINF), ip(im, NINF)       # c = a + I b
    d = a * a + b * b
    # (re + I im)/(a + I b) = ((re + I im)(a - I b))/d
    R = g.scal(1 / d, g.add(g.scal(a, re), g.scal(b, im)))
    S = g.scal(1 / d, g.sub(g.scal(a, im), g.scal(b, re)))
    xs = [R.get((i,), F(0)) for i in range(4)]
    ys = [S.get((i,), F(0)) for i in range(4)]
    return st(*xs), st(*ys), R, S
rotors = []
a = st(1, F(1, 2), 0, 0)
rotors.append(('translation', T(a), Tinv(a)))
r = F(3)
D = g.add(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(em, nu)))
Di = g.add(g.sc((r + 1 / r) / 2), g.scal(-(r - 1 / r) / 2, mul(em, nu)))
rotors.append(('dilation', D, Di))
B = g.add(g.sc(F(5, 4)), g.scal(F(3, 4), mul(e1, e0)))
Bi = g.add(g.sc(F(5, 4)), g.scal(F(-3, 4), mul(e1, e0)))
rotors.append(('boost', B, Bi))
c = st(0, 1, 2, 0)
Sc = g.add(g.sc(1), mul(c, NO)); Sci = g.sub(g.sc(1), mul(c, NO))
rotors.append(('special conformal', Sc, Sci))
# Cayley rotation in the (e0, nu) plane: (3 + 4 Z)/5
Rz = g.add(g.sc(F(3, 5)), g.scal(F(4, 5), Z0)); Rzi = g.sub(g.sc(F(3, 5)), g.scal(F(4, 5), Z0))
rotors.append(('central rotation of the base point', Rz, Rzi))
for name, Rr, Ri in rotors:
    assert eq(mul(Rr, Ri), g.sc(1))
    img = rot_apply(Rr, Ri, Xc(x, y))
    x2, y2, R2, S2 = tube_of(img)
    ok_null = eq(g.add(R2, mul(I7, S2)), Xc(x2, y2))
    print(name, '| image is X(m\') :', ok_null, '| Q(y\')', Q(y2), 'y0\'', y2.get((0,), 0), '| g Z g^-1 = Z_m\':', eq(rot_apply(Rr, Ri, z), Zm(x2, y2)))
# boundary: t Z_{x + I t y0} = N_x(y0) + t^2 P_{y0}
y0 = st(F(5, 4), F(3, 4), 0, 0)
N = mul(T(x), mul(y0, NO), Tinv(x))
dX = g.sub(y0, g.scal(ip(x, y0), NINF))
print('N_x(y0) = dX ^ X(x):', eq(N, mul(dX, X(x))), ' N^2:', clean(mul(N, N)), ' N.X(x):', clean(g.scal(F(1,2), comm(N, X(x)))))
for t in [F(1, 7), F(3)]:
    print(' t', t, eq(Zm(x, g.scal(t, y0)), g.add(g.scal(1 / t, N), g.scal(t, P(y0)))))
# de Sitter
H = F(2, 3); L = 3 * H * H
I = g.add(NINF, g.scal(L / 6, NO))
print('Q(I)=', Q(I), 'H^2=', H * H)
u = st(F(5, 4), F(3, 4), 0, 0)   # unit future timelike
n = st(F(5, 4) + F(3, 4) * 0 + 0, 0, 0, 0)
# null pair with n + n' = 2u in the plane (e0, e1): n = (u + s), n' = (u - s), s unit spacelike orthogonal to u in the plane
s = st(F(3, 4), F(5, 4), 0, 0)
assert Q(u) == 1 and Q(s) == -1 and ip(u, s) == 0
nn, nnp = g.add(u, s), g.sub(u, s)
G = lambda a: g.scal(F(1, 2), mul(a, I))
rho = 2 / H
zL = Zm(st(0, 0, 0, 0), g.scal(rho, u))
print('kappa Z_m = G_n + G_n\':', eq(g.scal(H, zL), g.add(G(nn), G(nnp))), ' = u I:', eq(g.scal(H, zL), mul(u, I)))
print('G_n = P_n + (L/12) n nO:', eq(G(nn), g.add(P(nn), g.scal(L / 12, mul(nn, NO)))))
K = g.scal(F(1, 2), mul(s, u))
Ep, Em = g.scal(1 / H, G(nn)), g.scal(1 / H, G(nnp))
print('[K,E+]=E+', eq(comm(K, Ep), Ep), '[K,E-]=-E-', eq(comm(K, Em), g.neg(Em)), '[E+,E-]=-2K', eq(comm(Ep, Em), g.scal(-2, K)), 'E+^2', clean(mul(Ep, Ep)), '[K,I]', clean(comm(K, I)))
Dd = g.sub(Ep, Em)
print('[K,Z]=D', eq(comm(K, zL), Dd), '[K,D]=Z', eq(comm(K, Dd), zL), '[Z,D]=4K', eq(comm(zL, Dd), g.scal(4, K)))
# other rho: is Z in span{K, G_n, G_n'}?
for rr in [F(1), rho, F(5)]:
    zz = Zm(st(0, 0, 0, 0), g.scal(rr, u))
    # solve zz = a Ep + b Em + c K by components
    resid = g.sub(zz, g.add(g.scal(rr * H / 2, Ep), g.scal(2 / (rr * H), Em)))
    print(' rho', rr, 'Z = (rho H/2) E+ + (2/(rho H)) E- ?', g.is_zero(resid))
# I in P_m  <=> x = s y, Q(y)(1+s^2) = 12/L
ss = F(3, 4)
yy = g.scal(F(4, 5) * rho, u); xx = g.scal(ss, yy)   # Q(y)(1+s^2) = (16/25)(25/16) rho^2
R, S = ReX(xx, yy), ImX(xx, yy)
aI, bI = ip(I, R) / Q(R), ip(I, S) / Q(S)
print('I in P_m for x = s y:', eq(I, g.add(g.scal(aI, R), g.scal(bI, S))), ' Q(y)(1+s^2) =', Q(yy) * (1 + ss * ss), '12/L =', 12 / L)
