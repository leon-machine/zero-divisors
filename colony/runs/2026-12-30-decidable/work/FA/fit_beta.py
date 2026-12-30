"""Scratch: polynomial form of the ten-quartic running on the real subspace (k5 = k7 = k9 = 0, z real), fitted
exactly from the stored field computation (closure check's running()). Saves beta_fit.json (rationals as strings)."""
import json
from common import *
IDX = [0, 1, 2, 3, 5, 7, 9]           # k1 k2 k3 k4 k6 k8 k10
def vec(vals):
    k = [F(0)] * 10
    for i, v in zip(IDX, vals): k[i] = F(v)
    return k
def run(vals, g=F(0), gp=F(0), ys=None):
    r = C.running(vec(vals), g, gp, ys)
    assert r is not None and r[4] == r[6] == r[8] == 0, r
    return [r[i] for i in IDX]
n = len(IDX)
e = lambda i: [1 if j == i else 0 for j in range(n)]
# pure scalar loop: quadratic
diag = [run(e(i)) for i in range(n)]
Q = {}
for i in range(n):
    for j in range(i, n):
        if i == j: Q[(i, j)] = diag[i]
        else:
            both = run([a + b for a, b in zip(e(i), e(j))])
            Q[(i, j)] = [both[c] - diag[i][c] - diag[j][c] for c in range(n)]
def quadpart(vals):
    return [sum(Q[(i, j)][c] * vals[i] * vals[j] for i in range(n) for j in range(i, n)) for c in range(n)]
test = [F(1,3), F(-2,5), F(1,2), F(3,7), F(2,3), F(-1,6), F(5,4)]
assert run(test) == quadpart(test)
# family part at y = yt = 1 (S = 2, z = 1): constants and the linear map
one = (QI(1), QI(1), QI(1), QI(1))
cY11 = run([0]*n, ys=one)
lin11 = [[run(e(i), ys=one)[c] - diag[i][c] - cY11[c] for c in range(n)] for i in range(n)]   # lin11[i][c]
# split: 24 S k (S=2 -> 48 k) + z T k
T = [[lin11[i][c] - (48 if i == c else 0) for c in range(n)] for i in range(n)]
print("T (rows: source k_i, cols: target)"); [print("  ", [str(x) for x in r]) for r in T]
print("cY at y=yt=1:", [str(x) for x in cY11])
# verify the model at a generic point with gauge and both couplings real
y, yt = F(2, 3), F(-1, 2); g, gp = F(3, 5), F(2, 7)
S = y*y + yt*yt; z = y*yt
s, t = g*g, gp*gp
w = 9*s + 3*t
G = F(9,32)*s*s + F(3,16)*s*t + F(3,32)*t*t
cg = [G, G, F(9,16)*s*s - F(3,8)*s*t + F(3,16)*t*t, 0, 0, 0, F(3,4)*s*t]
cY = [-6*(y**4 + yt**4), -6*(y**4 + yt**4), -24*z*z - 12*(y*y - yt*yt)**2, -24*S*z, -24*S*z, -24*z*z, -24*z*z + 12*(y*y - yt*yt)**2]
model = [quadpart(test)[c] - w*test[c] + 24*S*test[c] + z*sum(T[i][c]*test[i] for i in range(n)) + cg[c] + cY[c] for c in range(n)]
full = run(test, g, gp, (QI(y), QI(yt), QI(y), QI(yt)))
print("model reproduces the field computation:", model == full)
json.dump({"Q": {f"{i},{j}": [str(x) for x in v] for (i, j), v in Q.items()}, "T": [[str(x) for x in r] for r in T]}, open("beta_fit.json", "w"))
