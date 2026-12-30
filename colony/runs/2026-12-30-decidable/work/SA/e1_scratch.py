import sys, time
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
from itertools import combinations, product
import GA
from GA import add, sub, scal, mul, gen, sc

def sq(n): return tuple([1, -1] * n)
def e(j): return gen(2 * j)
def f(j): return gen(2 * j + 1)
def v(j): return scal(F(1, 2), add(e(j), f(j)))
def w(j): return scal(F(1, 2), sub(e(j), f(j)))
def blades(idx): return [{tuple(c): F(1)} for r in range(len(idx) + 1) for c in combinations(idx, r)]
def dagger(x):
    out = {}
    for b, c in x.items():
        g = len(b)
        out[b] = c * F(-1) ** (g * (g - 1) // 2) * F(-1) ** sum(1 for i in b if i % 2 == 1)
    return out
def flip(x, which): return {b: c * F(-1) ** sum(1 for i in b if i in which) for b, c in x.items()}
def s0(x): return x.get((), F(0))
def on(j, S): return mul(v(j), w(j), S)
def off(j, S): return mul(w(j), v(j), S)
def proj(bits, rungs, S):
    P = sc(1)
    for j, b in zip(rungs, bits):
        P = mul(P, on(j, S) if b else off(j, S), S)
    return P
def val(rho, x, S): return s0(mul(rho, x, S)) / s0(rho)

t0 = time.time()
n = 4; S = sq(n)
P0 = proj((0, 0), (0, 1), S)
a, b = F(3, 5), F(4, 5)
y = mul(add(scal(a, v(0)), scal(b, v(1))), P0, S)
rho_sys = mul(y, dagger(y), S)
print("rho_sys terms", len(rho_sys), s0(rho_sys), val(rho_sys, on(0, S), S), val(rho_sys, on(1, S), S))
strings = list(product((0, 1), repeat=2))
rho = {s: mul(rho_sys, proj(s, (2, 3), S), S) for s in strings}
rho_sym = scal(F(1, 4), rho_sys)
allB = blades(range(2 * n))
ok = True
for B in allB:
    avg = sum(val(rho[s], B, S) for s in strings) / 4
    ok = ok and avg == val(rho_sym, B, S)
print("average of string models = symmetric model on all 256 blades:", ok, time.time() - t0)
sysB = blades(range(4))
print("system blades independent of s:", all(len({val(rho[s], B, S) for s in strings}) == 1 and val(rho[(0,0)], B, S) == val(rho_sym, B, S) for B in sysB))
Y = add(scal(F(1, 2), on(2, S)), scal(F(1, 4), on(3, S)))
for s in strings:
    print(s, val(rho[s], Y, S), val(rho[s], on(0, S), S), val(rho[s], sub(Y, on(0, S)), S) < 0)
print("sym:", val(rho_sym, Y, S), val(rho_sym, sub(Y, on(0, S)), S))
# sign change of f on rung 2 fixes rho_sym, permutes string models
print(flip(rho_sym, {5}) == rho_sym, flip(rho_sym, {4}) == rho_sym, [flip(rho[s], {5}) == rho[(1 - s[0], s[1])] for s in strings])
# blades on which the string models differ from the symmetric one
print(sum(1 for B in allB if any(val(rho[s], B, S) != val(rho_sym, B, S) for s in strings)))
print(time.time() - t0)
