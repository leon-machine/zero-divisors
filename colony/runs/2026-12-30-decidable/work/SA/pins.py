from fractions import Fraction as F
from itertools import product
W = (F(9, 25), F(16, 25), F(25, 169), F(64, 289))
def y(s): return sum(F(b, 2 ** (k + 1)) for k, b in enumerate(s))
st = list(product((0, 1), repeat=4))
print([len({s for s in st if y(s) < p} ^ {s for s in st if y(s[2:] + s[:2]) < p}) for p in W])
for t in (F(1, 2), F(1, 3), F(1, 5)):
    print(t, [sum(t ** sum(s) * (1 - t) ** (4 - sum(s)) for s in st if y(s) < p) for p in W])
    print([abs(sum(t ** sum(s) * (1 - t) ** (4 - sum(s)) for s in st if y(s) < p) - p) > F(1,16) for p in W])
# two-rung weights in Omega_t of the set {00, 01}: (1 - t1)
