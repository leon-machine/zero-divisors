import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from patchlib import *
i='synthesis.massive-dirac-instantaneous-vacuum-and-non-smooth-descents-are-not-hadamard'
d=start(i)
rep(d+'/entity.md', "in the Pauli algebra with unit its pseudoscalar $I = \\sigma_{1}\\sigma_{2}\\sigma_{3}$ ($I_{4}$ read in the even subalgebra); for a pure state",
 "in the Pauli algebra with unit its pseudoscalar $I = \\sigma_{1}\\sigma_{2}\\sigma_{3}$. That unit is the complex unit of the Dirac field: for the field in the even form, $\\nabla\\chi\\,I\\sigma_{3} = M\\chi\\gamma_{0}$, it is right multiplication by $I\\sigma_{3} = \\gamma_{2}\\gamma_{1}$, which commutes with the mass part and the momentum part of the mode operator; left multiplication by $I_{4}$ anticommutes with the mass part, so it is the sector's unit only at $M = 0$ (conventions, the massive Dirac field in the even form). The sector algebra is the algebra of operators on one momentum and helicity sector, with $\\sigma_{3}$ the mass part and $\\sigma_{1}$ the momentum part; its vectors are not those of space. For a pure state")
rep(d+'/proof-main.tex', "so the unit $I$, the restriction of $I_{4}$ to the even subalgebra, is the unit of the mode equation.",
 "so the unit of the mode equation is the central unit $I$ of the sector algebra. \\emph{Which unit of the field this is.} For the rescaled field in the even form, $\\nabla\\chi\\,I\\sigma_{3} = M\\chi\\gamma_{0}$, a plane wave $\\chi = \\phi(\\eta)e^{-I\\sigma_{3}\\vec k\\cdot\\vec x}$ obeys $\\phi' = (MA_{0} + B_{k})\\phi$ with $A_{0}\\phi = \\gamma_{0}\\phi\\gamma_{0}(I\\sigma_{3})^{-1}$ and $B_{k}\\phi = \\gamma_{0}\\kappa\\phi(I\\sigma_{3})^{-1}$, $\\kappa = k_{i}\\gamma_{i}$. Right multiplication by $I\\sigma_{3} = \\gamma_{2}\\gamma_{1}$ commutes with $A_{0}$ and $B_{k}$. The maps $\\phi \\mapsto A_{0}(\\phi)I\\sigma_{3} = \\gamma_{0}\\phi\\gamma_{0}$ and $\\phi \\mapsto B_{k}(\\phi)I\\sigma_{3} = \\gamma_{0}\\kappa\\phi$ square to $1$ and to $k^{2}$, anticommute, and commute with the right unit, and their product composed with the inverse of the right unit completes a Pauli triple: over the right unit each momentum is two copies of the two-level system, with $\\sigma_{3}$ the mass part and $k\\sigma_{1}$ the momentum part, and $I$ is right multiplication by $I\\sigma_{3}$. Left multiplication by $I_{4}$ commutes with $B_{k}$ and anticommutes with $A_{0}$ (it reverses the sign of the mass), so it commutes with the mode operator only at $M = 0$, and the triple built with it in place of the right unit is not a Pauli triple (its third member commutes with the mass part). The script checks these statements in $\\Cl(1,3)$ on the eight even blades at two samples of $(\\vec k, M)$. Versions up to 5 called $I$ the restriction of $I_{4}$ to the even subalgebra; that holds at $M = 0$ only. Nothing below uses more of $I$ than that it is central in the sector algebra with square $-1$, so every clause stands as stated.")
# check: add a function
rep(d+'/check.py', "def check_adiabatic_series_solves_the_bloch_equation():",
'''def check_sector_unit_is_the_right_unit_of_the_even_form():
    """The unit of the two-level system is right multiplication by I sigma_3 = g2 g1 on the even-form field;
    left multiplication by I_4 anticommutes with the mass part of the mode operator."""
    sq = GA.sig(1, 3)
    g = [GA.gen(i) for i in range(4)]

    def prod(*xs):
        r = xs[0]
        for x in xs[1:]:
            r = GA.mul(r, x, sq)
        return r

    one = GA.sc(1)
    I4 = prod(g[0], g[1], g[2], g[3])
    unit = prod(g[2], g[1])                      # I sigma_3
    ok = GA.eq(unit, prod(I4, g[3], g[0])) and GA.eq(prod(unit, unit), GA.sc(-1))
    unit_inv = GA.neg(unit)
    even = [one, I4] + [prod(g[a], g[b]) for a in range(4) for b in range(a + 1, 4)]
    ok = ok and len(even) == 8
    for kv, Mv in (((Fr(1), Fr(2), Fr(-3)), Fr(5)), ((Fr(2, 3), Fr(0), Fr(1)), Fr(-7, 2))):
        kap = GA.add(*[GA.scal(kv[a], g[a + 1]) for a in range(3)])
        k2 = sum(c * c for c in kv)

        def A0(x):
            return prod(g[0], x, g[0], unit_inv)

        def Bk(x):
            return prod(g[0], kap, x, unit_inv)

        def G(x):
            return GA.add(GA.scal(Mv, A0(x)), Bk(x))

        def H3(x):
            return prod(A0(x), unit)

        def H1(x):
            return prod(Bk(x), unit)

        def H2(x):
            return prod(H3(H1(x)), unit_inv)

        def H2_left(x):
            return GA.neg(prod(I4, H3(H1(x))))

        for x in even:
            ok = ok and GA.eq(G(G(x)), GA.scal(-(k2 + Mv * Mv), x))
            # the right unit commutes with both parts of the mode operator
            ok = ok and GA.eq(A0(prod(x, unit)), prod(A0(x), unit)) and GA.eq(Bk(prod(x, unit)), prod(Bk(x), unit))
            # left I_4 anticommutes with the mass part and commutes with the momentum part
            ok = ok and GA.eq(A0(prod(I4, x)), GA.neg(prod(I4, A0(x)))) and GA.eq(Bk(prod(I4, x)), prod(I4, Bk(x)))
            # Pauli triple over the right unit: s3 the mass part, k s1 the momentum part
            ok = ok and GA.eq(H3(H3(x)), x) and GA.eq(H1(H1(x)), GA.scal(k2, x))
            ok = ok and GA.eq(H3(H1(x)), GA.neg(H1(H3(x))))
            ok = ok and GA.eq(H2(H2(x)), GA.scal(k2, x))
            ok = ok and GA.eq(H2(H3(x)), GA.neg(H3(H2(x)))) and GA.eq(H2(H1(x)), GA.neg(H1(H2(x))))
            # with left I_4 in place of the unit the third member commutes with the mass part: no triple
            ok = ok and GA.eq(H2_left(H3(x)), H3(H2_left(x)))
        # so left I_4 does not commute with the mode operator when M is not zero
        ok = ok and any(not GA.eq(G(prod(I4, x)), prod(I4, G(x))) for x in even)
        # and it does at M = 0
        ok = ok and all(GA.eq(Bk(prod(I4, x)), prod(I4, Bk(x))) for x in even)
    GA.check("sector unit is right multiplication by I sigma_3; left I_4 anticommutes with the mass part", ok)
    return ok


def check_adiabatic_series_solves_the_bloch_equation():''')
rep(d+'/entity.md', "- kind: check\n  ref: check.py::check_adiabatic_series_solves_the_bloch_equation\n",
 "- kind: check\n  ref: check.py::check_sector_unit_is_the_right_unit_of_the_even_form\n- kind: check\n  ref: check.py::check_adiabatic_series_solves_the_bloch_equation\n")
rep(d+'/coverage.yaml', "  check_adiabatic_series_solves_the_bloch_equation:\n",
 "  check_sector_unit_is_the_right_unit_of_the_even_form:\n    kind: complete\n    clauses: [\"setting: the unit of the two-level system is right multiplication by I sigma_3 on the even-form field; left I_4 anticommutes with the mass part and commutes with the mode operator only at M = 0\"]\n    omits: \"checked on the eight even blades (complete by linearity) at two rational samples of (k, M); the split of each momentum into two helicity copies is not computed\"\n  check_adiabatic_series_solves_the_bloch_equation:\n")
v=bump(d, 'restatement of the unit of the two-level mode equation: right multiplication by I sigma_3 on the even-form field, left I_4 only at M = 0; a check of it added; no clause, number or verdict changed',
 'restatement',
 'versions up to 5 called the unit I of the mode equation the restriction of I_4 to the even subalgebra; for M not zero left (equally right, on even values) multiplication by I_4 anticommutes with the mass part of the mode operator and is not its complex unit (conventions, the massive Dirac field in the even form, decision of 4 December 2026); the unit is right multiplication by I sigma_3',
 'check.py::check_sector_unit_is_the_right_unit_of_the_even_form',
 'unit_audit_2026_12_09',
 'Version 5 -> 6 (op.massive-dirac-unit-audit, kind (a)). The unit I of the two-level system I u\' = Hu is named as the field\'s complex unit, right multiplication by I sigma_3 on the even-form field; the phrase "I_4 read in the even subalgebra" (formal) and "the restriction of I_4 to the even subalgebra" (proof, Setting) are replaced, with the mode operator of the even form and the Pauli triple over the right unit written out in the proof and checked in Cl(1,3). The Bunch-Davies clause (iv) is a scalar mode equation and keeps I_4 on its numbers. Every clause, number and verdict is unchanged: the clauses use only that I is central in the sector algebra with square -1.')
print('version',v)
