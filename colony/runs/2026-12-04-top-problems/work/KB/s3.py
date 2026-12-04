import sys, importlib.util
sys.path.insert(0, '/home/claude/phys-graph/lib')
from fractions import Fraction as F
import GA
spec = importlib.util.spec_from_file_location('c1', '/home/claude/phys-graph/store/claims/synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order/check.py')
import types
sys.modules['tp_premise'] = types.SimpleNamespace(premise=lambda x: None)
c1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c1)
Modes, sector, derive, krein, symmetry, comp, dot, vec = c1.Modes, c1.sector, c1.derive, c1.krein, c1.symmetry, c1.comp, c1.dot, c1.vec
K = vec((5, 3, 4, 0))
def two_colour(A, k=K):
    V = Modes(([0]*4 + [1, 1])*2, dict(list(symmetry(0).items()) + list(symmetry(6).items())))
    Q = [[F(0)]*12 for _ in range(12)]
    for a in range(2):
        for b in range(2):
            for m in range(4):
                Q[6*a+4][6*b+m] += -F(A[a][b])*dot(k, GA.gen(m))   # Q(u e_b) = -(k.u) sum_a A_ab c_a
                Q[6*b+m][6*a+5] += F(A[a][b])*comp(k)[m]           # Q cb_a = sum_b A_ab k e_b
    return V, Q
GH = ([0]*4 + [1, -1])*2
def data(V, Q, T):
    S = sector(V, T)
    sec = {}
    for w in S:
        sec.setdefault(sum(GH[j] for j in w), []).append(w)
    def mat(src, dst):
        di = {w: i for i, w in enumerate(dst)}
        M = [[F(0)]*len(src) for _ in dst]
        for j, w in enumerate(src):
            for w2, c in derive(V, Q, 1, {w: F(1)}).items():
                M[di[w2]][j] = c
        return M
    S0 = sec.get(0, [])
    G0 = [[krein(V, {a: F(1)}, {b: F(1)}) for b in S0] for a in S0]
    pq = GA.congruence_signature(G0)
    r = GA.mat_rank(mat(sec[-1], S0)) if sec.get(-1) else 0
    if sec.get(1):
        ker = GA.field_kernel(mat(S0, sec[1]))
    else:
        ker = [[F(int(i == j)) for i in range(len(S0))] for j in range(len(S0))]
    vs = [{S0[i]: v[i] for i in range(len(S0)) if v[i] != 0} for v in ker]
    G = [[krein(V, a, b) for b in vs] for a in vs]
    sg = GA.congruence_signature(G) if vs else (0, 0, 0)
    # nilpotent & self-adjoint
    nil = all(not derive(V, Q, 1, derive(V, Q, 1, {w: F(1)})) for w in S)
    return pq, r, sg, nil
for g in (F(0), F(1, 2), F(1), F(-1), F(2)):
    V, Q = two_colour([[1, g], [g, 1]])
    for T in (1, 2):
        print(g, T, data(V, Q, T))
V, Q = two_colour([[1, 0], [0, 1]], k=vec((0, 0, 0, 0)))
print('k=0', data(V, Q, 1), data(V, Q, 2))
V, Q = two_colour([[0, 0], [0, 0]])
print('A=0', data(V, Q, 1))
