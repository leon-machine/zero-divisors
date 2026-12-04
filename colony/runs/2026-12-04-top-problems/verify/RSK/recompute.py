"""Referee RSK: independent exact recomputation (plain Fractions, no GA.py, own data structures)."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

G = (1, -1, -1, -1)
def dot(u, w): return sum(F(G[i]) * u[i] * w[i] for i in range(4))

def rank(rows):
    rows = [list(map(F, r)) for r in rows]; rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def kernel(rows, ncol):
    # null space of matrix (rows) by rref
    rows = [list(map(F, r)) for r in rows]; piv = []; rk = 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        pv = rows[rk][c]; rows[rk] = [a / pv for a in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(ncol) if c not in piv]; out = []
    for fc in free:
        v = [F(0)] * ncol; v[fc] = F(1)
        for i, pc in enumerate(piv): v[pc] = -rows[i][fc]
        out.append(v)
    return out

def inertia(A):
    """(pos, neg, zero) of a symmetric rational matrix by congruence."""
    A = [list(map(F, r)) for r in A]; n = len(A); pos = neg = 0; alive = list(range(n))
    while alive:
        d = next((i for i in alive if A[i][i] != 0), None)
        if d is None:
            pr = next(((i, j) for i in alive for j in alive if i < j and A[i][j] != 0), None)
            if pr is None: break
            i, j = pr
            for c in range(n): A[i][c] += A[j][c]
            for r in range(n): A[r][i] += A[r][j]
            d = i
        pv = A[d][d]; pos += pv > 0; neg += pv < 0
        for i in alive:
            if i != d and A[i][d] != 0:
                f = A[i][d] / pv
                for c in range(n): A[i][c] -= f * A[d][c]
                for r in range(n): A[r][i] -= f * A[r][d]
        alive.remove(d)
    return pos, neg, n - pos - neg

ok = True
def say(label, cond):
    global ok; ok = ok and cond; print(("ok   " if cond else "BAD  ") + label)

# ---------- A. Krein entity: energy form by the field components (E^2 + B^2)/2, not by f a f
K = (5, 3, 4, 0)
def energy_density(eps):
    Fm = [[F(K[m] * eps[n] - K[n] * eps[m]) for n in range(4)] for m in range(4)]   # F^{mu nu}
    E2 = sum(Fm[i][0] ** 2 for i in (1, 2, 3)); B2 = Fm[1][2] ** 2 + Fm[1][3] ** 2 + Fm[2][3] ** 2
    return (E2 + B2) / 2
for eps, N in (((0, 0, 0, 1), 1), ((0, 4, -3, 0), 25), ((5, 3, 4, 7), 49), ((10, 10, 5, -2), 29)):
    say(f"A energy density of k^eps, eps={eps}: (E^2+B^2)/2 = N (k.g0)^2 with N = -Q(eps) = {N}",
        dot(K, eps) == 0 and energy_density(eps) == N * 25 and -dot(eps, eps) == N)

# ---------- B. invariant bilinear forms under the stabiliser of k, as 4x4 matrices (own generators)
def gen_matrix(a, b):          # L = a ^ b acting on vectors: L u = a (b.u) - b (a.u)
    return [[F(a[i]) * G[j] * b[j] - F(b[i]) * G[j] * a[j] for j in range(4)] for i in range(4)]
t1, t2 = (0, 0, 0, 1), (0, F(4, 5), F(-3, 5), 0)
gens = [gen_matrix(K, t1), gen_matrix(K, t2), gen_matrix(t1, t2)]
say("B the three generators fix k", all(all(sum(L[i][j] * K[j] for j in range(4)) == 0 for i in range(4)) for L in gens))
rows = []
for L in gens:                  # W(Lu, w) + W(u, Lw) = 0  <=>  L^T W + W L = 0
    for m in range(4):
        for n in range(4):
            row = [F(0)] * 16
            for i in range(4):
                row[i * 4 + n] += L[i][m]; row[m * 4 + i] += L[i][n]
            rows.append(row)
inv = kernel(rows, 16)
metric = [F(G[m]) if m == n else F(0) for m in range(4) for n in range(4)]
kk = [F(G[m] * K[m] * G[n] * K[n]) for m in range(4) for n in range(4)]
say("B invariant forms: dimension 2, spanned by g and k(x)k, all symmetric",
    len(inv) == 2 and rank(inv + [metric, kk]) == 2 and rank([metric, kk]) == 2)

# ---------- C. graded two-quantum Fock sector, N colours, ghost matrix A (own representation)
def build(N, A, k):
    """one-quantum basis: (colour a, mu) even [index 6a+mu], c_a [6a+4], cbar_a [6a+5] odd."""
    n = 6 * N; par = ([0] * 4 + [1, 1]) * N; gh = ([0] * 4 + [1, -1]) * N
    Q = [[F(0)] * n for _ in range(n)]     # Q[i][j]: coefficient of x_i in Q x_j
    for a in range(N):
        for b in range(N):
            for mu in range(4):
                Q[6 * a + 4][6 * b + mu] += -F(A[a][b]) * G[mu] * k[mu]     # Q(u e_b) = -(k.u) A_ab c_a
                Q[6 * b + mu][6 * a + 5] += F(A[a][b]) * k[mu]              # Q cbar_a = A_ab k e_b
    # one-quantum Krein Gram
    Kr = [[F(0)] * n for _ in range(n)]
    for a in range(N):
        for mu in range(4): Kr[6 * a + mu][6 * a + mu] = -F(G[mu])
        Kr[6 * a + 4][6 * a + 5] = Kr[6 * a + 5][6 * a + 4] = F(1)
    return n, par, gh, Q, Kr

def words2(n, par):
    return [(i, j) for i, j in combinations_with_replacement(range(n), 2) if not (i == j and par[i])]

def norm_word(i, j, par):
    if i <= j: return 1, (i, j)
    return (-1 if par[i] and par[j] else 1), (j, i)

def Q2(Q, par, n, vec):         # odd derivation on x_i x_j
    out = {}
    for (i, j), c in vec.items():
        for a in range(n):
            if Q[a][i] != 0:
                s, w = norm_word(a, j, par)
                if not (w[0] == w[1] and par[w[0]]): out[w] = out.get(w, F(0)) + c * s * Q[a][i]
            if Q[a][j] != 0:
                sg = -1 if par[i] else 1
                s, w = norm_word(i, a, par)
                if not (w[0] == w[1] and par[w[0]]): out[w] = out.get(w, F(0)) + c * sg * s * Q[a][j]
    return {w: c for w, c in out.items() if c != 0}

def form2(Kr, par, x, y):
    """<x1 x2, y1 y2> = <x1,y1><x2,y2> + s <x1,y2><x2,y1>, s = -1 when the exchanged pair is odd-odd
    (pairing convention: position-wise; fixed by requiring Q self-adjoint, tested below)."""
    tot = F(0)
    for (i, j), c in x.items():
        for (k, l), d in y.items():
            s = -1 if (par[k] and par[l]) else 1
            tot += c * d * (Kr[i][k] * Kr[j][l] + s * Kr[i][l] * Kr[j][k])
    return tot

def physical(N, A, k, conv=1):
    n, par, gh, Q, Kr = build(N, A, k)
    W = words2(n, par); g = lambda w: gh[w[0]] + gh[w[1]]
    S0 = [w for w in W if g(w) == 0]; Sm = [w for w in W if g(w) == -1]; Sp = [w for w in W if g(w) == 1]
    fm = (lambda x, y: form2(Kr, par, x, y)) if conv == 1 else None
    img = {w: Q2(Q, par, n, {w: F(1)}) for w in W}
    nil = all(not Q2(Q, par, n, img[w]) for w in W)
    sa = all(fm({a: F(1)}, img[b]) == fm(img[a], {b: F(1)}) for a in W for b in W)
    gram0 = [[fm({a: F(1)}, {b: F(1)}) for b in S0] for a in S0]
    r = rank([[img[w].get(t, F(0)) for t in S0] for w in Sm]) if Sm else 0
    ker = kernel([[img[w].get(t, F(0)) for w in S0] for t in Sp], len(S0)) if Sp else [[F(int(i == j)) for j in range(len(S0))] for i in range(len(S0))]
    kv = [{S0[i]: v[i] for i in range(len(S0)) if v[i] != 0} for v in ker]
    sig = inertia([[fm(a, b) for b in kv] for a in kv])
    return dict(nil=nil, sa=sa, pq=inertia(gram0), r=r, sig=sig, dims=(len(Sm), len(S0), len(Sp)), fm=fm, Q=Q, par=par, n=n)

one = physical(1, [[1]], K)
say(f"C one colour, two quanta: Q^2=0, self-adjoint, sectors {one['dims']}, (p,q)={one['pq']}, r={one['r']}, signature on ker = {one['sig']}",
    one['nil'] and one['sa'] and one['dims'] == (4, 11, 4) and one['pq'] == (7, 4, 0) and one['r'] == 4 and one['sig'] == (3, 0, 4))
e1, e2 = (0, 0, 0, 1), (0, 4, -3, 0)
def sym(u, w):
    out = {}
    for i in range(4):
        for j in range(4):
            if u[i] * w[j]:
                key = (min(i, j), max(i, j)); out[key] = out.get(key, F(0)) + F(u[i] * w[j])
    return out
reps = [sym(e1, e1), sym(e1, e2), sym(e2, e2)]
Gm = [[one['fm'](a, b) for b in reps] for a in reps]
say(f"C Gram of eps1^2, eps1 eps2, eps2^2 = {[[int(x) for x in r] for r in Gm]}", Gm == [[2, 0, 0], [0, 25, 0], [0, 0, 1250]]
    and all(not Q2(one['Q'], one['par'], one['n'], r) for r in reps))
for g, want in ((F(0), (15, (10, 0, 15))), (F(1, 2), (15, (10, 0, 15))), (F(1), (9, (16, 6, 9))), (F(-1), (9, (16, 6, 9))), (F(2), (15, (10, 0, 15)))):
    ph = physical(2, [[1, g], [g, 1]], K)
    say(f"C two colours, g={g}: nil/sa, (p,q)={ph['pq']}, r={ph['r']}, signature on ker={ph['sig']}",
        ph['nil'] and ph['sa'] and ph['pq'] == (25, 15, 0) and (ph['r'], ph['sig']) == want)
z = physical(2, [[1, 0], [0, 1]], (0, 0, 0, 0))
say(f"C zero momentum, two colours two quanta: r={z['r']}, signature {z['sig']}", z['r'] == 0 and z['sig'] == (25, 15, 0))

# ---------- D. ghost entity (iv): the tree tensors at the stated instance, own evaluation by components
p, pp = (5, 1, 2, 2), (-5, 1, 2, 2); k1, k2 = (5, 3, 4, 0), (5, -3, -4, 0)
add = lambda *v: tuple(sum(x) for x in zip(*v)); sc = lambda c, v: tuple(c * x for x in v)
say("D kinematics: p = p' + k1 + k2, Q(p) = Q(p') = 16, k1, k2 null, q^2 = 100",
    add(pp, k1, k2) == p and dot(p, p) == 16 == dot(pp, pp) and dot(k1, k1) == 0 == dot(k2, k2) and 2 * dot(k1, k2) == 100)
P = add(p, pp); q2 = 2 * dot(k1, k2)
def tau1(u, w): return dot(add(sc(2, p), sc(-1, k1)), u) * dot(add(sc(2, pp), k2), w) / (-2 * dot(p, k1))
def tau2(u, w): return dot(add(sc(2, pp), k1), u) * dot(add(sc(2, p), sc(-1, k2)), w) / (-2 * dot(p, k2))
def sigma(u, w): return (-dot(P, u) * dot(add(sc(2, k1), k2), w) + dot(P, add(k1, sc(-1, k2))) * dot(u, w) + dot(add(k1, sc(2, k2)), u) * dot(P, w)) / q2
def MS(u, w): return (tau1(u, w) + tau2(u, w)) / 2 - dot(u, w)
def MA(u, w, lam=-1): return (tau2(u, w) - tau1(u, w)) / 2 + lam * sigma(u, w)
basis = [tuple(F(int(i == m)) for i in range(4)) for m in range(4)]
al = dot(P, k2) / q2
say(f"D alpha-hat = P.k2/q^2 = {al}", al == F(11, 50) and dot(P, k1) / q2 == -al)
say("D M_S(k1, w) = 0 = M_S(u, k2)", all(MS(k1, b) == 0 and MS(b, k2) == 0 for b in basis))
say("D M_A(k1, w) = -alpha (k2.w), M_A(u, k2) = -alpha (k1.u)  [beta = -alpha]",
    all(MA(k1, b) == -al * dot(k2, b) and MA(b, k2) == -al * dot(k1, b) for b in basis))
say("D lambda = +1 or 0 does not close", any(MA(k1, b, 1) != x * dot(k2, b) for b in basis for x in [MA(k1, basis[0], 1) / dot(k2, basis[0])])
    and any(MA(k1, b, 0) != x * dot(k2, b) for b in basis for x in [MA(k1, basis[0], 0) / dot(k2, basis[0])]))
# M.M with raised indices: M^{mu nu} = sum over dual basis; M.M = sum_{mu nu} g^mm g^nn M(e_m, e_n)^2
def square(M): return sum(F(G[m] * G[n]) * M(basis[m], basis[n]) ** 2 for m in range(4) for n in range(4))
T = [(0, 0, 0, 1), (0, F(4, 5), F(-3, 5), 0)]
def tsum(M): return sum(M(a, b) ** 2 for a in T for b in T)
say(f"D M_A.M_A = {square(MA)}, transverse sum = {tsum(MA)}, difference = {square(MA) - tsum(MA)}",
    square(MA) == F(354409, 992250) and tsum(MA) == F(645898, 2480625) and square(MA) - tsum(MA) == 2 * al * al == F(121, 1250))
say(f"D M_S.M_S = transverse sum = {square(MS)}", square(MS) == tsum(MS) == F(5338, 3969))

# ---------- E. univalence: the density 1 + N^{-1/2} sum mu_n by explicit matrices (Jordan-Wigner, own route)
def kron(A, B): return [[a * b for a in ra for b in rb] for ra in A for rb in B]
def mmul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
X = [[F(0), F(1)], [F(1), F(0)]]; Z = [[F(1), F(0)], [F(0), F(-1)]]; I2 = [[F(1), F(0)], [F(0), F(1)]]
def majorana(n, N):
    M = [[F(1)]]
    for j in range(N): M = kron(M, Z if j < n else (X if j == n else I2))
    return M
N = 4; mus = [majorana(n, N) for n in range(N)]; d = 2 ** N
S = [[sum(m[i][j] for m in mus) for j in range(d)] for i in range(d)]
S2 = mmul(S, S)
say("E (sum of 4 Majoranas)^2 = 4 (Jordan-Wigner matrices)", S2 == [[F(4) if i == j else F(0) for j in range(d)] for i in range(d)])
rho = [[(F(1) if i == j else F(0)) + S[i][j] / 2 for j in range(d)] for i in range(d)]
say("E rho^2 = 2 rho, tr(rho mu_n)/16 = 1/2 for each n, attaining ||mu||^2/N = 1/4",
    mmul(rho, rho) == [[2 * x for x in r] for r in rho]
    and all(sum(mmul(rho, m)[i][i] for i in range(d)) / d == F(1, 2) for m in mus))
# the pair-count behind the continuous bound: area of |s-t|<tau in [0,T]^2 is 2 tau T - tau^2 (lattice analogue)
say("E lattice count of |s-t|<r in T x T equals (2r-1)T - r(r-1)", all(sum(1 for s in range(T_) for t in range(T_) if abs(s - t) < r) == (2 * r - 1) * T_ - r * (r - 1) for T_, r in ((10, 3), (12, 5), (9, 9))))

# ---------- F. slot entity: anomaly-free halvings for b = 1, 2, 3 (own enumeration over multiplicities)
def halvings(b):
    weak = {0: 1, 1: 2, 2: 1}; col = {0: 1, 1: 3, 2: 3, 3: 1}
    Y = lambda n, k: F(3 * n - 2 * k, 6); cnt = 0
    for c in product((0, 1), repeat=4):
        for pq in product(range(b + 1), repeat=2):
            mult = {(1, 1): pq[0], (1, 2): b - pq[0], (1, 3): pq[1], (1, 0): b - pq[1]}
            for kk in range(4): mult[(0, kk)] = c[kk]; mult[(2, 3 - kk)] = 1 - c[kk]
            su2 = sum(m * col[k] * Y(n, k) for (n, k), m in mult.items() if n == 1)
            su3 = sum(m * weak[n] * Y(n, k) * (1 if k == 1 else -1) for (n, k), m in mult.items() if k in (1, 2))
            # note: triplet (k=1) and antitriplet (k=2) contribute alike to [SU(3)]^2 U(1); recompute without the sign
            su3 = sum(m * weak[n] * Y(n, k) for (n, k), m in mult.items() if k in (1, 2))
            cub = sum(m * weak[n] * col[k] * Y(n, k) ** 3 for (n, k), m in mult.items())
            grav = sum(m * weak[n] * col[k] * Y(n, k) for (n, k), m in mult.items())
            su3cub = sum(m * weak[n] * (1 if k == 1 else -1) for (n, k), m in mult.items() if k in (1, 2))
            cnt += (su2 == 0 and su3 == 0 and cub == 0 and grav == 0)
    return cnt
say(f"F anomaly-free halvings: b=1: {halvings(1)}, b=2: {halvings(2)}, b=3: {halvings(3)}", (halvings(1), halvings(2), halvings(3)) == (4, 0, 4))
def halvings_with_su3cubed(b):
    weak = {0: 1, 1: 2, 2: 1}; col = {0: 1, 1: 3, 2: 3, 3: 1}
    Y = lambda n, k: F(3 * n - 2 * k, 6); cnt = 0
    for c in product((0, 1), repeat=4):
        for pq in product(range(b + 1), repeat=2):
            mult = {(1, 1): pq[0], (1, 2): b - pq[0], (1, 3): pq[1], (1, 0): b - pq[1]}
            for kk in range(4): mult[(0, kk)] = c[kk]; mult[(2, 3 - kk)] = 1 - c[kk]
            su2 = sum(m * col[k] * Y(n, k) for (n, k), m in mult.items() if n == 1)
            su3 = sum(m * weak[n] * Y(n, k) for (n, k), m in mult.items() if k in (1, 2))
            cub = sum(m * weak[n] * col[k] * Y(n, k) ** 3 for (n, k), m in mult.items())
            grav = sum(m * weak[n] * col[k] * Y(n, k) for (n, k), m in mult.items())
            c3 = sum(m * weak[n] * (1 if k == 1 else -1) for (n, k), m in mult.items() if k in (1, 2))
            cnt += (su2 == 0 and su3 == 0 and cub == 0 and grav == 0 and c3 == 0)
    return cnt
print("     (with the [SU(3)]^3 condition added: b=1:", halvings_with_su3cubed(1), " b=2:", halvings_with_su3cubed(2), " b=3:", halvings_with_su3cubed(3), ")")
print("ALL OK" if ok else "SOME BAD")
