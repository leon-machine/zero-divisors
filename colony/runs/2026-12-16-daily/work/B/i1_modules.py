"""I1 scratch (B): the kernel-of-lowering-operators test on (1) the stored oscillator model at helicity
0, 1/2, 1, 2; (2) the generalised Verma module over the same lowest level; (3) two copies (order two).
Exact arithmetic; ranks by GA.mat_rank."""
import sys
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
import GA

def monos(nvars, deg):
    """exponent tuples of degree deg in nvars variables"""
    out = []
    def rec(i, left, cur):
        if i == nvars - 1:
            out.append(tuple(cur + [left])); return
        for k in range(left, -1, -1):
            rec(i + 1, left - k, cur + [k])
    rec(0, deg, [])
    return out

def rank(rows):
    rows = [r for r in rows if any(r)]
    return GA.mat_rank(rows) if rows else 0

# ---------------- (1) oscillator model: variables a1 a2 b1 b2 -------------
def osc_level(twos, n, copies=1):
    """monomials of bidegree (twos + n, n): exponents (a's..., b's...)"""
    na = 2 * copies
    return [ma + mb for ma in monos(na, twos + n) for mb in monos(na, n)]

def osc_kernel_dim(twos, n, copies=1):
    na = 2 * copies
    src = osc_level(twos, n, copies)
    if n == 0:
        return len(src), len(src)
    tgt = osc_level(twos, n - 1, copies)
    tix = {m: i for i, m in enumerate(tgt)}
    # matrix of the four lowering operators stacked: columns = src, rows = 4 * tgt
    rows = [[F(0)] * len(src) for _ in range(4 * len(tgt))]
    for col, m in enumerate(src):
        for i in range(2):
            for r in range(2):
                c = F(0); mm = list(m)
                for k in range(copies):
                    ai = 2 * k + i; br = na + 2 * k + r
                    if m[ai] and m[br]:
                        mm2 = list(m); mm2[ai] -= 1; mm2[br] -= 1
                        rows[(2 * i + r) * len(tgt) + tix[tuple(mm2)]][col] += F(m[ai] * m[br])
    return len(src), len(src) - rank(rows)

print("(1) oscillator model: (dim level, dim common kernel of the 4 lowering operators), levels 0..3")
for twos in (0, 1, 2, 4):
    res = [osc_kernel_dim(twos, n) for n in range(4)]
    stored = [(n + 1) * (n + twos + 1) for n in range(4)]
    print("  2s =", twos, res, "stored counts", stored, "OK" if [r[0] for r in res] == stored and all(r[1] == 0 for r in res[1:]) else "MISMATCH")

# all helicities together at total degree d: kernel of lowering on all polynomials of degree d
def all_hel_kernel(d):
    out = {}
    for p in range(d + 1):
        q = d - p
        # bidegree (p,q): twos = p-q may be negative: use symmetric routine via swapping
        if p >= q:
            out[(p, q)] = osc_kernel_dim(p - q, q)
        else:
            out[(p, q)] = osc_kernel_dim(q - p, p)
    return out
print("  all helicities at total degree 3:", all_hel_kernel(3))

# ---------------- (3) two copies (order two) ---------------------------------
print("(3) two copies (order two): (dim, kernel dim) at helicity 2s, bidegree (2s+n, n)")
for twos in (0, 1, 2, 4):
    print("  2s =", twos, [osc_kernel_dim(twos, n, copies=2) for n in range(3)])

# ---------------- (2) generalised Verma module ---------------------------------
# basis: (alpha, j): alpha = exponents of R_11,R_12,R_21,R_22 ; v_j = a1^(2s-j) a2^j, j=0..2s
# compact generators: Ka[j][i] = a_j d/da_i ; Kb[s][r] = b_s d/db_r
# [L_ir, R_js] = d_ij Kb_sr + d_rs Ka_ji + d_ij d_rs
# [Ka_ji, R_kt] = d_ik R_jt ; [Kb_sr, R_kt] = d_rt R_ks
# on V_s: Kb = 0, Ka_ji v = a_j d/da_i v
def vadd(x, y, c=F(1)):
    for k, v in y.items():
        nv = x.get(k, F(0)) + c * v
        if nv: x[k] = nv
        else: x.pop(k, None)
    return x

def Ridx(i, r): return 2 * i + r

class Verma:
    def __init__(self, twos):
        self.twos = twos
        self.cache = {}
    def Ka(self, j, i, vec):
        out = {}
        for (alpha, m), c in vec.items():
            # on R's: sum over factors R_it -> R_jt
            for t in range(2):
                e = alpha[Ridx(i, t)]
                if e:
                    al = list(alpha); al[Ridx(i, t)] -= 1; al[Ridx(j, t)] += 1
                    vadd(out, {(tuple(al), m): c * e})
            # on v_m = a1^(twos-m) a2^m : a_j d/da_i
            ex = [self.twos - m, m]
            if ex[i]:
                ex2 = list(ex); ex2[i] -= 1; ex2[j] += 1
                vadd(out, {(alpha, ex2[1]): c * ex[i]})
        return out
    def Kb(self, s, r, vec):
        out = {}
        for (alpha, m), c in vec.items():
            for k in range(2):
                e = alpha[Ridx(k, r)]
                if e:
                    al = list(alpha); al[Ridx(k, r)] -= 1; al[Ridx(k, s)] += 1
                    vadd(out, {(tuple(al), m): c * e})
        return out
    def L(self, i, r, basis_el):
        key = (i, r, basis_el)
        if key in self.cache: return self.cache[key]
        alpha, m = basis_el
        out = {}
        if sum(alpha):
            # peel one factor R_js: basis_el = R_js * rest
            idx = next(k for k in range(4) if alpha[k])
            j, s = divmod(idx, 2)
            al = list(alpha); al[idx] -= 1
            rest = (tuple(al), m)
            # R_js L rest
            for (a2, m2), c in self.L(i, r, rest).items():
                a3 = list(a2); a3[idx] += 1
                vadd(out, {(tuple(a3), m2): c})
            # [L_ir, R_js] rest
            rv = {rest: F(1)}
            if i == j: vadd(out, self.Kb(s, r, rv))
            if r == s: vadd(out, self.Ka(j, i, rv))
            if i == j and r == s: vadd(out, rv)
        self.cache[key] = out
        return out
    def level(self, n):
        return [(al, m) for al in monos(4, n) for m in range(self.twos + 1)]
    def kernel_dim(self, n):
        src = self.level(n)
        if n == 0: return len(src), len(src)
        tgt = self.level(n - 1); tix = {b: k for k, b in enumerate(tgt)}
        rows = [[F(0)] * len(src) for _ in range(4 * len(tgt))]
        for col, b in enumerate(src):
            for i in range(2):
                for r in range(2):
                    for bb, c in self.L(i, r, b).items():
                        rows[(2 * i + r) * len(tgt) + tix[bb]][col] += c
        return len(src), len(src) - rank(rows)

print("(2) generalised Verma module over the lowest level: (dim, dim of singular vectors) levels 0..3")
for twos in (0, 1, 2, 4):
    V = Verma(twos)
    res = [V.kernel_dim(n) for n in range(4)]
    print("  2s =", twos, res, " irreducible counts", [(n + 1) * (n + twos + 1) for n in range(4)])

# ---------------- consistency of the generalised Verma module: the four lowering operators commute,
# and the map R_ir -> a_i b_r onto the oscillator module intertwines them (levels 1..3)
def applyL(V, i, r, vec):
    out = {}
    for b, c in vec.items():
        vadd(out, V.L(i, r, b), c)
    return out
def to_osc(V, vec):
    """image in polynomials in a1 a2 b1 b2: basis (alpha, m) -> prod (a_i b_r)^alpha * a1^(2s-m) a2^m"""
    out = {}
    for (alpha, m), c in vec.items():
        ea = [V.twos - m, m]; eb = [0, 0]
        for idx in range(4):
            i, r = divmod(idx, 2); ea[i] += alpha[idx]; eb[r] += alpha[idx]
        k = (ea[0], ea[1], eb[0], eb[1]); out[k] = out.get(k, F(0)) + c
    return {k: c for k, c in out.items() if c}
def osc_L(i, r, poly):
    out = {}
    for k, c in poly.items():
        if k[i] and k[2 + r]:
            kk = list(k); kk[i] -= 1; kk[2 + r] -= 1
            out[tuple(kk)] = out.get(tuple(kk), F(0)) + c * k[i] * k[2 + r]
    return {k: c for k, c in out.items() if c}
allok = True
for twos in (0, 1, 2, 4):
    V = Verma(twos)
    for n in (1, 2, 3):
        for b in V.level(n):
            for (i, r) in product(range(2), repeat=2):
                x = V.L(i, r, b)
                allok = allok and to_osc(V, x) == osc_L(i, r, to_osc(V, {b: F(1)}))
                for (j, s_) in product(range(2), repeat=2):
                    if (j, s_) > (i, r):
                        allok = allok and applyL(V, j, s_, x) == applyL(V, i, r, V.L(j, s_, b))
print("Verma consistency (lowering operators commute; the quotient map intertwines), levels 1..3:", allok)
