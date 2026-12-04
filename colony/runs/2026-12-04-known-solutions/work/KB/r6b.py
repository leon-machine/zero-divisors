exec(open("r6.py").read().split("# KB-c")[0])
# KB-e: the subtraction terms after symmetric integration
def symavg(f, l):
    """replace the part of f(l) even of degree two in l by the rule l X l -> Q(l)/4 sum g^a X g_a: done by
    evaluating the numerator polynomial; here we use the exact structure: S(-l) = (-l + m)/(Q(l) - m^2)."""
    pass
m = M
for l in [(2, 1, -1, 3), (1, 0, 4, -2)]:
    Ql = dot(l, l); d = photon(l) / (Ql - m * m)
    # sigma(0;l) + sigma(0;-l) over 2: scalar 4m d
    ev = GA.scal(Fr(1, 2), GA.add(sig(Z, l), sig(Z, vs(-1, l))))
    print("sigma0 even:", ev, 4 * m * d)
    # vertex at zero momenta, numerator gamma^nu (m - l) h (m - l) gamma_nu: even part m^2 g^nu h g_nu + g^nu l h l g_nu
    h = (3, 3, 1, 1)
    lhl_avg = GA.scal(Ql / 4, GA.add(*[mul(GU[a], vec(h), G[a]) for a in range(4)]))
    even = GA.add(GA.scal(m * m, vec(h)), lhl_avg)
    res = GA.add(*[mul(GU[n], even, G[n]) for n in range(4)])
    print("lam0 avg:", GA.eq(res, GA.scal(-2 * m * m + Ql, vec(h))))
    # and the raw even part of lambda(0,0) equals the formula before averaging
    evl = GA.scal(Fr(1, 2), GA.add(lam(Z, Z, h, l), lam(Z, Z, h, vs(-1, l))))
    raw = GA.scal(photon(l) / ((Ql - m * m) ** 2), GA.add(*[mul(GU[n], GA.add(GA.scal(m*m, vec(h)), mul(vec(l), vec(h), vec(l))), G[n]) for n in range(4)]))
    print("lam0 even raw:", GA.eq(evl, raw))
# the averaging rule itself: average of l X l over the 8 signed frame vectors scaled so Q = +-1 ... (a design check)
X = GA.add(vec((1,2,0,-1)), GA.scal(Fr(2), I4), mul(G[0], G[2]))
avg = GA.add(*[GA.scal(Fr(1, 4) * S[a], mul(G[a], X, G[a])) for a in range(4)])
rule = GA.scal(Fr(1, 4), GA.add(*[mul(GU[a], X, G[a]) for a in range(4)]))
print("frame average = rule:", GA.eq(avg, rule))
