"""Referee C, script 2: idempotents of codes, corners as Cl(0,d), matrix units, over Z[1/2]; exact."""
from fractions import Fraction as F
from itertools import product
from cl import sig, Alg, add, scal
from codes import forms, all_singular_codes, perp, is_max, dimof, table

H = F(1, 2)

def basis_of(C):
    b, cur = [], {0}
    for v in sorted(C):
        if v not in cur:
            b.append(v); cur |= {x ^ v for x in cur}
    return b

def idems(alg, basis):
    out = {}
    for chi in product((1, -1), repeat=len(basis)):
        P = {0: F(1)}
        for c, s in zip(chi, basis):
            P = alg.mul(P, {0: H, s: c * H})
        out[chi] = P
    return out

def eq(x, y): return add(x, scal(-1, y)) == {}

def det(M):
    M = [row[:] for row in M]; n = len(M); d = F(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if M[r][i] != 0), None)
        if piv is None: return F(0)
        if piv != i: M[i], M[piv] = M[piv], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f: M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return d

def pow2(x):
    x = abs(x)
    while x.numerator % 2 == 0 and x.numerator > 1: x = F(x.numerator // 2, x.denominator)
    while x.denominator % 2 == 0: x = F(x.numerator, x.denominator // 2)
    return x == 1

def corner_check(p, q, full_units):
    n = p + q; alg = sig(p, q); qv, bm = forms(alg); V = list(range(1 << n))
    levels = all_singular_codes(V, qv, bm)
    G, m, d, inrad = table(p, q)
    ncodes = 0
    for C in sorted(levels[-1], key=sorted):
        basis = basis_of(C); I = idems(alg, basis); Cp = perp(C, V, bm)
        assert len(I) == 2 ** m and eq(add(*I.values()), {0: F(1)})
        for chi, P in I.items():
            assert eq(alg.mul(P, P), P)
            for chi2, P2 in I.items():
                if chi2 != chi: assert alg.mul(P, P2) == {}
            for t in V:
                x = alg.mul(alg.mul(P, alg.blade(t)), P)
                assert eq(x, alg.mul(alg.blade(t), P)) if t in Cp else x == {}
            # corner basis from coset reps
            reps, cov = [], set()
            for t in Cp:
                if t not in cov: reps.append(t); cov |= {t ^ c for c in C}
            assert len(reps) == 2 ** d
            # isomorphism Cl_R(0,d) -> corner: generators u,v of square -P, anticommuting
            u = [alg.mul(alg.blade(t), P) for t in reps[1:]][:d] if d else []
            # choose two distinct nonzero classes for d=2 (reps[1], reps[2])
            for x in u: assert eq(alg.mul(x, x), scal(-1, P))
            if d == 2: assert eq(alg.mul(u[0], u[1]), scal(-1, alg.mul(u[1], u[0])))
            images = [P] + u + ([alg.mul(u[0], u[1])] if d == 2 else [])
            # images form a basis of the corner over Z[1/2]: supports are disjoint cosets, coeffs +-2^-m
            supp = [set(x) for x in images]
            assert all(len(s) == 2 ** m for s in supp)
            assert sum(len(s) for s in supp) == len(set().union(*supp)) == 2 ** (m + d)
            assert all(abs(c) * 2 ** m == 1 for x in images for c in x.values())
            # every corner element P e_T P (T arbitrary) is an R-combination of images (coefficient +-1 or 0)
            for t in V:
                x = alg.mul(alg.mul(P, alg.blade(t)), P)
                if x:
                    hits = [i for i, y in enumerate(images) if eq(x, y) or eq(x, scal(-1, y))]
                    assert len(hits) == 1
        ncodes += 1
        if not full_units: continue
        # matrix units on the first code only
        full_units = False
        def char(t): return tuple((-1) ** bm[t][s] for s in basis)
        chis = list(I)
        P0 = I[chis[0]]
        g = {}
        for t in V:
            c = tuple(a * b for a, b in zip(char(t), chis[0]))
            g.setdefault(c, t)
        for t in V:   # conjugation e_T P e_T^{-1}
            inv = scal(alg.sqsign(t), alg.blade(t))
            c = tuple(a * b for a, b in zip(char(t), chis[0]))
            assert eq(alg.mul(alg.mul(alg.blade(t), P0), inv), I[c])
        orbit = list(g)
        z = (1 << n) - 1
        two = (n % 2 == 1 and z in C)
        assert len(orbit) == (2 ** (m - 1) if two else 2 ** m)
        starts = [chis[0]] + ([next(c for c in chis if c not in g)] if two else [])
        units = {}
        for st in starts:
            Pst = I[st]
            gg = {}
            for t in V:
                c = tuple(a * b for a, b in zip(char(t), st)); gg.setdefault(c, t)
            reps, cov = [], set()
            for t in Cp:
                if t not in cov: reps.append(t); cov |= {t ^ c for c in C}
            u = [alg.mul(alg.blade(t), Pst) for t in reps[1:1 + d]]
            corner = [Pst] + u + ([alg.mul(u[0], u[1])] if d == 2 else [])
            for s1 in gg:
                for s2 in gg:
                    for k, c in enumerate(corner):
                        inv = scal(alg.sqsign(gg[s2]), alg.blade(gg[s2]))
                        units[(st, s1, s2, k)] = alg.mul(alg.mul(alg.blade(gg[s1]), c), inv)
        assert len(units) == 2 ** n
        M = [[x.get(b, F(0)) for b in V] for x in units.values()]
        D = det(M); assert D != 0 and pow2(D)
        # multiplication of matrix units: E(s1,s2,c) E(s2',s3,c') = delta * E(s1,s3,cc')
        Sd = sig(0, d)
        keys = list(units)
        if n <= 5:
            for k1 in keys:
                for k2 in keys:
                    pr = alg.mul(units[k1], units[k2])
                    if k1[0] != k2[0] or k1[2] != k2[1]:
                        assert pr == {}
                    else:
                        # corner index k <-> Cl(0,d) blade mask: 0->0, 1->1, 2->2, 3->3
                        s, msk = Sd.tab[k1[3]][k2[3]]
                        assert eq(pr, scal(s, units[(k1[0], k1[1], k2[2], msk)]))
    return ncodes, m, d

if __name__ == "__main__":
    tot = 0
    sigs = [(n - p, p) for n in range(1, 6) for p in range(n + 1)] + [(3, 3), (2, 4), (4, 2), (1, 5), (5, 1), (6, 0), (0, 6)]
    for p, q in sigs:
        k, m, d = corner_check(p, q, True)
        tot += k
        print((p, q), "maximal codes checked", k, "m", m, "d", d)
    print("total maximal codes with every idempotent's corner checked:", tot)
