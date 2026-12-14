import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
k, J = vec(MAXWELL_K), vec(MAXWELL_J)
Fv = scal(F(1) / qf(MAXWELL_K), m(k, J))
print(qf(MAXWELL_K), mdot(MAXWELL_K, MAXWELL_J), Fv)
bad = scal(F(1) / qf(MAXWELL_K), m(k, vec(MAXWELL_J_BAD)))
print(grades(bad), bad.get(()))
dims = []
for c, mm in MASSIVE + OFF:
    k = vec(c)
    amp = kernel_of(lambda x: sub(m(k, x), scal(mm, m(x, G0))), blades(EVEN))
    ker = kernel_of(lambda x: m(sub(k, GA.sc(mm)), x), IDEAL)
    dims.append((len(amp), len(ker)))
print(dims)
cur_rank, src_rank = [], []
for c in [x[0] for x in NULLS] + NONNULL:
    k = vec(c)
    rows_c, rows_s = [], []
    for H in SYM:
        rc, rs = [], []
        for B in blades(BIV):
            R = riem(H, k, B); lhs = m(k, R)
            rc += comp(R); rs += comp(lhs)
        rows_c.append(rc); rows_s.append(rs)
    cur_rank.append(rank(rows_c)); src_rank.append(rank(rows_s))
print(cur_rank, src_rank)
# function 2
full = blades(BL)
for c, m1, m2 in NULLS:
    k, ks = vec(c), partner(c)
    e = m(ks, k)
    KL = kernel_of(lambda x: m(k, x), full)
    pure = [len(kernel_of(lambda x: m(k, x), blades([b for b in BL if len(b) == g]))) for g in range(5)]
    print(len(KL), pure, same_span(KL, independent([m(k, x) for x in full])), GA.eq(projector(c), sub(ONE, e)))
    for c1, c2 in NULL_ROT:
        v = add(scal(c1, vec(m1)), scal(c2, vec(m2)))
        R = add(ONE, scal(HALF, m(k, v)))
        moved = m(R, ks, rev(R))
        print("  ", GA.eq(sub(moved, ks), sub(scal(-HALF, v), scal(F(1, 4) * sp(v, v), k))), sub(moved, ks), v, sp(v,v))
print(centre_blades(S), centre_blades(S6), centre_blades((1, -1, -1, -1, 1)), centre_blades((1, -1, -1, -1, -1)))
