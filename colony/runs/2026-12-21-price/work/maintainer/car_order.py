"""Exact check of the two-step proof: primitive idempotents of the integer CAR order have valuation -k."""
import os, sys, random
from fractions import Fraction as F
from itertools import product
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 5, 'lib'))
import GA
from GA import mul, add, sub, scal, sc, gen, eq, is_zero, check

random.seed(7)
H = F(1, 2)
def v2n(n):
    n, c = abs(n), 0
    while n % 2 == 0: n //= 2; c += 1
    return c
def v2(x): return min(v2n(c.numerator) - v2n(c.denominator) for c in x.values() if c)
def prod(xs, S):
    o = sc(1)
    for x in xs: o = mul(o, x, S)
    return o
def setup(k):
    S = tuple([1, -1] * k)
    a = [scal(H, add(gen(2*i), gen(2*i+1))) for i in range(k)]
    b = [scal(H, sub(gen(2*i), gen(2*i+1))) for i in range(k)]
    return S, a, b

for k in (1, 2, 3):
    S, a, b = setup(k)
    # step 1: all 4^k ordered monomials (1, a, a', aa' on each rung) lie in 2^-k times the blade order
    mons = [prod([f for i, w in enumerate(ws) for f in {0: [], 1: [a[i]], 2: [b[i]], 3: [a[i], b[i]]}[w]], S)
            for ws in product(range(4), repeat=k)]
    check(f"k={k}: 2^k * monomial has integer blade coefficients", all((c * 2**k).denominator == 1 for m in mons for c in m.values()))
    # the order is Mat_{2^k}(Z): matrix units a_T P a'_S (P = prod a'_i a_i, killed on the left by every a'_i)
    P = prod([mul(b[i], a[i], S) for i in range(k)], S)
    subsets = list(product((0, 1), repeat=k))
    up = [prod([a[i] for i in range(k) if s[i]], S) for s in subsets]
    dn = [prod([b[i] for i in reversed(range(k)) if s[i]], S) for s in subsets]
    E = [[prod([u, P, d], S) for d in dn] for u in up]
    n = 2**k
    if k <= 2:
        ok = all(eq(mul(E[i][j], E[p][q], S), E[i][q] if j == p else {}) for i in range(n) for j in range(n) for p in range(n) for q in range(n))
        check(f"k={k}: matrix units", ok)
    check(f"k={k}: diagonal units sum to 1", eq(add(*[E[i][i] for i in range(n)]), sc(1)))
    # each generator is an integer combination of matrix units (entries via the trace, 2^k <x E_ji>_0)
    ent = lambda x: [[2**k * mul(x, E[j][i], S).get((), F(0)) for j in range(n)] for i in range(n)]
    check(f"k={k}: generators are integer matrices", all(e.denominator == 1 for x in a + b for r in ent(x) for e in r))
    # step 2: random rank-one integral idempotents: conjugates of a matrix unit by integral elementary units
    vals, scal_ok = set(), True
    for _ in range(12):
        X = E[0][0]
        for _ in range(5):
            i, j = random.sample(range(n), 2)
            t = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 6])
            X = prod([add(sc(1), scal(t, E[i][j])), X, sub(sc(1), scal(t, E[i][j]))], S)
        scal_ok = scal_ok and eq(mul(X, X, S), X) and X.get((), 0) == F(1, n)
        vals.add(v2(X))
    check(f"k={k}: random primitive idempotents: scalar part 2^-k, valuation exactly -k {vals}", scal_ok and vals == {-k})
    if k >= 2:
        R2 = add(E[0][0], E[1][1])
        print(f"   k={k}: a rank-two idempotent has valuation {v2(R2)}; the identity {v2(sc(1))} (so primitivity is needed)")

# k = 1, exhaustive box: idempotents alpha + beta a + gamma a' + delta aa'
S, a, b = setup(1)
got = []
for c in product(range(-4, 5), repeat=4):
    x = add(sc(c[0]), scal(c[1], a[0]), scal(c[2], b[0]), scal(c[3], mul(a[0], b[0], S)))
    if eq(mul(x, x, S), x) and not is_zero(x) and not eq(x, sc(1)): got.append(v2(x))
check(f"k=1: all {len(got)} nontrivial idempotents in the box have valuation -1", set(got) == {-1})

# over Z[1/2]: Witt basis U(.)U^-1, U = 1 + t a'_0 a'_1; new pairs are vectors with the same relations
S, a, b = setup(2)
out = []
for t in (F(1), F(1, 2), F(1, 4), F(3, 8)):
    U, Ui = add(sc(1), scal(t, mul(b[0], b[1], S))), sub(sc(1), scal(t, mul(b[0], b[1], S)))
    A = [prod([U, x, Ui], S) for x in a]; B = [prod([U, x, Ui], S) for x in b]
    ok = all(len(bl) == 1 for x in A + B for bl in x)
    for i in range(2):
        for j in range(2):
            ok = ok and eq(add(mul(A[i], B[j], S), mul(B[j], A[i], S)), sc(1 if i == j else 0))
            ok = ok and is_zero(add(mul(A[i], A[j], S), mul(A[j], A[i], S))) and is_zero(add(mul(B[i], B[j], S), mul(B[j], B[i], S)))
    Q = prod([mul(B[i], A[i], S) for i in range(2)], S)
    ok = ok and eq(mul(Q, Q, S), Q) and Q.get((), 0) == F(1, 4)
    check(f"k=2, t={t}: Witt basis of vectors, vacuum projector idempotent, scalar part 1/4", ok)
    out.append((str(t), v2(Q)))
print("   k=2 (t, valuation):", out)
check("k=2: valuation -2 at t=1, lower at t=1/2, 1/4, 3/8", [x[1] for x in out] == [-2, -3, -4, -5])
# k = 1: the null vectors of the plane are two lines, so Witt bases differ by rescaling and exchange only
S, a, b = setup(1)
check("k=1: rescaling fixes both projectors, valuation -1", all(eq(mul(scal(l, a[0]), scal(1/l, b[0]), S), mul(a[0], b[0], S)) for l in (F(2), F(1, 8))) and v2(mul(a[0], b[0], S)) == v2(mul(b[0], a[0], S)) == -1)
print("FAILURES:", GA.FAILURES)
