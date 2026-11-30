import sys
src = open("/home/claude/zero-divisors/colony/runs/2026-11-30-einstein-routes/work/FA/explore2.py").read()
exec(src.split("G = {n: gramT")[0])
import pickle
def vecW(c): 
    out = {}
    for i in range(4):
        if c[i] != 0: out = GA.add(out, GA.scal(Fr(c[i]), W[i]))
    return out
def apply_h(Hm, v):
    # h(a) = sum_m (a . e^m)... Hm[m][n]: h(e_m) = sum_n Hm[m][n] e_n ; a = sum a^m e_m, a^m = a.e^m
    out = {}
    for m in range(4):
        am = st.dot(v, REC[m]) if v else Fr(0)
        if am != 0:
            for n in range(4):
                if Hm[m][n] != 0: out = GA.add(out, GA.scal(am * Hm[m][n], W[n]))
    return out
def R1(Hm, k):
    kv = vecW(k); T = [Fr(0)] * 36
    for q, (c, d) in enumerate(PAIRS):
        B = wedge(W[c], W[d], 1, 1)
        kB = comm(kv, B)                       # k . B (vector)
        img = GA.scal(Fr(1, 2), wedge(kv, apply_h(Hm, kB), 1, 1)) if kB else {}
        cs = st.coords(img, L2W) if img else [Fr(0)] * 6
        for p in range(6): T[p * 6 + q] = cs[p]
    return T
# symmetric h basis: h(e_m) = sum_n Hm[m][n] e_n symmetric w.r.t. metric: e_n . h(e_m) = e_m . h(e_n) -> Hm[m][n] eta_n = Hm[n][m] eta_m
SYM = []
for m in range(4):
    for n in range(m, 4):
        Hm = [[Fr(0)] * 4 for _ in range(4)]
        Hm[m][n] = Fr(ETA[n]); Hm[n][m] = Fr(ETA[m])
        if m == n: Hm[m][m] = Fr(ETA[m])
        SYM.append(Hm)
KS = [(3, 1, 0, 2), (1, 0, 0, 1), (0, 1, 2, 2), (2, 1, -1, 3), (5, 0, 0, 3), (1, 1, 1, 0)]
names = ["Y", "Ric0", "S2", "Hw", "Mw", "Yd"]
FORMS["Ric0"] = None; FORMS["S2"] = None
def val(n, T1, T2):
    if n == "Ric0": return ric0sq(T1, T2)
    if n == "S2": return scalar(T1) * scalar(T2)
    return FORMS[n](F_of(T1), F_of(T2))
sym_vecs = {n: [] for n in names}
for k in KS:
    Ts = [R1(Hm, k) for Hm in SYM]
    assert all(not any(bianchi(T)) for T in Ts)
    print("k", k, "rank of first-order curvatures", GA.rank_of_vectors(Ts))
    for n in names:
        sym_vecs[n].extend([val(n, Ts[i], Ts[j]) for i in range(10) for j in range(i, 10)])
for n in names: print(n, "symbol", "ZERO" if not any(sym_vecs[n]) else "nonzero")
base = ["Y", "Ric0", "S2", "Hw"]
print("rank of symbol map on the 4:", GA.rank_of_vectors([sym_vecs[n] for n in base]))
print("rank Ric0,S2:", GA.rank_of_vectors([sym_vecs[n] for n in ["Ric0", "S2"]]))
print("Y + Ric0 symbol zero:", all(a + b == 0 for a, b in zip(sym_vecs["Y"], sym_vecs["Ric0"])))
# values on a transverse trace-free polarisation and the trace, timelike k
k = (3, 1, 0, 2)   # Q = 9-1-4=4
# TT: need h k = 0, tr h = 0. vectors orthogonal to k: m1=(0,0,1,0), m2 = (1,3,0,0)?? k.m2 = 3-3=0, Q(m2)=1-9=-8 ; m3=(2,0,0,3): k.m3=6-6=0 Q=4-9=-5; m1.m2=0, m1.m3=0, m2.m3=2
def dyad(u, v):
    # h(a) = (a.u) v + (a.v) u  -> Hm[m][n] = u_m(lower) v^n + ...
    ul = [u[i] * ETA[i] for i in range(4)]; vl = [v[i] * ETA[i] for i in range(4)]
    return [[Fr(ul[m] * v[n] + vl[m] * u[n]) for n in range(4)] for m in range(4)]
m1 = (0, 0, 1, 0); m2 = (1, 3, 0, 0)
hx = dyad(m1, m2)     # cross polarisation: traceless since m1.m2 = 0, transverse since both orth to k
Tx = R1(hx, k)
print("TT sample: scalar", scalar(Tx), "ric0sq", ric0sq(Tx, Tx), "Y", val("Y", Tx, Tx), "Mw", val("Mw", Tx, Tx))
hid = [[Fr(1) if m == n else Fr(0) for n in range(4)] for m in range(4)]
Ti = R1(hid, k)
print("trace sample: scalar", scalar(Ti), "ric0sq", ric0sq(Ti, Ti), "Y", val("Y", Ti, Ti), "Mw", val("Mw", Ti, Ti))
# null k
kn = (1, 0, 0, 1); hp = dyad((0, 1, 0, 0), (0, 0, 1, 0)); Tn = R1(hp, kn)
print("null TT: ", [val(n, Tn, Tn) for n in names], "curv nonzero", any(Tn))
print("ricci of trace sample", ricci(Ti))
