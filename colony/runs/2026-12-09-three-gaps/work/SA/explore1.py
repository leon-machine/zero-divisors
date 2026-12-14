import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
ONE = GA.sc(F(1))
def dsign(b, sq):
    g = len(b); s = (-1) ** (g * (g - 1) // 2)
    for i in b: s *= sq[i]
    return s
def dag(x, sq): return {b: c * dsign(b, sq) for b, c in x.items()}
def prod(sq, *xs):
    r = ONE
    for x in xs: r = GA.mul(r, x, sq)
    return r
def tau(x): return x.get((), F(0))
def blade(b): return {tuple(b): F(1)}
def bcomm(b1, b2): return (len(b1) * len(b2) - len(set(b1) & set(b2))) % 2 == 0
def maximal_set(sq):
    gens, group = [], {(): F(1)}
    for b in GA.all_blades(len(sq)):
        if not b or dsign(b, sq) != 1 or b in group: continue
        if any(not bcomm(b, g) for g in gens): continue
        new = {}
        for t, s in group.items():
            c, bb = GA.blade_mul(t, b, sq); new[bb] = s * c
        group.update(new); gens.append(b)
    return gens
def blade_atoms(sq):
    gens = maximal_set(sq); out = []
    for mask in range(2 ** len(gens)):
        P = ONE
        for i, b in enumerate(gens):
            s = -1 if (mask >> i) & 1 else 1
            P = prod(sq, P, GA.add(GA.sc(F(1, 2)), GA.scal(F(s, 2), blade(b))))
        out.append(P)
    return out
def vec(x, blades): return [x.get(b, F(0)) for b in blades]
def corner(sq, P):
    blades = GA.all_blades(len(sq)); full, sym = [], []
    for b in blades:
        y = prod(sq, P, blade(b), P)
        full.append(vec(y, blades)); sym.append(vec(GA.add(y, dag(y, sq)), blades))
    return GA.rank_of_vectors(full), GA.rank_of_vectors(sym)
def is_proj(sq, P): return P != {} and dag(P, sq) == P and prod(sq, P, P) == P
def decompose(sq, rho, seeds):
    """Schur steps: rho = sum_i lam_i * A_i, A_i atoms, lam_i > 0."""
    out = []
    while rho != {}:
        for Pi in seeds:
            c = tau(prod(sq, Pi, rho)) / tau(Pi)
            if c > 0: break
        else:
            return None
        assert c > 0
        M = prod(sq, rho, Pi, rho)
        n = tau(prod(sq, Pi, rho, rho)) / tau(Pi)
        A = GA.scal(1 / n, M)
        out.append((n / c, A))
        rho = GA.sub(rho, GA.scal(1 / c, M))
    return out
def element(sq, seed, shift):
    blades = GA.all_blades(len(sq))
    x = {b: F(seed[(i * 7 + shift) % len(seed)]) for i, b in enumerate(blades)}
    return {b: c for b, c in x.items() if c}
SEED = [1, 2, 0, -1, 3, 0, 1, 1, -2, 1, 0, 2, 1, -1, 0, 3, 2, 0, 1, 0, 0, 1, 0, -1, 1, 1, 3, 0, 0, -2, 1]
if __name__ == '__main__':
    for p, q in [(1,0),(0,1),(1,1),(2,0),(0,2),(3,0),(0,3),(2,1),(1,2),(1,3),(2,2),(3,1),(0,4),(4,0)]:
        sq = GA.sig(p, q)
        seeds = blade_atoms(sq)
        for nterms in (1, 2, 3, 6):
            rho = {}
            for k in range(nterms):
                y = element(sq, SEED, 3 * k + p + 2 * q)
                rho = GA.add(rho, prod(sq, y, dag(y, sq)))
            rho = GA.scal(1 / tau(rho), rho)
            dec = decompose(sq, rho, seeds)
            ok = dec is not None
            tot = {}
            for lam, A in dec:
                ok = ok and lam > 0 and is_proj(sq, A) and corner(sq, A)[1] == 1
                tot = GA.add(tot, GA.scal(lam, A))
            ok = ok and tot == rho
            wsum = sum(lam * tau(A) for lam, A in dec)
            print((p, q), nterms, 'terms', len(dec), ok, 'corner', corner(sq, seeds[0]), 'wsum', wsum)
