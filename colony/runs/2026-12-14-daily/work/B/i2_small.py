import sys, time
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
from i2_flags import setup, frame_from_reflections, flag_atoms, coeff_vector, REFL4, REFL3

def greedy(n, REFL, cand):
    S, e, f = setup(n)
    blades = [b for b in GA.all_blades(2 * n) if len(b) % 2 == 0]
    basis_rows = []   # echelon rows (list of dict col->val), with pivots
    pivots = {}
    def reduce(v):
        v = dict(v)
        while v:
            c = min(v)
            if c in pivots:
                r = pivots[c]
                fac = v[c] / r[c]
                for k, x in r.items():
                    nv = v.get(k, 0) - fac * x
                    if nv == 0:
                        v.pop(k, None)
                    else:
                        v[k] = nv
            else:
                return v
        return None
    idx = {b: i for i, b in enumerate(blades)}
    chosen = []
    rank = 0
    for (i, j) in cand:
        U = frame_from_reflections(n, REFL[i]); Up = frame_from_reflections(n, REFL[j])
        atoms, bs = flag_atoms(n, U, Up, S, e, f)
        gained = 0
        for a in atoms.values():
            v = reduce({idx[b]: c for b, c in a.items()})
            if v:
                pivots[min(v)] = v
                gained += 1
        if gained:
            chosen.append((i, j, gained)); rank += gained
        if rank >= (70 if n == 4 else 20):
            break
    return chosen, rank

t = time.time()
cand = [(i, j) for i in range(len(REFL4)) for j in range(len(REFL4))]
cand.sort(key=lambda p: (len(REFL4[p[0]]) + len(REFL4[p[1]]), p))
ch, r = greedy(4, REFL4, cand)
print(r, len(ch), ch, time.time() - t)
cand = [(i, j) for i in range(len(REFL3)) for j in range(len(REFL3))]
ch, r = greedy(3, REFL3, cand)
print(r, len(ch), ch)
