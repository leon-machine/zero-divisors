from ferm import *

def to_ga(A):
    return [[GA.add(*[GA.scal(c, b) for c, b in zip(x, RB)]) for x in row] for row in A]

def gm_mul(*Ms):
    r = Ms[0]
    for B in Ms[1:]:
        n = len(r)
        r = [[GA.add(*[GA.mul(r[i][k], B[k][j], SQ) for k in range(n)]) for j in range(n)] for i in range(n)]
    return r

def gm_add(*terms):
    n = len(terms[0][1])
    return [[GA.add(*[GA.scal(c, A[i][j]) for c, A in terms]) for j in range(n)] for i in range(n)]

def vec(c):
    return GA.add(*[GA.scal(F(c[i]), G4[i]) for i in range(4)])

def qv(c):
    return F(c[0]) ** 2 - F(c[1]) ** 2 - F(c[2]) ** 2 - F(c[3]) ** 2

def diag(x, n=2):
    return [[x if i == j else {} for j in range(n)] for i in range(n)]

def line(lc, masses):
    """S(l) = (l - M)^{-1} = (l + M)/(Q(l) - M^2), diagonal masses."""
    l = vec(lc)
    return [[GA.scal(1 / (qv(lc) - masses[i] ** 2), GA.add(l, GA.sc(masses[i]))) if i == j else {} for j in range(2)]
            for i in range(2)]

def tr05(A):
    s = GA.add(*[A[i][i] for i in range(len(A))])
    k5 = next(iter(I5))
    return (s.get((), F(0)), s.get(k5, F(0)) / I5[k5])

def solve_affine(cols, target):
    """Solve sum_n c_n cols[n] = target; returns particular solution and kernel basis."""
    n = len(cols)
    rows = [[cols[j][q] for j in range(n)] + [target[q]] for q in range(len(target))]
    piv, red = gauss(rows, n + 1)
    assert n not in piv, 'inconsistent'
    part = [F(0)] * n
    for r, pc in enumerate(piv):
        part[pc] = red[r][n]
    ker = kernel([r[:n] for r in rows], n)
    return part, ker

if __name__ == '__main__':
    g, gp = F(3, 5), F(4, 5)
    md = build(g, gp, 1, 2)
    T = generators(g, gp, 1, -1)
    basis = yukawa_space(md, T)
    mu, mdn = F(3), F(1, 2)
    def flat(Ms):
        return [x for r in range(2) for c in range(2) for x in Ms[r][c]]
    cols = [flat(rm_lin(*[(md.v[i], B[i]) for i in range(8)])) for B in basis]
    target = [mu, 0, 0, 0] + [0] * 8 + [mdn, 0, 0, 0]
    part, ker = solve_affine(cols, target)
    print('free Yukawa parameters at fixed masses:', len(ker))
    for trial, ts in enumerate([[0] * len(ker), [F(1, 3), F(-2), F(1, 5), 1, F(-1, 2), 2, F(3, 4), -1]]):
        co = [p + sum(t * kv[n] for t, kv in zip(ts, ker)) for n, p in enumerate(part)]
        Ybas = [rm_lin(*[(co[n], basis[n][i]) for n in range(len(basis))]) for i in range(8)]
        def Mof(Zv):
            return rm_lin(*[(Zv[i], Ybas[i]) for i in range(8)])
        Mv = Mof(md.v)
        TG = [to_ga(t) for t in T]
        TtG = [to_ga(rm_til(t)) for t in T]
        ok = True
        for (lc, kc) in [([3, 1, 2, -1], [2, 5, 1, 1]), ([F(1, 2), 4, -3, 2], [1, 1, 0, 3])]:
            lp_ = [a + b for a, b in zip(lc, kc)]
            S, Sp = line(lc, [mu, mdn]), line(lp_, [mu, mdn])
            Sm = line([-x for x in lc], [mu, mdn])
            kk = diag(vec(kc))
            for a in range(4):
                for b in range(4):
                    MWa, MWb = to_ga(Mof(md.W[a])), to_ga(Mof(md.W[b]))
                    Ga = gm_add((1, gm_mul(kk, TG[a])), (1, MWa))
                    Gb = gm_add((-1, gm_mul(kk, TG[b])), (1, MWb))
                    pi = tr05(gm_mul(Ga, S, Gb, Sp))
                    tad = tr05(gm_mul(S, to_ga(Mof(md.th(a, md.W[b])))))
                    hA = gm_mul(gm_add((1, MWa), (1, gm_mul(kk, TG[a]))), TG[b])
                    h1, h0 = tr05(gm_mul(hA, Sp)), tr05(gm_mul(hA, S))
                    comm = gm_add(*[(md.f[a][b][c], TG[c]) for c in range(4)])
                    o1, o2 = tr05(gm_mul(kk, comm, S)), tr05(gm_mul(kk, comm, Sm))
                    lhs = (pi[0] + tad[0], pi[1] + tad[1])
                    rhs = (h1[0] - h0[0] + o1[0], h1[1] - h0[1] + o1[1])
                    good = lhs == rhs and o1[0] + o2[0] == 0 and o1[1] + o2[1] == 0
                    if not good:
                        print('FAIL', a, b, lhs, rhs, o1, o2)
                    ok = ok and good
            # Goldstone tadpole vanishes pointwise
            for a in range(4):
                t = tr05(gm_mul(S, to_ga(Mof(md.W[a]))))
                ok = ok and t == (0, 0)
        print('trial', trial, 'fermion identity:', ok, 'sample pi', pi, 'tad', tad)
