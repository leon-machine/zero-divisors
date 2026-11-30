from model import *
import numpy as np
from scipy.optimize import linprog
from itertools import product
MC = [[-1,-1,1,-1],[-1,1,-1,-1],[1,-1,1,1],[-1,-1,1,-1]]
def norm(r): return sum(c*c for c in r)
rays = set()
for r in product((-1, 0, 1), repeat=4):
    if norm(r) in (1, 2, 4):
        s = next(c for c in r if c); rays.add(tuple(c * s for c in r))
rays = sorted(rays)
pairs = [(i, j) for i in range(4) for j in range(i, 4)]
# rank of the 24 atoms in Sym(4)
rows = [[F((1 if i == j else 2) * r[i] * r[j], norm(r)) for (i, j) in pairs] for r in rays]
print("rank of 24 atoms in Sym_4:", GA.mat_rank(rows))
# LP: maximise sum rho_ij C_ij  s.t. tr rho = 1, r^T rho r >= 0
c = np.array([-(1 if i == j else 2) * MC[i][j] for (i, j) in pairs], float)
A_ub = np.array([[-(1 if i == j else 2) * r[i] * r[j] for (i, j) in pairs] for r in rays], float)
b_ub = np.zeros(len(rays))
A_eq = np.array([[1.0 if i == j else 0.0 for (i, j) in pairs]]); b_eq = [1.0]
res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(None, None)] * 10, method="highs")
print(res.status, -res.fun)
rho = np.zeros((4, 4))
for k, (i, j) in enumerate(pairs): rho[i, j] = rho[j, i] = res.x[k]
print(np.round(rho * 24, 6))
print("eig", np.linalg.eigvalsh(rho))
print("weights on atoms:", [round(float(np.array(r) @ rho @ np.array(r)) / norm(r), 6) for r in rays])
print("duals", np.round(res.ineqlin.marginals, 6), res.eqlin.marginals)
