"""helpers for the scratch work: Cl(1,3) exact."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
from GA import add, gen, mul, scal, sub

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
BL = GA.all_blades(4)
EVEN = [b for b in BL if len(b) % 2 == 0]
ODD = [b for b in BL if len(b) % 2 == 1]
BIV = [b for b in BL if len(b) == 2]
ONE = GA.sc(1)


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def Q(c):
    return sum(ETA[i] * F(c[i]) ** 2 for i in range(4))


def mdot(a, b):
    return sum(ETA[i] * F(a[i]) * F(b[i]) for i in range(4))


def grade(x, g):
    return {b: c for b, c in x.items() if len(b) == g}


def grades(x):
    return sorted({len(b) for b in x})


def comp(x, blades=BL):
    return [x.get(b, F(0)) for b in blades]


def rank(rows):
    rows = [list(r) for r in rows if any(v != 0 for v in r)]
    return GA.mat_rank(rows) if rows else 0


def kernel_of(fn, dom, cod=BL):
    """kernel of the linear map fn on span of blades dom; returns list of elements."""
    cols = [comp(fn({b: F(1)}), cod) for b in dom]
    M = [[cols[j][i] for j in range(len(dom))] for i in range(len(cod))]
    M = [r for r in M if any(r)]
    if not M:
        return [{b: F(1)} for b in dom]
    out = []
    for v in GA.field_kernel(M):
        out.append({dom[j]: v[j] for j in range(len(dom)) if v[j] != 0})
    return out


def span_rank(els, blades=BL):
    return rank([comp(x, blades) for x in els])


def in_span(x, els):
    return span_rank(els + [x]) == span_rank(els)


def rev(x):
    return GA.reverse(x)
