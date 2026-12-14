"""T2.4: at three modes the odd-block frame of a flag is the image of its even-block frame under one fixed
linear map J; so frame sums over flags constrain only f_even(r) + f_odd(Jr)."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
from i2_geom import fock, mmul, madd, mscal, kernel, apply, dotp
from i2_flags import setup, frame_from_reflections, flag_atoms, REFL3

n = 3
e, f = fock(n)
N = 8
even = [s for s in range(N) if bin(s).count('1') % 2 == 0]
odd = [s for s in range(N) if bin(s).count('1') % 2 == 1]
gens = e + f
ID = [[F(int(i == j)) for j in range(N)] for i in range(N)]


def to_matrix(x):
    out = [[F(0)] * N for _ in range(N)]
    for blade, c in x.items():
        m = ID
        for g in blade:
            m = mmul(m, gens[g])
        out = madd(out, m, c)
    return out


def blk(M, rows, cols):
    return [[M[i][j] for j in cols] for i in rows]


# J: S+ -> S-, 4x4 unknown, J A+ = s A- J with s = +1 for e_i e_j and f_i f_j, s = -1 for e_i f_j
eqs = []
for i in range(2 * n):
    for j in range(i + 1, 2 * n):
        G = mmul(gens[i], gens[j])
        s = 1 if (i < n) == (j < n) else -1
        Ap, Am = blk(G, even, even), blk(G, odd, odd)
        for r in range(4):
            for c in range(4):
                row = [F(0)] * 16
                for k in range(4):
                    row[r * 4 + k] += Ap[k][c]          # (J A+)_{rc} = sum_k J_{rk} A+_{kc}
                    row[k * 4 + c] -= s * Am[r][k]      # (A- J)_{rc} = sum_k A-_{rk} J_{kc}
                eqs.append(row)
ker = kernel(eqs)
print('dimension of the space of J', len(ker))
J = [[ker[0][r * 4 + c] for c in range(4)] for r in range(4)]
print('J', [[str(x) for x in r] for r in J])
S, ge, gf = setup(n)
ok = True
count = 0
for i in range(len(REFL3)):
    for j in range(0, len(REFL3), 3):
        U = frame_from_reflections(n, REFL3[i])
        Up = frame_from_reflections(n, REFL3[j])
        atoms, bs = flag_atoms(n, U, Up, S, ge, gf)
        ev, od = [], []
        for a in atoms.values():
            M = to_matrix(a)
            Pe, Po = blk(M, even, even), blk(M, odd, odd)
            if any(any(r) for r in Pe):
                ev.append(Pe)
            else:
                od.append(Po)
        assert len(ev) == 4 and len(od) == 4
        # J P_even J^{-1} should be one of the odd atoms: test J Pe = Po J for some Po
        for Pe in ev:
            JP = mmul(J, Pe)
            hit = sum(1 for Po in od if mmul(Po, J) == JP)
            ok = ok and hit == 1
            count += 1
print('even atoms tested', count, 'each is carried by J to one odd atom of the same flag:', ok)
