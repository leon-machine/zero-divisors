import sys, os, importlib.util
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
p = os.path.join(LAB, "store/claims/synthesis.storey-helicity-modules-are-simple-and-are-the-tube-point-levels-of-the-free-first-order-curvature/check.py")
spec = importlib.util.spec_from_file_location("c", p); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
for s in c.HELICITIES:
    vals = c.value_basis(s); half = vals[:len(vals)//2]
    for sgn in c.TUBE:
        images = [c.cayley(v, 0, sgn) for v in half]
        for eps in (1, -1):
            res = []
            for (i, j, k) in c.CYCLIC:
                B = c.add(c.m6(c.G6[i], c.G6[j]), c.scal(eps, c.m6(c.G6[k], c.G6[c.EM])))
                res.append([c.fzero(c.rat_lam(B, num, q, pw)) for (num, q, pw) in images])
            print(s, sgn, eps, res)
