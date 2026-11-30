"""Referee G, script 4: clause (v) recomputed in my own Fock model of the sixteen.
Modes 0,1 = slot modes, 2,3,4 = pair modes (the store's split).  For each subalgebra s acting without
multiplicity, unknowns = one Casimir coefficient per simple ideal + every symmetric tensor on the multiplet
projectors (complete list of f-invariant symmetric tensors in f (x) f for f = s + centraliser torus).
Solve A_C = 0 exactly over all 16^4 quadruples."""
import itertools, sys
from fractions import Fraction as F
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from g1_equivalence import nullspace, inv

NM = 5; D = 32
def fock():
    c = []
    for a in range(NM):
        M = np.zeros((D, D), dtype=np.int64)
        for s in range(D):
            if s >> a & 1:
                M[s ^ (1 << a), s] = -1 if bin(s & ((1 << a) - 1)).count('1') % 2 else 1
        c.append(M)
    return c
w = fock(); v = [x.T.copy() for x in w]
even = [s for s in range(D) if bin(s).count('1') % 2 == 0]; n = 16
def fm(X, shift=F(0)):
    return [[F(int(X[i, j])) + (shift if a == b else 0) for b, j in enumerate(even)] for a, i in enumerate(even)]
def lin(*terms):
    R = [[F(0)] * n for _ in range(n)]
    for c, M in terms:
        for i in range(n):
            for j in range(n): R[i][j] += c * M[i][j]
    return R
num = lambda a: fm(v[a] @ w[a])
def sl_modes(ms):      # number-conserving traceless bilinears of the given modes
    out = [fm(v[a] @ w[b]) for a in ms for b in ms if a != b]
    out += [lin((1, num(ms[k])), (-1, num(ms[k + 1]))) for k in range(len(ms) - 1)]
    return out
def all_bil(ms):       # so(2m): all bilinears of the modes
    out = [fm(v[a] @ v[b]) for a, b in itertools.combinations(ms, 2)]
    out += [fm(w[a] @ w[b]) for a, b in itertools.combinations(ms, 2)]
    out += [fm(v[a] @ w[b]) for a in ms for b in ms if a != b]
    out += [fm(v[a] @ w[a], F(-1, 2)) for a in ms]
    return out
def classes(key):
    cl = {}
    for i, s in enumerate(even): cl.setdefault(key(s), []).append(i)
    return list(cl.values())
pc = lambda s: bin(s).count('1')

def tr2(A, B): return sum((A[i][j] * B[j][i] for i in range(n) for j in range(n) if A[i][j] and B[j][i]), F(0))
def casimir(I):
    Gi = inv([[tr2(A, B) for B in I] for A in I]); C = {}
    for a, A in enumerate(I):
        for b, B in enumerate(I):
            g = Gi[a][b]
            if not g: continue
            nzA = [(x, y) for x in range(n) for y in range(n) if A[x][y]]
            nzB = [(z, u) for z in range(n) for u in range(n) if B[z][u]]
            for x, y in nzA:
                for z, u in nzB:
                    C[(x, y, z, u)] = C.get((x, y, z, u), F(0)) + g * A[x][y] * B[z][u]
    return C
def ptens(P, Q):
    C = {}
    for x in P:
        for z in Q:
            C[(x, x, z, z)] = C.get((x, x, z, z), F(0)) + 1
            C[(z, z, x, x)] = C.get((z, z, x, x), F(0)) + 1
    return C
def A_vec(C):
    g = lambda k: C.get(k, F(0))
    return [g((a, c, b, d)) - g((a, d, b, c)) for a, b, c, d in itertools.product(range(n), repeat=4)]
def solve(ideals, projs, label):
    Cs = [casimir(I) for I in ideals]; kinds = [f"Cas{len(I)}" for I in ideals]
    for j, l in itertools.combinations_with_replacement(range(len(projs)), 2):
        Cs.append(ptens(projs[j], projs[l])); kinds.append((len(projs[j]), len(projs[l])))
    As = [A_vec(C) for C in Cs]
    rows = [list(r) for r in zip(*As)]
    sols = nullspace(rows, len(Cs))
    desc = [[(kinds[i], str(x)) for i, x in enumerate(s) if x] for s in sols]
    print(f"== {label}: multiplet dims {sorted(len(p) for p in projs)}, unknowns {len(Cs)}, solution space dim {len(sols)}: {desc}")
    return sols, kinds

slot, pair = [0, 1], [2, 3, 4]
so10 = all_bil(range(5)); assert len(so10) == 45
sols, _ = solve([so10], [list(range(16))], "so(10) + number")
assert len(sols) == 1
sols, kinds = solve([sl_modes(list(range(5)))], classes(pc), "su(5) + torus")
assert len(sols) == 1 and all(kinds[i] == (1, 1) for i, x in enumerate(sols[0]) if x)
suL = sl_modes(slot)
suR = [fm(v[0] @ v[1]), fm(w[0] @ w[1]), lin((1, num(0)), (1, num(1)), (-1, [[F(int(i == j)) for j in range(n)] for i in range(n)]))]
su4 = all_bil(pair); assert len(su4) == 15
sols, _ = solve([su4, suL, suR], classes(lambda s: pc(s & 3) % 2), "Pati-Salam su(4)+su(2)L+su(2)R + torus")
assert sols == []
su3 = sl_modes(pair)
sols, _ = solve([su3, suL, suR], classes(lambda s: (pc(s & 3) % 2, pc(s >> 2))), "LR su(3)+su(2)L+su(2)R + torus")
assert sols == []
sm = classes(lambda s: (pc(s & 3), pc(s >> 2)))
sols, kinds = solve([su3, suL], sm, "SM su(3)+su(2) + torus (hypercharge inside the torus)")
assert len(sols) == 2 and all(kinds[i] == (1, 1) for s in sols for i, x in enumerate(s) if x)
print("ALL OK")
