import sys
sys.path.insert(0, 'lib')
import GA
from fractions import Fraction as F
from itertools import combinations

def setup(N):
    sq = GA.sig(2*N, 0)
    B = [{(2*j, 2*j+1): F(1)} for j in range(N)]
    one = GA.sc(1)
    # unnormalised rotor R' = prod (1 - B_j), R = R'/2^{N/2}
    R = one
    for j in range(N):
        R = GA.mul(R, GA.sub(one, B[j]), sq)
    f = one
    for j in range(1, N):
        f = GA.mul(f, GA.scal(F(1, 2), GA.add(one, GA.mul(B[0], B[j], sq))), sq)
    return sq, B, R, f

def traces(N, c):
    """J acts by X -> R X W, W = w^(N mod 2) B_1^c, w=(1-B_1)/sqrt2; returns (tr J, tr J^2) on S+ and S-,
    with the power of sqrt2 cleared (N + (N mod 2) even)."""
    sq, B, R, f = setup(N)
    one = GA.sc(1)
    W = one
    if N % 2:
        W = GA.sub(one, B[0])
    for _ in range(c):
        W = GA.mul(W, B[0], sq)
    norm = F(1, 2 ** ((N + N % 2) // 2))
    R2 = GA.mul(R, R, sq); W2 = GA.mul(W, W, sq)
    fW = GA.mul(f, W, sq); fW2 = GA.mul(f, W2, sq)
    out = {}
    blades = GA.all_blades(2*N)
    for par in (0, 1):
        t1 = F(0); t2 = F(0); d = F(0)
        for b in blades:
            if len(b) % 2 != par: continue
            X = {b: F(1)}
            Y = GA.mul(GA.mul(R, X, sq), fW, sq)
            t1 += Y.get(b, 0)
            Y2 = GA.mul(GA.mul(R2, X, sq), fW2, sq)
            t2 += Y2.get(b, 0)
            d += GA.mul(X, f, sq).get(b, 0)
        t1 *= norm; t2 *= norm * norm
        # n1 + nL + 2 neta = d ; n1 - nL = t1 ; n1 + nL - 2 neta = t2
        s = (d + t2) / 2; neta = (d - t2) / 4
        n1 = (s + t1) / 2; nL = (s - t1) / 2
        out[par] = (int(d), n1, nL, neta)
    return out

for N in (2, 3, 4):
    for c in range(4):
        print(N, c, traces(N, c))
