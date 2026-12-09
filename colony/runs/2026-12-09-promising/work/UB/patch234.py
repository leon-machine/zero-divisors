import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from patchlib import *
UNIT = (" (the unit of the abstract carrier; where the carrier's modes are the flux-trace restriction of a Dirac field of mass $m_{0} > 0$, as in (d) below, the carrier's unit is the restriction of that field's unit, right multiplication by $I\\sigma_{3} = \\gamma_{2}\\gamma_{1}$ on the even-form field (conventions, the massive Dirac field in the even form): it acts on the classes modulo the kernel of the null tangent and commutes with the translations along the generators, with the boost and with every left multiplication, gauge invariance of $\\omega$ is meant for it, and $I_{4}$ in the kernels below is read as it. On those classes left multiplication by $I_{4}$ is minus the right unit on one chirality half and plus it on the other, so a state is gauge-invariant for both readings exactly when its symbol commutes with the chirality $\\Gamma$, that is, does not correlate the two halves (\\claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(v)); at $m_{0} = 0$ either unit may be chosen as the carrier's, for $m_{0} > 0$ only the right unit)")
# ---- patch 2: the eternal-hole theorem
i='synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge'
d=start(i)
import shutil, os
if os.path.exists(d+'/__pycache__'): shutil.rmtree(d+'/__pycache__')
rep(d+'/entity.md', "the unit $I_{4}$, and the boost", "the unit $I_{4}$"+UNIT+", and the boost")
rep(d+'/proof-main.tex', "The theorem assembles stored results; each step names the clause it uses.",
 "The theorem assembles stored results; each step names the clause it uses.\n\n\\emph{The unit.} Clauses (i) to (iv) use of the carrier's unit only that it has square $-1$ and commutes with the translations, with the boost $\\beta_{t}$ and with the operators on $K$ that occur; the null vacuum is the ground state of the translations, a property of the state that names no unit, and its kernel has the stated form $\\tfrac{c}{2\\pi}(u - v + c\\,0)^{-1}\\otimes\\id_{K}$ for every such unit $c$, the field being read as linear for $c$. For the abstract carrier the unit is $I_{4}$. Under (E2d) with $m_{0} > 0$ the unit is the restriction of the Dirac field's unit, right multiplication by $I\\sigma_{3}$ on the even-form field: it preserves the kernel of the null tangent (a left multiplication), so it acts on the classes, and it commutes with every left multiplication, hence with the fibre maps of the rotation gauge and of the Killing flow. On the classes left multiplication by $I_{4}$ equals $-\\Gamma$ times it, $\\Gamma\\psi = I_{4}\\psi I\\sigma_{3}$ the chirality, so it is minus the right unit on the half $\\Gamma = +1$ and plus it on the half $\\Gamma = -1$ (each of real dimension two for one transverse label; checked). A state of the massive field invariant under the phases of the right unit restricts to a state invariant under them; it is invariant under the phases of left $I_{4}$ only if it does not correlate the two halves, which the mass permits (the class of a solution at rest with spin transverse to the generator has both parts, and its line over the right unit is not stable under left $I_{4}$; checked), though the flat vacuum's restriction does not correlate them. With the right unit every step below is unchanged.")
rep(d+'/check.py', "def check_surface_gravity_and_killing_period():",
'''def check_carrier_unit_of_a_massive_field_is_the_right_unit():
    """On the classes modulo the kernel of the null tangent, right multiplication by I sigma_3 acts, commutes with
    left multiplications, and left I_4 is minus it on one chirality half and plus it on the other."""
    sq = GA.sig(1, 3)
    g = [gen(i) for i in range(4)]

    def prod(*xs):
        r = xs[0]
        for x in xs[1:]:
            r = mul(r, x, sq)
        return r

    one = sc(1)
    I4 = prod(g[0], g[1], g[2], g[3])
    unit = prod(g[2], g[1])                                  # I sigma_3
    even = [one, I4] + [prod(g[a], g[b]) for a in range(4) for b in range(a + 1, 4)]
    lam = scal(F(1, 2), sub(one, prod(g[3], g[0])))          # projector along the generator k = g0 + g3
    kvec = add(g[0], g[3])
    ok = GA.eq(prod(unit, unit), sc(-1)) and GA.eq(prod(lam, lam), lam)
    # the kernel of the null tangent is the range of 1 - lam: k (1 - lam) = 0, and k lam x = k x
    ok = ok and GA.is_zero(prod(kvec, sub(one, lam)))

    def gam(x):
        return prod(I4, x, unit)

    rng = [prod(lam, e) for e in even]
    keys = sorted(set().union(*[set(x.keys()) for x in rng + [gam(x) for x in rng]]))

    def rank(vs):
        return GA.mat_rank([[F(v.get(k, 0)) for k in keys] for v in vs])

    plus = [scal(F(1, 2), add(x, gam(x))) for x in rng]
    minus = [scal(F(1, 2), sub(x, gam(x))) for x in rng]
    ok = ok and rank(rng) == 4 and rank(plus) == 2 and rank(minus) == 2
    for x in rng:
        # the right unit stays in the range of lam (acts on classes) and commutes with left multiplications
        ok = ok and GA.eq(prod(lam, prod(x, unit)), prod(x, unit))
        ok = ok and GA.eq(prod(prod(g[1], g[0]), prod(x, unit)), prod(prod(g[1], g[0], x), unit))
    for x in plus:
        ok = ok and GA.eq(prod(I4, x), GA.neg(prod(x, unit)))
    for x in minus:
        ok = ok and GA.eq(prod(I4, x), prod(x, unit))
    # a solution at rest with spin transverse to the generator: psi0 = 1 + I sigma_2 commutes with g0
    psi0 = add(one, prod(I4, g[2], g[0]))
    ok = ok and GA.commutes(psi0, g[0], sq)
    cl = prod(lam, psi0)
    line = [cl, prod(cl, unit)]
    ok = ok and rank(line) == 2 and rank(line + [prod(I4, cl), prod(I4, cl, unit)]) == 4
    # spin along the generator: one chirality, and there the two units give the same line
    cl1 = prod(lam, one)
    ok = ok and rank([cl1, prod(cl1, unit), prod(I4, cl1)]) == 2
    GA.check("carrier unit of a massive field: right I sigma_3 on classes; left I_4 is -+ it on the two halves", ok)
    return ok


def check_surface_gravity_and_killing_period():''')
rep(d+'/entity.md', "checked_by:\n", "checked_by:\n- kind: check\n  ref: check.py::check_carrier_unit_of_a_massive_field_is_the_right_unit\n")
v=bump(d, 'restatement of the carrier unit under hypothesis (d) with a massive field: the restriction of right multiplication by I sigma_3, not left I_4; a check added; no clause changed',
 'restatement',
 'the carrier was given the unit I_4 while hypothesis (d) feeds it the flux-trace restriction of a gauge-invariant quasi-free Hadamard state of the Dirac field of any mass; for m_0 > 0 the field unit is right multiplication by I sigma_3 and left I_4 is minus it on one chirality half of the classes and plus it on the other, so gauge invariance for I_4 is not what the restricted state has',
 'check.py::check_carrier_unit_of_a_massive_field_is_the_right_unit',
 'unit_audit_2026_12_09',
 'Version 1 -> 2 (op.massive-dirac-unit-audit, kind (a)). One parenthesis in the formal statement and one paragraph at the head of the proof say which unit the carrier has when its modes are the restriction of a massive Dirac field (hypothesis (d)): the restriction of right multiplication by I sigma_3. Clauses (i) to (iv) use only a unit of square -1 commuting with the translations, the boost and the operators on K, so every clause and number is unchanged.')
print(i, v)
# ---- patch 3: premise (H_E), a postulate: drafted for Leon's decision only
i='synthesis.premise-boundary-state-regular-at-the-edge'
d=start(i)
rep(d+'/entity.md', "the unit $I_{4}$, the boost", "the unit $I_{4}$"+UNIT.replace('as in (d) below','as in the clauses that name the Dirac field')+", the boost")
v=bump(d, 'drafted restatement of the carrier unit where the carrier is the restriction of a massive Dirac field (right multiplication by I sigma_3); what the premise asserts is unchanged',
 'restatement',
 'the carrier is given the unit I_4 while clauses (2) and (d) take its state from a gauge-invariant quasi-free Hadamard state of the Dirac field, of any mass; for m_0 > 0 that field\'s unit is right multiplication by I sigma_3 (conventions, decision of 4 December 2026)',
 'synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge: check.py::check_carrier_unit_of_a_massive_field_is_the_right_unit (as patched in this run)',
 'unit_audit_2026_12_09',
 'Version 3 -> 4, DRAFT for Leon\'s decision (a premise is restated only by him): one parenthesis naming the carrier\'s unit when the carrier is the restriction of a massive Dirac field. What the premise asserts is unchanged.')
print(i, v)
# ---- patch 4: imported colour-angle Fact
i='synthesis.imported-physical-colour-angle-and-its-shift-under-quark-rephasing'
d=start(i)
rep(d+'/entity.md', "which turns the two chiral halves of every quark field by the opposite phases $e^{\\pm I_{4}\\alpha/2}$, is not a symmetry",
 "which turns the two chiral halves of every quark field by opposite phases of the field's complex unit through $\\alpha/2$ (the source writes $e^{\\pm i\\alpha/2}$; for a massive quark field in the even form the unit is right multiplication by $I\\sigma_{3}$, and the rotation is the single map $\\psi \\mapsto \\psi e^{I_{4}\\alpha/2}$, up to the convention for the sign of $\\alpha$, which moves the phase of the mass term; opposite phases of left $I_{4}$ on the two halves would be the charge rotation, a symmetry), is not a symmetry")
v=bump(d, 'restatement of the axial rotation of clause (ii) with the unit of the massive quark field (right I sigma_3; equivalently one I_4 rotation of the even-form field); the imported statements are unchanged',
 'restatement',
 'clause (ii) wrote the axial rotation as opposite phases e^{+-I_4 alpha/2} on the two chiral halves; on the even-form massive field, with I_4 the pseudoscalar, opposite I_4 phases on the two halves are one phase of the right unit I sigma_3, the charge rotation, which is a symmetry; the axial rotation is opposite phases of the right unit, equal to one I_4 phase on the whole field',
 'synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share: check.py::check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it',
 'unit_audit_2026_12_09',
 'Version 1 -> 2 (op.massive-dirac-unit-audit, kind (a)). Clause (ii): the phases of the axial rotation are those of the quark field\'s unit, written out for the even form. The mass matrix entries, Arg Det M and the factor e^{I_4 alpha Q_5} on vacuum states keep span{1, I_4}: they are numbers of mass matrices and of state vectors, and the phase of a mass term in the even form is an I_4 phase. No imported statement changed.')
print(i, v)
