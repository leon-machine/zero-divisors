import numpy as np
from itertools import product
H = np.array([[1, 1], [1, -1]])/np.sqrt(2); I = np.eye(2); X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1])
gens = [np.kron(H, I), np.kron(I, H), np.diag([1, 1, 1, -1]), np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]]), np.kron(X, I), np.kron(Z, I)]
def key(v):
    v = v/np.abs(v).max(); i = next(k for k in range(4) if abs(v[k]) > 1e-9); v = v*np.sign(v[i]); return tuple(np.round(v, 6))
seen = {key(np.array([1., 0, 0, 0]))}; frontier = [np.array([1., 0, 0, 0])]
while frontier:
    nf = []
    for v in frontier:
        for g in gens:
            w = g@v; k = key(w)
            if k not in seen: seen.add(k); nf.append(w)
    frontier = nf
peres = {key(np.array(r, float)) for r in product((-1, 0, 1), repeat=4) if any(r) and sum(c*c for c in r) in (1, 2, 4)}
print("real stabiliser rays:", len(seen), " equal to the 24 {0,+-1} rays of norm 1,2,4:", seen == peres)
