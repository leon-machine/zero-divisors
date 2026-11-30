"""Referee C, script 1: totally singular codes, coset lemma, maximal-code table, exhaustively for n <= 8.
Forms are read off the algebra (blade squares and commutation), not from the stored formulas."""
import sys
from fractions import Fraction as F
from cl import sig, Alg, add, scal

def popc(x): return bin(x).count("1")

def forms(alg):
    N = 1 << alg.n
    qv = [0 if alg.sqsign(s) == 1 else 1 for s in range(N)]
    bmat = [[0 if alg.commute(s, t) else 1 for t in range(N)] for s in range(N)]
    return qv, bmat

def span(gs):
    out = {0}
    for g in gs:
        out |= {x ^ g for x in out}
    return frozenset(out)

def all_singular_codes(vecs, qv, bm):
    """every totally singular subspace inside the set vecs (assumed a subspace), level by level"""
    sing = [v for v in vecs if v and qv[v] == 0]
    levels = [{frozenset({0})}]
    while True:
        nxt = set()
        for C in levels[-1]:
            for v in sing:
                if v in C or qv[v]: continue
                if any(bm[v][c] for c in C): continue
                nxt.add(C | frozenset(x ^ v for x in C))
        if not nxt: break
        levels.append(nxt)
    return levels

def perp(C, vecs, bm): return [t for t in vecs if all(bm[t][c] == 0 for c in C)]

def is_max(C, vecs, qv, bm):
    return not any(t not in C and qv[t] == 0 for t in perp(C, vecs, bm))

def dimof(C): return len(C).bit_length() - 1

def table(p, q):
    n = p + q; r = (p - q) % 8
    if r in (0, 2): return 2 ** (n // 2), n // 2, 0, 0
    if r in (4, 6): return -2 ** (n // 2), n // 2 - 1, 2, 0
    if r == 1: return 2 ** ((n + 1) // 2), (n + 1) // 2, 0, 1
    if r == 5: return -2 ** ((n + 1) // 2), (n - 1) // 2, 2, 1
    return 0, (n - 1) // 2, 1, 0

def main(nmax):
    tot4 = idem4 = tot6 = 0
    report = []
    for n in range(1, nmax + 1):
        for p in range(n, -1, -1):
            q = n - p
            alg = sig(p, q)
            qv, bm = forms(alg)
            V = list(range(1 << n))
            G = sum(1 - 2 * x for x in qv)
            Gt, m, d, inrad = table(p, q)
            assert G == Gt, (p, q, G)
            # polar identity, read from the algebra
            assert all(qv[s ^ t] ^ qv[s] ^ qv[t] == bm[s][t] for s in V for t in V)
            levels = all_singular_codes(V, qv, bm)
            every = [C for L in levels for C in L]
            if n <= 4:
                tot4 += len(every); idem4 += sum(len(C) for C in every)
            if n <= 6: tot6 += len(every)
            z = (1 << n) - 1
            rad = [s for s in V if all(bm[s][t] == 0 for t in V)]
            for C in every:
                Cp = perp(C, V, bm)
                assert all(qv[t ^ c] == qv[t] for t in Cp for c in C)
                Gq = sum(1 - 2 * qv[t] for t in Cp) // len(C) if True else 0
                assert G == sum(1 - 2 * qv[t] for t in Cp)
                assert sum(1 - 2 * qv[t] for t in Cp) % len(C) == 0
                delta = dimof(frozenset(C) & frozenset(rad))
                assert dimof(frozenset(Cp)) == n - dimof(C) + delta
            maxi = [C for C in every if is_max(C, V, qv, bm)]
            assert set(maxi) == levels[-1], (p, q)   # all maximal codes have the top dimension
            for C in maxi:
                Cp = perp(C, V, bm)
                assert dimof(C) == m and len(Cp) == len(C) * 2 ** d
                assert all(qv[t] == 1 for t in Cp if t not in C)
                assert (n % 2 == 1 and z in C) == bool(inrad), (p, q, sorted(C))
                assert n == 2 * m + d - inrad
            # half-dimensional code exists iff p-q = 0,2 mod 8
            assert (n % 2 == 0 and len(levels) - 1 >= n // 2) == ((p - q) % 8 in (0, 2))
            report.append((p, q, (p - q) % 8, G, m, d, len(maxi), len(every)))
    return tot4, idem4, tot6, report

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    t4, i4, t6, rep = main(nmax)
    print("n<=4: codes", t4, "idempotents", i4, "; n<=6 codes", t6)
    for r in rep: print("(p,q)=(%d,%d) p-q=%d G=%d m=%d d=%d #maximal=%d #singular codes=%d" % r)
