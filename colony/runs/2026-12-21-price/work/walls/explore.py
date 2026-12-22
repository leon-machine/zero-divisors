import sys, time
sys.path.insert(0, '/home/claude/leon-machine/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations
import GA

t0 = time.time()
def phi(j):
    return sum(1 for i in range(1, j + 1) if i % 8 in (0, 1, 2, 4))

def conj(x):  # Clifford conjugation
    return GA.grade_inv(GA.reverse(x))

def find_idempotent(m):
    sq = GA.sig(0, m)
    blades = [b for b in GA.all_blades(m) if b]
    plus = [b for b in blades if GA.blade_mul(b, b, sq)[0] == 1]
    chosen = []
    group = {(): F(1)}  # blade -> sign, of products of chosen
    for b in plus:
        if all(GA.commutes({b: F(1)}, {c: F(1)}, sq) for c in chosen):
            newg = dict(group)
            ok = True
            for g, s in group.items():
                c, bb = GA.blade_mul(g, b, sq)
                if bb in group:   # product of independent ones would be +-1 or repeat
                    ok = False; break
                newg[bb] = s * c
            if ok:
                chosen.append(b); group = newg
    f = GA.sc(1)
    for b in chosen:
        f = GA.mul(f, GA.add(GA.sc(F(1, 2)), {b: F(1, 2)}), sq)
    return chosen, f

res = {}
for m in range(1, 9):
    sq = GA.sig(0, m)
    # generators anticommute and square -1 -> conj(a) a = Q(u)
    gens_ok = all(GA.eq(GA.mul(GA.gen(i), GA.gen(i), sq), GA.sc(-1)) for i in range(m)) and \
        all(GA.anticommutes(GA.gen(i), GA.gen(j), sq) for i in range(m) for j in range(i + 1, m))
    u = [F(i * i - 3 * i + 2, i + 1) for i in range(m + 1)]
    a = GA.add(GA.sc(u[0]), *[GA.scal(u[i + 1], GA.gen(i)) for i in range(m)])
    Qu = sum(c * c for c in u)
    norm_ok = GA.eq(GA.mul(conj(a), a, sq), GA.sc(Qu))
    chosen, f = find_idempotent(m)
    idem = GA.eq(GA.mul(f, f, sq), f)
    r = len(chosen)
    dim_ideal = (2 ** m) * f.get((), F(0))   # trace of right mult by f
    res[m] = (gens_ok, norm_ok, idem, r, dim_ideal, 2 ** phi(m))
    print('m', m, 'e', m + 1, res[m], 'chosen', chosen)
print('time', time.time() - t0)

# heights
def height_sum(h, N):
    # (x1+...+xN)^j in Z2[x]/(x_i^h); least j with zero
    poly = {tuple([0] * N): 1}
    j = 0
    while poly:
        new = {}
        for mon, c in poly.items():
            for i in range(N):
                if mon[i] + 1 < h:
                    mm = list(mon); mm[i] += 1; mm = tuple(mm)
                    new[mm] = (new.get(mm, 0) + c) % 2
        poly = {k: v for k, v in new.items() if v}
        j += 1
    return j
for h in range(2, 10):
    c = (h - 1).bit_length()
    row = [height_sum(h, N) for N in range(1, 6)]
    print('h', h, 'heights N=1..5', row, 'pred', 2 ** c, 'from N>=', c)
print('d(e) vs 2^ceil(log2 e):', [(e, 2 ** phi(e - 1), 2 ** (e - 1).bit_length()) for e in range(2, 18)])
print('time', time.time() - t0)
