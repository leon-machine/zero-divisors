"""Scratch: invariant quadratic forms of the reduced field strength with the frame's metric on form indices."""
import sys, os, importlib.util, time
from fractions import Fraction as Fr
from itertools import combinations
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, LAB + "/lib")
import tp_premise, GA
tp_premise.configure(LAB + "/store")
spec = importlib.util.spec_from_file_location("st", LAB + "/store/claims/synthesis.curvature-only-tractor-actions-are-macdowell-mansouri/check.py")
st = importlib.util.module_from_spec(spec); spec.loader.exec_module(st)
mul, comm, sc, wedge, W, L2W, PAIRS, E, I6 = st.mul, st.comm, st.sc, st.wedge, st.W, st.L2W, st.PAIRS, st.E, st.I6
ETA = [1, -1, -1, -1]

def sparse_null(rows, n):
    piv = {}
    for r in rows:
        r = dict(r)
        while r:
            c = min(r)
            if c in piv:
                f = r[c]; p = piv[c]
                for k, v in p.items():
                    nv = r.get(k, 0) - f * v
                    if nv == 0: r.pop(k, None)
                    else: r[k] = nv
            else:
                f = r[c]
                piv[c] = {k: v / f for k, v in r.items()}
                break
    free = [c for c in range(n) if c not in piv]
    # back substitution: for each free col, solve
    out = []
    order = sorted(piv, reverse=True)
    for fc in free:
        x = {fc: Fr(1)}
        for c in order:
            p = piv[c]
            s = Fr(0)
            for k, v in p.items():
                if k != c and k in x:
                    s += v * x[k]
            if s != 0:
                x[c] = -s
        out.append(x)
    return out, len(piv)

def tensor_action(A1, A2):
    """A1 (k1 x k1), A2 (k2 x k2) column convention [i][j] = coefficient of basis i in image of basis j.
    Returns sparse columns of A1 x 1 + 1 x A2 on index (i1*k2 + i2)."""
    k1, k2 = len(A1), len(A2)
    cols = {}
    for j1 in range(k1):
        for j2 in range(k2):
            col = {}
            for i1 in range(k1):
                if A1[i1][j1] != 0:
                    col[i1 * k2 + j2] = col.get(i1 * k2 + j2, 0) + A1[i1][j1]
            for i2 in range(k2):
                if A2[i2][j2] != 0:
                    col[j1 * k2 + i2] = col.get(j1 * k2 + i2, 0) + A2[i2][j2]
            cols[j1 * k2 + j2] = {k: v for k, v in col.items() if v != 0}
    return cols

def inv_forms(colsU, nU, colsV=None, nV=None):
    """colsU: list (per generator) of sparse column dicts on U. symmetric forms on U if colsV None."""
    sym = colsV is None
    if sym:
        colsV, nV = colsU, nU
        idx = {}
        for i in range(nU):
            for j in range(i, nU):
                idx[(i, j)] = len(idx)
        var = lambda i, j: idx[(i, j) if i <= j else (j, i)]
        nv = len(idx)
    else:
        var = lambda i, j: i * nV + j
        nv = nU * nV
    rows = []
    for g in range(len(colsU)):
        cu, cv = colsU[g], colsV[g]
        for i in range(nU):
            for j in range(nV if not sym else nU):
                if sym and j < i: continue
                r = {}
                for m, v in cu[i].items():
                    k = var(m, j); r[k] = r.get(k, 0) + v
                for m, v in cv[j].items():
                    k = var(i, m); r[k] = r.get(k, 0) + v
                r = {k: Fr(v) for k, v in r.items() if v != 0}
                if r: rows.append(r)
    null, rk = sparse_null(rows, nv)
    return null, nv, var

lam = Fr(9, 7)
I, X, V = st.data(lam)
gIV = st.stabiliser([I, V])
VT = [wedge(W[a], V, 1, 1) for a in range(4)]
t0 = time.time()
AL = [st.act(xi, L2W) for xi in gIV]
AT = [st.act(xi, VT) for xi in gIV]
UL = [tensor_action(a, a) for a in AL]       # Lorentz block (x) forms
UT = [tensor_action(t, a) for t, a in zip(AT, AL)]
nL, nvL, varL = inv_forms(UL, 36)
print("Lorentz block invariant forms", len(nL), time.time() - t0)
nT, nvT, varT = inv_forms(UT, 24)
print("translation block invariant forms", len(nT), time.time() - t0)
nX, _, _ = inv_forms(UL, 36, UT, 24)
print("cross forms", len(nX), time.time() - t0)
import pickle
pickle.dump((nL, nT), open("/home/claude/scratch/FA/null.pkl", "wb"))
