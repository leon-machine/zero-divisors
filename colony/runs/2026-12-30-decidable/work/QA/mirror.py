"""Problem 2: exact linear algebra on the stored susceptibility form (work script)."""
from fractions import Fraction as Fr
from itertools import product
NF = 3
# states of one family's fifteen: (name, multiplicity, B, L, Y, T3)
FIF = [("Qu", 3, Fr(1,3), 0, Fr(1,6), Fr(1,2)), ("Qd", 3, Fr(1,3), 0, Fr(1,6), Fr(-1,2)),
       ("uc", 3, Fr(-1,3), 0, Fr(-2,3), 0), ("dc", 3, Fr(-1,3), 0, Fr(1,3), 0),
       ("nu", 1, 0, 1, Fr(-1,2), Fr(1,2)), ("e", 1, 0, 1, Fr(-1,2), Fr(-1,2)), ("ec", 1, 0, -1, 1, 0)]
def species(phase, NH=1):
    """list of (label, weight, charges dict). weight: multiplicity for fermions, twice it for complex bosons."""
    sp = []
    for f in range(NF):
        for (nm, mult, B, L, Y, T3) in FIF:
            ch = dict(B=B, L=L, Y=Y, T3=T3, Q=Y+T3, BL=B-L, ER=(1 if (nm == "ec" and f == 0) else 0))
            for g in range(NF): ch["L%d"%g] = (L if g == f else 0)
            sp.append(("%s%d"%(nm, f), Fr(mult), ch))
    def bos(nm, w, Y, T3):
        ch = dict(B=0, L=0, Y=Y, T3=T3, Q=Y+T3, BL=0, ER=0)
        for g in range(NF): ch["L%d"%g] = 0
        sp.append((nm, Fr(w), ch))
    if phase == "sym":
        for h in range(NH):
            bos("H+%d"%h, 2, Fr(1,2), Fr(1,2)); bos("H0%d"%h, 2, Fr(1,2), Fr(-1,2))
    else:
        bos("W", 4, 0, 1)                       # charge one, two helicities, complex
        for h in range(NH): bos("H+%d"%h, 2, Fr(1,2), Fr(1,2))
    return sp
def chi(sp, X, Xp):
    return sum(w*c[X]*c[Xp] if isinstance(X, str) else w*X(c)*Xp(c) for (_, w, c) in sp)
def ch(X):
    return (lambda c: c[X]) if isinstance(X, str) else X
def gram(sp, Xs):
    f = [ch(X) for X in Xs]
    return [[sum(w*f[i](c)*f[j](c) for (_, w, c) in sp) for j in range(len(f))] for i in range(len(f))]
def solve(A, b):
    n = len(A); M = [list(map(Fr, A[i])) + [Fr(b[i])] for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        M[i] = [x/M[i][i] for x in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0: M[r] = [x - M[r][i]*y for x, y in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]
def equilibrium(sp, conserved, values):
    """mu = sum c_A X_A with chi(X_A, mu) = values[A]; returns the function mu on charge dicts."""
    G = gram(sp, conserved); c = solve(G, values); f = [ch(X) for X in conserved]
    return lambda cd: sum(ci*fi(cd) for ci, fi in zip(c, f))
def dens(sp, X, mu):
    f = ch(X); return sum(w*f(c)*mu(c) for (_, w, c) in sp)
BLf = lambda g: (lambda c: Fr(c["B"])/3 - c["L%d"%g])
for phase, gauge in (("sym", ["Y", "T3"]), ("br", ["Q"])):
    sp = species(phase)
    # full equilibrium at unit B-L (single conserved number)
    mu0 = equilibrium(sp, gauge + ["BL"], [0]*len(gauge) + [1])
    cB = dens(sp, "B", mu0); ne0 = dens(sp, "ER", mu0)
    print(phase, "c =", cB, " n(ec_1) at full equilibrium per unit B-L =", ne0)
    # flavour-separated full equilibrium with equal flavours: same state?
    mu0f = equilibrium(sp, gauge + [BLf(0), BLf(1), BLf(2)], [0]*len(gauge) + [Fr(1,3)]*3)
    print("   equal-flavour state equals it:", all(mu0(c) == mu0f(c) for (_, _, c) in sp))
    # variant A: one conserved B-L (flavours mixed), plus ER conserved, ER displaced by y from its equilibrium value
    muA = equilibrium(sp, gauge + ["BL", "ER"], [0]*len(gauge) + [1, ne0 + 1])
    kA = dens(sp, "B", muA) - cB
    # variant B: three flavour charges conserved (values 1/3 each), plus ER
    muB = equilibrium(sp, gauge + [BLf(0), BLf(1), BLf(2), "ER"], [0]*len(gauge) + [Fr(1,3)]*3 + [ne0 + 1])
    kB = dens(sp, "B", muB) - cB
    print("   variant A (one B-L):      dB/d n(ec_1) =", kA, " f2 slope k/c =", kA/cB)
    print("   variant B (three flavours): dB/d n(ec_1) =", kB, " f2 slope k/c =", kB/cB)
    # stationarity: mu0 has zero affinity for the electron pairing L + ec + H-type: mu(e)+mu(ec) - mu(H0 or 0)
print("unstored:", Fr(7821, 6734), float(Fr(7821,6734)), Fr(1221, 922), float(Fr(1221,922)))
