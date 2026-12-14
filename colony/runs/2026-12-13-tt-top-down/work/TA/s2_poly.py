"""K1 (polynomial side): homogeneous polynomial solutions of grad W(B) = 0, and curvatures of polynomial potentials."""
import sys, time
from itertools import combinations_with_replacement
from core import *

W = weyl_space()
NW = len(W)


def monos(n):
    out = []
    for c in combinations_with_replacement(range(4), n):
        e = [0, 0, 0, 0]
        for i in c:
            e[i] += 1
        out.append(tuple(e))
    return out


def dmono(e, mu):
    """d/dx^mu of x^e: (coefficient, exponent) or None."""
    if e[mu] == 0:
        return None
    f = list(e)
    f[mu] -= 1
    return e[mu], tuple(f)


class Elim:
    """incremental exact row reduction (sparse rows as dicts col -> Fraction)."""
    def __init__(self):
        self.piv = {}

    def add(self, row):
        row = {c: v for c, v in row.items() if v != 0}
        while row:
            c = min(row)
            if c not in self.piv:
                pv = row[c]
                self.piv[c] = {cc: v / pv for cc, v in row.items()}
                return True
            p = self.piv[c]
            f = row[c]
            for cc, v in p.items():
                nv = row.get(cc, 0) - f * v
                if nv == 0:
                    row.pop(cc, None)
                else:
                    row[cc] = nv
        return False

    @property
    def rank(self):
        return len(self.piv)


# grad W(B_j) for W = W_a x^e: sum_mu e^mu W_a(B_j) d_mu x^e ; precompute e^mu W_a(B_j)
GW = [[[m(REC[mu], apply_map(W[a], BIV[j])) for mu in range(4)] for j in range(6)] for a in range(NW)]


def sol_dim(n):
    mons = monos(n)
    col = {(a, e): i for i, (a, e) in enumerate((a, e) for a in range(NW) for e in mons)}
    rows = {}
    for a in range(NW):
        for e in mons:
            for mu in range(4):
                d = dmono(e, mu)
                if d is None:
                    continue
                cf, f = d
                for j in range(6):
                    for bl, v in GW[a][j][mu].items():
                        rows.setdefault((j, bl, f), {})
                        r = rows[(j, bl, f)]
                        r[col[(a, e)]] = r.get(col[(a, e)], 0) + cf * v
    el = Elim()
    for r in rows.values():
        el.add(r)
    return len(col) - el.rank, len(col), len(rows)


def sym_basis():
    out = []
    for a in range(4):
        for b in range(a, 4):
            H = [[F(0)] * 4 for _ in range(4)]
            H[a][b] = F(1)
            H[b][a] = F(1)
            out.append(H)
    return out


SYM = sym_basis()


def h_apply(H, v):
    hv = {}
    for a in range(4):
        va = vdot(v, E[a])
        for b in range(4):
            if va != 0 and H[a][b] != 0:
                hv = add(hv, scal(va * H[a][b], E[b]))
    return hv


# R[h](B) = -1/2 grad ^ h(B . grad): for h = H x^e: -1/2 sum_{mu,nu} e^nu ^ H(B . e^mu) d_nu d_mu x^e
RC = [[[[bcomp(scal(F(-1, 2), wedge(REC[nu], h_apply(SYM[s], Bdotv(BIV[j], REC[mu]))))) for nu in range(4)]
        for mu in range(4)] for j in range(6)] for s in range(10)]


def curvature_rows(n):
    """rows of the curvature map and of the Ricci map on potentials homogeneous of degree n + 2."""
    mons = monos(n + 2)
    col = {(s, e): i for i, (s, e) in enumerate((s, e) for s in range(10) for e in mons)}
    rrows, ricrows = {}, {}
    for s in range(10):
        for e in mons:
            c = col[(s, e)]
            for mu in range(4):
                d1 = dmono(e, mu)
                if d1 is None:
                    continue
                for nu in range(4):
                    d2 = dmono(d1[1], nu)
                    if d2 is None:
                        continue
                    cf, f = d1[0] * d2[0], d2[1]
                    for j in range(6):
                        comp = RC[s][j][mu][nu]
                        for i in range(6):
                            if comp[i] != 0:
                                r = rrows.setdefault((i, j, f), {})
                                r[c] = r.get(c, 0) + cf * comp[i]
    # Ricci: Ric(e_a) = sum_b e^b . R(e_b ^ e_a); component along e^c
    # precompute the linear functional on the 6x6 curvature matrix
    ricf = {}
    for a in range(4):
        for b in range(4):
            if a == b:
                continue
            cj = bcomp(wedge(E[b], E[a]))
            for j in range(6):
                if cj[j] == 0:
                    continue
                for i in range(6):
                    img = grade(scal(F(1, 2), sub(m(REC[b], BIV[i]), m(BIV[i], REC[b]))), 1)
                    for cc in range(4):
                        v = vdot(img, REC[cc]) * cj[j]
                        if v != 0:
                            ricf.setdefault((a, cc), {})
                            ricf[(a, cc)][(i, j)] = ricf[(a, cc)].get((i, j), 0) + v
    for (i, j, f), r in rrows.items():
        for (a, cc), fun in ricf.items():
            if (i, j) in fun:
                rr = ricrows.setdefault((a, cc, f), {})
                for c, v in r.items():
                    rr[c] = rr.get(c, 0) + fun[(i, j)] * v
    return col, rrows, ricrows


def curv_dim(n):
    col, rrows, ricrows = curvature_rows(n)
    e1, e2 = Elim(), Elim()
    for r in rrows.values():
        e1.add(dict(r))
    for r in ricrows.values():
        e2.add(dict(r))
    return e1.rank - e2.rank, e1.rank, e2.rank, len(col)


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for n in range(nmax + 1):
        t = time.time()
        d, nu, nr = sol_dim(n)
        t1 = time.time() - t
        t = time.time()
        cd = curv_dim(n)
        print("n", n, "real dim of solutions", d, "expected", 2 * (n + 1) * (n + 5), "unknowns", nu, "rows", nr,
              "| curvature of Ricci-flat potentials: dim", cd[0], "(rank R", cd[1], "rank Ric", cd[2], "unknowns", cd[3], ")",
              "times %.1f %.1f" % (t1, time.time() - t), flush=True)
