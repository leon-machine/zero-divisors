# T2: which states survive additivity + the product rule over rungs, on 2 and 3 modes (real scalars Q).
from common import *

for k in (2, 3):
    sq, e, f = setup(k)
    E, Fs, P, p = copies(k, sq, e, f)
    one = GA.sc(1)
    # copies: squares, commuting, closed under dagger
    ok = True
    for j in range(k):
        ok &= GA.eq(M(E[j], E[j], sq=sq), one) and GA.eq(M(Fs[j], Fs[j], sq=sq), GA.scal(-1, one))
        ok &= GA.anticommutes(E[j], Fs[j], sq)
        ok &= GA.eq(dag(E[j]), E[j]) and GA.eq(dag(Fs[j]), GA.neg(Fs[j])) and GA.eq(dag(P[j]), P[j])
        ok &= GA.eq(P[j], GA.mul(f[j], e[j], sq))
        for i in range(k):
            if i != j:
                for a in (E[i], Fs[i]):
                    for b in (E[j], Fs[j]):
                        ok &= GA.commutes(a, b, sq)
    GA.check(f"k={k}: rung copies are Cl(1,1), dagger-closed, mutually commuting; P_j = p_j", ok)
    # product basis spans the algebra (tensor isomorphism)
    loc = [[one, E[j], P[j], Fs[j]] for j in range(k)]   # sa, sa, sa, anti
    bl = GA.all_blades(2 * k)
    prods = {}
    for idx in product(range(4), repeat=k):
        prods[idx] = M(*[loc[j][idx[j]] for j in range(k)], sq=sq)
    GA.check(f"k={k}: products of local bases span Cl(k,k) (rank {4**k})",
             GA.rank_of_vectors([GA.basis_vector_of(x, bl) for x in prods.values()]) == 4 ** k)
    # self-adjointness of products: sa iff even number of F factors
    GA.check(f"k={k}: a product of local basis elements is self-adjoint iff it has an even number of F factors",
             all(GA.eq(dag(x), x) == (sum(1 for t in idx if t == 3) % 2 == 0) for idx, x in prods.items()))
    # fibre: real sa subspace minus span of products of local observables
    sa_dim = sum(1 for b in bl if GA.eq(dag({b: F(1)}), {b: F(1)}))
    S = [GA.basis_vector_of(x, bl) for idx, x in prods.items() if 3 not in idx]
    fib = sa_dim - GA.rank_of_vectors(S)
    GA.check(f"k={k}: self-adjoint dim {sa_dim}, products of local observables span {len(S)}, fibre dim {fib}",
             (sa_dim, len(S), fib) == ({2: (10, 9, 1), 3: (36, 27, 9)}[k]))

# ---- two modes: product state plus c on F1F2; positivity range
k = 2; sq, e, f = setup(k); E, Fs, P, p = copies(k, sq, e, f); one = GA.sc(1)
def rho2(x1, z1, x2, z2, c):
    r = M(GA.add(one, GA.scal(x1, E[0]), GA.scal(z1, P[0])), GA.add(one, GA.scal(x2, E[1]), GA.scal(z2, P[1])), sq=sq)
    r = GA.add(r, GA.scal(c, M(Fs[0], Fs[1], sq=sq)))
    return GA.scal(F(1, 4), r)
# M_sa holds for every c
def msa(om, Es, Ps, k):
    loc = [[GA.sc(1), Es[j], Ps[j]] for j in range(k)]
    for idx in product(range(3), repeat=k):
        xs = [loc[j][idx[j]] for j in range(k)]
        lhs = om(M(*xs, sq=sq)); rhs = F(1)
        for x in xs: rhs *= om(x)
        if lhs != rhs: return False
    return True
cases = [(F(3,5), F(0), F(0), F(1,2), F(1,3)), (F(0), F(1,2), F(0), F(-1,3), F(1,2)), (F(0), F(0), F(0), F(0), F(1))]
GA.check("k=2: product rule on local observables holds for every value c of omega(F1F2)",
         all(msa(omega_from_rho(rho2(*a), 2, sq), E, P, 2) for a in cases))
# positivity: state iff c^2 <= (1 - x1^2 - z1^2)(1 - x2^2 - z2^2)   (tested at rational boundary and just outside)
res = []
for (x1, z1, x2, z2) in [(F(0), F(0), F(0), F(0)), (F(3,5), F(0), F(0), F(4,5)), (F(0), F(3,5), F(0), F(3,5)), (F(3,5), F(4,5), F(0), F(0)), (F(1,3), F(0), F(0), F(2,3))]:
    bound = (1 - x1**2 - z1**2) * (1 - x2**2 - z2**2)
    for c in [F(0), F(1,10), F(2,5), F(4,5), F(1), F(16,25), F(17,25), F(3,5)]:
        st = is_state(omega_from_rho(rho2(x1, z1, x2, z2, c), 2, sq), 2, sq)
        res.append(st == (c * c <= bound))
GA.check("k=2: the survivor with marginals (x_j, z_j) and value c is a state iff c^2 <= (1-x1^2-z1^2)(1-x2^2-z2^2)", all(res))
# the product rule supplies no sign: a product of a non-positive marginal with a state obeys the rule and is not a state
om = omega_from_rho(rho2(F(2), F(0), F(0), F(1,2), F(0)), 2, sq)
GA.check("k=2: product functional with marginal x1 = 2: linear (so additive), normalised, obeys the product rule, fails (P)",
         msa(om, E, P, 2) and om(GA.sc(1)) == 1 and not is_state(om, 2, sq))
# pure marginals force c = 0, so pure product states are isolated; c=1 with tracial marginals is a state, not a product
om = omega_from_rho(rho2(F(0), F(0), F(0), F(0), F(1)), 2, sq)
GA.check("k=2: c=1 over tracial marginals: a state with omega(F1F2)=1, not the product (which has 0)", is_state(om, 2, sq) and om(M(Fs[0], Fs[1], sq=sq)) == 1)
# F1F2 in mode terms: -F1F2 = e1 f2 (the stored blade K up to sign)
GA.check("k=2: F1 F2 = -e1 f2 (the blade K of the stored local-weights result, K = e1 f2)", GA.eq(M(Fs[0], Fs[1], sq=sq), GA.neg(M(e[0], f[1], sq=sq))))
# is the c-survivor (even marginals) quasi-free? Wick: omega(e1 f1 e2 f2) = Pf of the two-point matrix
def two(om, a, b): return om(M(a, b, sq=sq))
vecs = [e[0], f[0], e[1], f[1]]
def wick_gap(om):
    a, b, c_, d = vecs
    four = om(M(a, b, c_, d, sq=sq))
    pf = two(om, a, b) * two(om, c_, d) - two(om, a, c_) * two(om, b, d) + two(om, a, d) * two(om, b, c_)
    return four - pf
GA.check("k=2: even survivors (x_j = 0) satisfy Wick's rule at four points (quasi-free), for several c",
         all(wick_gap(omega_from_rho(rho2(F(0), z1, F(0), z2, c), 2, sq)) == 0 for (z1, z2, c) in [(F(1,2), F(-1,3), F(1,2)), (F(0), F(0), F(1)), (F(3,5), F(3,5), F(16,25))]))

# ---- three modes: a survivor that is not quasi-free
k = 3; sq, e, f = setup(k); E, Fs, P, p = copies(k, sq, e, f); one = GA.sc(1)
d = F(1)
rho = GA.scal(F(1, 8), GA.add(one, GA.scal(d, M(Fs[0], Fs[1], P[2], sq=sq))))
om3 = omega_from_rho(rho, 3, sq)
GA.check("k=3: tracial state plus d on F1 F2 P3 (d=1) is a state satisfying the product rule on local observables",
         is_state(om3, 3, sq) and msa(om3, E, P, 3))
GA.check("k=3: it is even", all(om3({b: F(1)}) == 0 for b in GA.all_blades(6) if len(b) % 2 == 1))
# two-point functions all vanish, but a six-point (here: four-generator) value does not: not quasi-free
gens = [e[0], f[0], e[1], f[1], e[2], f[2]]
twos = [two(om3, a, b) for i, a in enumerate(gens) for b in gens[i+1:]]
X = M(Fs[0], Fs[1], P[2], sq=sq)
GA.check("k=3: all two-point values of this survivor vanish while omega(F1 F2 P3) = 1 (a four-generator element): not quasi-free",
         all(t == 0 for t in twos) and om3(X) == 1 and len(list(X.keys())[0]) == 4)
print("FAILURES:", GA.FAILURES)
