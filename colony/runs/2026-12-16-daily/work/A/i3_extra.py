exec(open("i3_closure.py").read().split("# ---- module representation")[0])
# direct generator with the phase named
G = sc(QI(4), sc(I4, addq(sc(mcoef, X), sc(mcoef.conj(), Xd))))
G2 = mul(G, G); G3 = mul(G2, G)
print("G^3 = -G:", addq(G3, G) == {}, " G^dag = -G:", addq(dag(G), G) == {})
for (C, S) in ((F(3, 5), F(4, 5)),):
    u = addq(ONEQ, sc(QI(1 - C), G2), sc(QI(S), G))
    Eu = mul(mul(u, E0), dag(u))
    vals = [tau(F(c), Eu) for c in (0, 1)]
    print("direct generator: unitary", addq(mul(u, dag(u)), sc(QI(-1), ONEQ)) == {}, "kappa*2CS =", (vals[1].re - vals[0].re) * 16, " 2CS =", 2 * C * S)
# weight-zero part commutes with B_-
H0 = proj(H, (0, 0, 0, 0))
print("[H0, B_-] = 0:", comm(H0, Bm) == {}, " [H, B_-] = 0:", comm(H, Bm) == {}, " [H_alpha, B_-] = 0:", comm(Ha, Bm) == {})
# lambda_k family: Pi' = idempotent of y = s_01 + eps s_23 (sign to be chosen), lambda_k(x) = <(1 - k Pi') x>_0
P0 = ONEQ
for j in range(4):
    P0 = mul(P0, mul(w[j], v[j]))
s01 = mul(mul(v[0], v[1]), P0); s23 = mul(mul(v[2], v[3]), P0)
for eps in (1, -1):
    y = addq(s01, sc(QI(eps), s23))
    Pi = sc(QI(F(1, 2)), mul(y, dag(y)))
    print("eps", eps, "idempotent:", addq(mul(Pi, Pi), sc(QI(-1), Pi)) == {}, " <Pi>_0 =", Pi.get((), QI(0)), " tau_c(Pi) c=1:", tau(F(1), Pi))
    for (C, S) in ((F(3, 5), F(4, 5)), (F(3, 5), F(-4, 5))):
        u = addq(ONEQ, sc(QI(1 - C), T2), sc(QI(S), T))
        Eu = mul(mul(u, E0), dag(u))
        ov = mul(Pi, Eu).get((), QI(0))
        print("   C,S", C, S, " <Pi u E0 u^dag>_0 =", ov, " lambda_k at k=3/2:", Eu.get((), QI(0)) - F(3, 2) * ov.re)
print("E0 scalar part", E0.get((), QI(0)))
