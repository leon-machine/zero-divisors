import sys, os, importlib.util, time
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
from fractions import Fraction as F
p = os.path.join(LAB, "store/claims/synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point/check.py")
spec = importlib.util.spec_from_file_location("d2", p); d2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d2)
t0 = time.time()
for s in (2,):
    vals = d2.value_basis(s)
    pairs = [(a, b) for a in range(4) for b in range(a, 4)]
    gens = [(a, b, v) for (a, b) in pairs for v in vals]
    img = [d2.K(d2.bar(d2.FRAME[a]), d2.K(d2.bar(d2.FRAME[b]), v)) for (a, b, v) in gens]
    print("images", len(img), round(time.time() - t0, 1))
    # G[(a,b,v),(j)] = (1/16) Re h0(v, P_b P_a img_j)
    gram = []
    for (a, b, v) in gens:
        row = []
        for j in range(len(gens)):
            y = d2.P(d2.FRAME[b], d2.P(d2.FRAME[a], img[j]))
            row.append(d2.scalar_part(GA.scal(F(1, 16), d2.h0(v, y))))
        gram.append(row)
    print("gram", round(time.time() - t0, 1))
    print("symmetric", all(gram[i][j] == gram[j][i] for i in range(len(gens)) for j in range(len(gens))))
    print("signature", GA.congruence_signature(gram), round(time.time() - t0, 1))
    exps = d2.monomials(2)
    print("rank of images", GA.rank_of_vectors([d2.flat(x, exps) for x in img]), round(time.time() - t0, 1))
