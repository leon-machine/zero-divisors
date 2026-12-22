# Shared helpers for attack T2 (states). Exact arithmetic only.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from fractions import Fraction as F
from itertools import product
import GA

def setup(k):
    """Cl(k,k): e_j = generator 2j (square +1), f_j = generator 2j+1 (square -1)."""
    sq = tuple([1, -1] * k)
    e = [GA.gen(2 * j) for j in range(k)]
    f = [GA.gen(2 * j + 1) for j in range(k)]
    return sq, e, f

def dag(x):
    """Blade inverse for the stored split: reverse, and a sign per f-generator."""
    out = {}
    for b, c in x.items():
        g = len(b)
        s = (-1) ** (g * (g - 1) // 2) * (-1) ** sum(1 for i in b if i % 2 == 1)
        out[b] = c * s
    return out

def M(*xs, sq):
    r = GA.sc(1)
    for x in xs:
        r = GA.mul(r, x, sq)
    return r

def copies(k, sq, e, f, order=None):
    """Rung copies in the given order: E_j = e_j G, F_j = f_j G, G = product of p_i over earlier rungs."""
    order = list(range(k)) if order is None else order
    p = [GA.mul(f[j], e[j], sq) for j in range(k)]
    E, Fs, P = {}, {}, {}
    G = GA.sc(1)
    for j in order:
        E[j] = GA.mul(e[j], G, sq); Fs[j] = GA.mul(f[j], G, sq)
        P[j] = GA.mul(Fs[j], E[j], sq)
        G = GA.mul(G, p[j], sq)
    return [E[j] for j in range(k)], [Fs[j] for j in range(k)], [P[j] for j in range(k)], p

def scalar(x):
    return x.get((), F(0))

def omega_from_rho(rho, k, sq):
    n = 2 ** k
    return lambda x: n * scalar(GA.mul(rho, x, sq))

def gram_signature(om, k, sq):
    bl = GA.all_blades(2 * k)
    els = [{b: F(1)} for b in bl]
    G = [[om(GA.mul(a, dag(b), sq)) for b in els] for a in els]
    return GA.congruence_signature(G)

def is_state(om, k, sq):
    pos, neg, zer = gram_signature(om, k, sq)
    return neg == 0 and om(GA.sc(1)) == 1
