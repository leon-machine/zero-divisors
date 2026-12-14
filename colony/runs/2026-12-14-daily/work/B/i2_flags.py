"""I2 scratch: flag-sector projectors of n modes in Cl_Q(n,n). Exact arithmetic."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations, product
import GA
from GA import add, gen, mul, scal, sub, sc


def setup(n):
    S = GA.sig(n, n)
    e = [gen(i) for i in range(n)]
    f = [gen(n + i) for i in range(n)]
    return S, e, f


def vec(coeffs, basis):
    out = {}
    for c, b in zip(coeffs, basis):
        if c:
            out = add(out, scal(F(c), b))
    return out


def reflect(x, a):
    """reflection of the coefficient list x in the hyperplane orthogonal to a (Euclidean)."""
    xa = sum(F(p) * F(q) for p, q in zip(x, a))
    aa = sum(F(q) * F(q) for q in a)
    return [F(p) - 2 * xa / aa * F(q) for p, q in zip(x, a)]


def frame_from_reflections(n, refl):
    fr = [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]
    for a in refl:
        fr = [reflect(x, a) for x in fr]
    return fr


def prod(xs, S):
    out = sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def flag_atoms(n, U, Up, S, e, f):
    """U, Up: lists of n coefficient vectors (orthogonal frames of V+ and V-), with |U_i|^2 |Up_i|^2 a square
    given as c_i (rational) such that (u_i u'_i)^2 = c_i^2.  Returns dict subset-> atom, plus the bivectors."""
    bs = []
    for u, up in zip(U, Up):
        uu = sum(x * x for x in u)
        pp = sum(x * x for x in up)
        # need sqrt(uu*pp) rational
        c2 = uu * pp
        c = rat_sqrt(c2)
        b = scal(1 / c, mul(vec(u, e), vec(up, f), S))
        bs.append(b)
    prods = {}
    for k in range(n + 1):
        for T in combinations(range(n), k):
            prods[T] = prod([bs[i] for i in T], S)
    atoms = {}
    for signs in product((1, -1), repeat=n):
        a = {}
        for T, p in prods.items():
            s = 1
            for i in T:
                s *= signs[i]
            a = add(a, scal(F(s, 2 ** n), p))
        atoms[signs] = a
    return atoms, bs


def rat_sqrt(q):
    q = F(q)
    from math import isqrt
    a, b = q.numerator, q.denominator
    ra, rb = isqrt(a), isqrt(b)
    assert ra * ra == a and rb * rb == b, q
    return F(ra, rb)


def coeff_vector(x, blades):
    return [x.get(b, F(0)) for b in blades]


def bidegree(blade, n):
    k = sum(1 for i in blade if i < n)
    return (k, len(blade) - k)


REFL3 = [[], [(1, 1, 0)], [(1, 2, 0)], [(1, 1, 1)], [(1, 2, 3)], [(2, 1, 0), (0, 1, 1)], [(1, 0, 2), (1, 1, 1)],
         [(3, 1, 0)], [(1, 3, 1), (2, 0, 1)], [(0, 1, 2)], [(1, -1, 2)], [(2, 1, -1), (1, 0, 1)]]
REFL4 = [[], [(1, 1, 0, 0)], [(1, 2, 0, 0)], [(1, 1, 1, 0)], [(1, 2, 3, 0)], [(1, 1, 1, 1)], [(1, 2, 0, 1)],
         [(2, 1, 0, 0), (0, 1, 1, 0)], [(1, 0, 2, 0), (1, 1, 1, 1)], [(0, 0, 1, 2)], [(1, -1, 2, 1)],
         [(3, 1, 0, 0), (0, 1, 0, 2)], [(0, 1, 1, 1)], [(1, 0, 0, 2), (0, 2, 1, 0)], [(1, 3, 0, 1)],
         [(2, 0, 1, 1), (1, 1, 0, 0)]]


def run(n, REFL, pairs):
    S, e, f = setup(n)
    blades = GA.all_blades(2 * n)
    vecs = []
    nonbal = 0
    Bp = prod(e, S)
    Bm = prod(f, S)
    maxB = 0
    for (i, j) in pairs:
        U = frame_from_reflections(n, REFL[i])
        Up = frame_from_reflections(n, REFL[j])
        atoms, bs = flag_atoms(n, U, Up, S, e, f)
        for a in atoms.values():
            for b in a:
                kd = bidegree(b, n)
                if kd[0] != kd[1]:
                    nonbal += 1
            if n == 4:
                for B in (Bp, Bm):
                    v = mul(B, a, S).get((), F(0))
                    if v != 0:
                        maxB += 1
            vecs.append(coeff_vector(a, blades))
    r = GA.rank_of_vectors(vecs)
    # dimension of self-adjoint even part: bidegree (k,l), k-l = 0 mod 4, k+l even
    from math import comb
    sa = sum(comb(n, k) * comb(n, l) for k in range(n + 1) for l in range(n + 1) if (k - l) % 4 == 0)
    bal = sum(comb(n, k) ** 2 for k in range(n + 1))
    print('n', n, 'flags', len(pairs), 'atoms', len(vecs), 'rank', r, 'self-adjoint even dim', sa, 'balanced dim',
          bal, 'non-balanced coefficients', nonbal, 'nonzero <B atom>_0', maxB)


if __name__ == '__main__':
    n = int(sys.argv[1])
    if n == 3:
        pairs = [(i, j) for i in range(len(REFL3)) for j in range(len(REFL3))]
        run(3, REFL3, pairs)
    else:
        m = int(sys.argv[2])
        pairs = [(i, j) for i in range(m) for j in range(m)]
        run(4, REFL4, pairs)
