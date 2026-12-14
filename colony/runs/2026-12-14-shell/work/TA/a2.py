from h import *
import itertools

g0 = E[0]
s3 = m(E[3], E[0])
Is3 = m(I4, s3)
q = scal(F(1, 2), add(ONE, s3))
w = m(add(ONE, g0), q)
print("Is3 = g2 g1:", GA.eq(Is3, m(E[2], E[1])), " q^2=q", GA.eq(m(q, q), q))
IDEAL = [m({b: F(1)}, q) for b in BL]
print("dim Cl q", span_rank(IDEAL))
imgw = [m({b: F(1)}, w) for b in EVEN]
print("psi -> psi w: rank", span_rank(imgw), "in ideal", span_rank(IDEAL + imgw) == 8)
print("(psi Is3) w = (psi w) I4:", all(GA.eq(m({b: F(1)}, Is3, w), m({b: F(1)}, w, I4)) for b in EVEN),
      " (psi g0) w = psi w:", all(GA.eq(m({b: F(1)}, g0, w), m({b: F(1)}, w)) for b in EVEN))

MASSIVE = [((5, 3, 0, 0), 4), ((7, 2, 3, 0), 6), ((3, 2, 2, 0), 1), ((-5, 0, 0, 3), 4), ((9, 1, 4, 0), 8), ((1,0,0,1), 0), ((3,2,2,1),0),
           ((5, 3, 0, 0), 3), ((0, 1, 1, 3), 2)]
for c, mm in MASSIVE:
    k = vec(c)
    # even form amplitudes: k psi = m psi g0
    A = kernel_of(lambda x: sub(m(k, x), scal(mm, m(x, g0))), EVEN)
    Aw = [m(x, w) for x in A]
    a = sub(k, GA.sc(mm))
    # kernel of L_{k-m} on the ideal Cl q
    # parametrise ideal by a basis
    basis = []
    for x in IDEAL:
        if span_rank(basis + [x]) > len(basis):
            basis.append(x)
    cols = [comp(m(a, x)) for x in basis]
    M = [[cols[j][i] for j in range(8)] for i in range(16)]
    M = [r for r in M if any(r)]
    K = []
    if M:
        for v in GA.field_kernel(M):
            K.append(add(*[scal(v[j], basis[j]) for j in range(8)]))
    else:
        K = basis
    print(c, mm, "even-form amplitudes", len(A), "ker L_{k-m} on Cl q", len(K), "image under w equals kernel",
          span_rank(Aw) == len(A) and span_rank(Aw + K) == len(K) == len(A))

# Maxwell with source: k F = J  =>  F = k J / Q(k), needs k.J = 0 for F to be a bivector
print("== Maxwell")
for c in [(2, 0, 0, 0), (3, 1, 0, 2), (1, 2, 0, 0), (0, 1, 1, 3)]:
    k = vec(c)
    # J with k.J = 0
    J = None
    for jc in [(1, 2, -1, 3), (0, 1, 1, 0), (2, 1, 0, 0)]:
        # project
        al = mdot(c, jc) / Q(c)
        jj = tuple(F(jc[i]) - al * c[i] for i in range(4))
        J = vec(jj)
        Fv = scal(F(1) / Q(c), m(k, J))
        print(c, "F = kJ/Q grades", grades(Fv), "kF = J", GA.eq(m(k, Fv), J))
    Jbad = vec((1, 2, -1, 3))
    print("   non-conserved J: grades of kJ/Q", grades(scal(F(1) / Q(c), m(k, Jbad))))

# gravity: k R_k[h](B) = - Ric(B.k)
print("== gravity")
REC = [scal(ETA[i], E[i]) for i in range(4)]
def wedge(a, b): return scal(F(1, 2), sub(m(a, b), m(b, a)))
def bdotv(B, a): return grade(scal(F(1, 2), sub(m(B, a), m(a, B))), 1)
def vdotB(a, B): return grade(scal(F(1, 2), sub(m(a, B), m(B, a))), 1)
def happ(H, v):
    c = [v.get((i,), F(0)) for i in range(4)]
    # H as matrix of components H[a][b]: h(e_b) = sum_a H[a][b] e_a ; symmetric map means e_a . h(e_b) symmetric
    out = {}
    for a_ in range(4):
        val = sum(H[a_][b] * c[b] for b in range(4))
        if val != 0: out[(a_,)] = val
    return out
def sym_from(G):
    """G symmetric 4x4 (covariant components g_ab = e_a . h(e_b)); return mixed matrix."""
    return [[ETA[a_] * G[a_][b] for b in range(4)] for a_ in range(4)]
def riem(H, k, B): return scal(F(-1, 2), wedge(k, happ(H, bdotv(B, k))))
def ric(H, k, b):
    out = {}
    for a_ in range(4):
        out = add(out, vdotB(REC[a_], riem(H, k, wedge(E[a_], b))))
    return out
import random
random.seed(1)
ok_all = True
for c in [(2, 0, 0, 0), (3, 1, 0, 2), (1, 2, 0, 0), (0, 1, 1, 3), (1, 0, 0, 1), (3, 2, 2, 1), (-5, 3, 0, 4)]:
    k = vec(c)
    for trial in range(3):
        G = [[0] * 4 for _ in range(4)]
        for i in range(4):
            for j in range(i, 4):
                G[i][j] = G[j][i] = F(random.randint(-3, 3))
        H = sym_from(G)
        # check symmetric: e_a . h(e_b)
        for b in BIV:
            B = {b: F(1)}
            R = riem(H, k, B)
            lhs = m(k, R)
            rhs = scal(-1, ric(H, k, bdotv(B, k)))
            ok = GA.eq(lhs, rhs)
            # wedge part vanishes
            ok_all = ok_all and ok
            if Q(c) != 0:
                ok2 = GA.eq(R, scal(F(1) / Q(c), m(k, rhs)))
                ok_all = ok_all and ok2
    print(c, "k R(B) = -Ric(B.k) and R = -k Ric(B.k)/Q:", ok_all)
