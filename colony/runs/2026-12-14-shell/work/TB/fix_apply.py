D = "store/claims/synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol/"
def rep(s, old, new, count=1):
    assert s.count(old) == count, (s.count(old), old[:80])
    return s.replace(old, new)

s = open(D + "entity.md").read()
old_note = s[s.index("  note: >-"):s.index("---\n\n## formal")]
new_note = """  note: >-
    Filed as a scope theorem on the sentence "a massless field needs the hyperbolic plane, a massive one needs
    no ascent, and that is why massless fields are the conformally covariant ones", which was put to the test
    with the proposal to read the mass shell as the zero-divisor locus of the momentum symbol. What is proved:
    the reciprocal on points of the first paper acts on every smooth solution of the free first-order equations
    of the store at zero mass, and the maps K and K+ carry a mass m to -m/Q(x); the grade-preserving form of
    the action exists only in the middle grade, although the momentum symbol and its type are the same in every
    grade and dimension, while the one-sided map K acts on the massless solutions of every grade. Verdict on
    the sentence: a reading; the type of the symbol enters no proof (homogeneity does); the sentence is not
    supported as an explanation and not refuted as a correlation. Bearing on the open problem: clause (iv)
    proves for every smooth solution of the free first-order curvature equation what clause (viii) of the
    stored curvature theorem holds for a constant map. With the translations and the rotors these maps generate
    the inversion part of a conformal action on the solutions; that they compose to a representation is
    standard and not proved here (decision for Leon whether the stored comparison should cite this). An
    isomorphism of modules is not constructed, and nothing here gives the free part states; Premise (TT) is
    not used and is not in the past cone. Postulates in the past cone other than the four foundation
    postulates, all entering through the curvature theorem's pin of the stored first-order theorem, by clauses
    of it that are not used here (the steps taken from the pinned results are definitions and algebraic
    clauses): dark-matter.p1-single-frozen-point, dark-matter.p2-indifference,
    dark-matter.p3-nearest-dimension-representatives, dark-matter.p5-boundary-modes-hold-entropy-not,
    hawking.premise-i-interface-identification, scrambling.indifference-structural-premise-series,
    singularity.q-joint-quasi-freeness-s-wave, singularity.rate-models-kinematic-inputs-l-u,
    standard-model.slot-module-hypothesis, synthesis.common-ceiling-coupling-premise,
    synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields,
    synthesis.premise-boundary-state-regular-at-the-edge, synthesis.premise-window-reading-of-the-atom-ladders.
    Related stored Fact, not a premise: the imported conformal covariance of the massless Dirac and Maxwell
    fields under rescalings of the metric
    (synthesis.imported-conformal-covariance-of-massless-fields-and-local-conformal-flatness); the present
    result is the inversion on flat spacetime, proved in the algebra, and it is not derived from that Fact.
    Literature cited from memory and not used as a premise: the inversion of solutions of the first-order
    equation with the factor x / Q(x)^(n/2) is the Kelvin transform of Clifford analysis (Delanghe, Sommen and
    Soucek 1992; Ryan); the conformal invariance of Maxwell's equations is due to Bateman and Cunningham (1910);
    the weights 2s + 1 are those of the massless free fields of Penrose and Rindler, volume 1. The positive
    clauses (i) to (iv) are that classical inversion restated in the series' algebra. Ledger:
    transport-convenient.
"""
s = s.replace(old_note, new_note)
s = rep(s, "In $\\Cl(1,n-1)$ with $n$ even the same holds with the exponent $n/2$.",
        "In $\\Cl(1,n-1)$ the same holds with the exponent $n/2$, for every $n$ on $Q(x) > 0$ (and on $Q(x) \\neq 0$ for $n$ even).")
s = rep(s, "So the reciprocal acts on the solutions of the stored first-order spinor equation exactly when $m = 0$.",
        "So $K^{+}$ (and $K$ on the ideal) carries solutions of mass $m$ to solutions of mass $m$ exactly when $m = 0$; the statement is about these two maps of weight $2$.")
s = rep(s, "For a constant $F$ this is the Maxwell kernel $xFx/Q(x)^{3}$ of Fact \\claimref{field-theory.imported-standard-field-theory}.",
        "For a constant $F$ this is the Maxwell kernel $xFx/Q(x)^{3}$ of Fact \\claimref{field-theory.imported-standard-field-theory}; the plane waves of the equation at a nonzero null momentum $k$ have amplitudes in the photon's plane $\\{f : kf = 0\\}$ of Proposition \\claimref{field-theory.fock-space-maxwell-modes}(2).")
s = rep(s, "This extends clause (viii) of that theorem, which is the case of a constant $W$, to every solution.",
        "The case of a constant $W$ is clause (viii) of that theorem.")
s = rep(s, "\\item[(v)] \\emph{(The grade-preserving map exists only in the middle grade; the type of the symbol is the same throughout; proved.)}",
        "\\item[(v)] \\emph{(The grade-preserving form exists only in the middle grade, the one-sided form in every grade; the type of the symbol is the same throughout; proved.)}")
old_v_tail = s[s.index("So for bivectors the map of (iii) exists in dimension four only"):s.index("\\end{enumerate}\n\\emph{Reading (argued).}")]
new_v_tail = """So for bivectors the map of (iii) exists in dimension four only, and in $\\Cl(1,3)$ no exponent makes $xAx/Q(x)^{p}$ a solution for a constant vector or trivector $A$. The one-sided field $xA/Q(x)^{n/2}$, the map of (i) on a constant, has zero gradient for every constant multivector $A$ of every grade and every $n$; its values are not of grade $r$. In each of these algebras the equation $\\nabla A = 0$ at a nonzero null momentum $k$ is $kA = 0$, left multiplication by the same null vector, an obstruction of type N in the sense of Definition \\claimref{obj.transport.obstruction-types} with its partner and idempotent, for which Corollary \\claimref{transport.no-fourth-rule} prescribes the same ascent by one hyperbolic plane in every signature. So the type of the symbol is the same for every grade $r$ and every dimension $n$, the one-sided map acts on the massless solutions of every grade, and the grade-preserving form exists for $n = 2r$ alone.
"""
s = s.replace(old_v_tail, new_v_tail)
old_r = s[s.index("\\emph{Reading (argued).}"):s.index("\n\n## technical")]
new_r = """\\emph{Reading (argued).} The sentence tested is: a massless field needs the hyperbolic plane, a massive one needs no ascent, and that is why massless fields are the conformally covariant ones. \\emph{What holds.} The map that the first paper makes total, the reciprocal on points, acts on the solutions of the stored free first-order equations of helicity $\\tfrac12$, $1$ and $2$, and the maps $K^{+}$ and $K$ stop carrying solutions to solutions when a mass is present: by (ii) they turn the mass $m$ into $-m/Q(x)$, the factor $1/Q(x)$ being the factor by which the reciprocal rescales lengths. On fields the maps are defined off the null cone of the position $x$; the map of points is total on the quadric of $\\Cl(2,4)$ by Theorem \\claimref{transport.totality}. In that sense the inversion of a massless field is defined everywhere only on the completion, and the completion in question is that of positions. \\emph{What the type does and does not do.} So the sentence is a reading. The type of the symbol enters no proof here: the covariance of (i) to (iv) comes from the homogeneity of the vector derivative and of the reciprocal, and by (v) the type does not fix the grade-preserving form of the action, which exists in the middle grade only. The sentence is therefore not supported as an explanation; it is not refuted as a correlation, since every massless first-order equation here is carried by $K$. None of (i) to (iv) uses a reciprocal of the momentum or the completion of the space of momenta. The link between the null momentum and the reciprocal of positions is homogeneity (the factor $x/Q(x)^{2}$ of $K$ is, up to a constant, the Fourier transform of the reciprocal of the momentum; standard, cited from memory, not used). \\emph{Limits.} The results are for smooth fields on flat spacetime off the null cone of the origin; distributions on the cone, the action on the stored module of the attachment, the composition of these maps with translations and rotors into a representation, and any Hermitian form are not treated. Clause (ii) concerns the maps $K^{+}$ and $K$ of weight $2$ only. Nothing here gives a free field states."""
s = s.replace(old_r, new_r)
s = rep(s, "For bivector fields the two-sided map $xF(x^{-1})x/Q(x)^{3}$ carries every solution of the free Maxwell equation to a solution, and for fields of free curvatures the map $xW(x^{-1})(xBx)x/Q(x)^{5}$ carries every solution of the free first-order curvature equation to a solution. The stored results held these for constant fields only. The exponents are $2s + 1$.",
        "For bivector fields the two-sided map $xF(x^{-1})x/Q(x)^{3}$ carries every solution of the free Maxwell equation to a solution, and for fields of free curvatures the map $xW(x^{-1})(xBx)x/Q(x)^{5}$ carries every solution of the free first-order curvature equation to a solution. For constant fields these are the stored kernels. The exponents are $2s + 1$. These positive statements are the classical inversion restated in the series' algebra (the Kelvin transform of Clifford analysis and the Bateman-Cunningham inversion of Maxwell's equations; cited from memory).")
s = rep(s, "This map is an involution, and the vector derivative of $K\\psi$ is $-1/Q(x)$ times $K$ applied to the vector derivative of $\\psi$. So solutions of the massless first-order equation go to solutions. A mass does not survive: a solution of the stored Dirac equation of mass $m$ goes to a solution of the same equation with $m$ replaced by $-m/Q(x)$, which is no solution of mass $m$ unless the field vanishes.",
        "This map is an involution, and the vector derivative of $K\\psi$ is $-1/Q(x)$ times $K$ applied to the vector derivative of $\\psi$. So solutions of the massless first-order equation go to solutions, whatever the grades of their values. A mass does not survive this map: a solution of the stored Dirac equation of mass $m$ goes to a solution of the same equation with $m$ replaced by $-m/Q(x)$, which is no solution of mass $m$ unless the field vanishes. This is a statement about $K$ and $K^{+}$, the maps of weight $2$.")
s = rep(s, "Yet the momentum symbol of all these equations is the same null vector, of the same type, with the same rule. The type of the symbol therefore does not decide whether a field is conformally covariant.",
        "Yet the momentum symbol of all these equations is the same null vector, of the same type, with the same rule. The type of the symbol therefore does not decide the grade-preserving form of the action; the one-sided map $K$ acts on the massless solutions of every grade, changing the grade.")
s = rep(s, "What survives of the sentence: the reciprocal of positions acts on the free fields exactly at zero mass, and that reciprocal is total only on the completion. What fails: the step from the type of the momentum symbol to covariance.",
        "The sentence under test is a reading. The reciprocal of positions acts on the massless free fields, $K$ and $K^{+}$ do not preserve a mass, and that reciprocal is total only on the completion. The type of the momentum symbol enters none of the proofs, which rest on the homogeneity of the vector derivative and of the reciprocal. So the sentence is not supported as an explanation, and it is not refuted as a correlation: every massless first-order equation here is carried by $K$.")
s = rep(s, "Ledger: transport-convenient. The map is the first paper's reciprocal and its domain is completed by the stored totality theorem; the statements themselves are the classical inversion covariance of massless fields and are reachable by standard physics.",
        "Ledger: transport-convenient. The map is the first paper's reciprocal and its domain is completed by the stored totality theorem; the statements themselves are the classical inversion covariance of massless fields (the Kelvin transform of Clifford analysis and the Bateman-Cunningham inversion of Maxwell's equations; cited from memory) and are reachable by standard physics.")
s = rep(s, "A proposal under test said that massless waves have this symmetry because of the kind of zero divisor their momentum is. That explanation does not hold up. The same kind of zero divisor appears for other waves, in other numbers of dimensions, that do not have the symmetry in this form. What decides the matter is the mass and the kind of field, not the class of the momentum.",
        "A proposal under test said that massless waves have this symmetry because of the kind of zero divisor their momentum is. That explanation is not supported: the kind of zero divisor is used nowhere in the proofs, which rest on how lengths rescale under the operation. It is not contradicted as a pattern either, since every massless wave considered here has the symmetry in its basic form. What the kind of zero divisor does not settle is the form of the symmetry that keeps the type of field unchanged: light has it in four dimensions and would not in five, although the momentum is the same kind of zero divisor in both.")
s = rep(s, "every solution of the free first-order curvature equation (stored before for constants only; exponents $2s + 1$); but $xAx/Q^{p}$ on grade $r$ in dimension $n$ works only for $n = 2r$, $p = r + 1$, while the null momentum symbol has the same type N and the same rule in every grade and dimension: the reciprocal of positions acts exactly at zero mass, and the type of the momentum symbol does not decide conformal covariance (transport-convenient; standard physics in the series' algebra).",
        "every solution of the free first-order curvature equation (the constant cases are the stored kernels; exponents $2s + 1$); $xAx/Q^{p}$ on grade $r$ in dimension $n$ works only for $n = 2r$, $p = r + 1$, while $xA/Q^{n/2}$ works in every grade and the null momentum symbol has the same type N and the same rule in every grade and dimension: the reciprocal of positions acts on the massless fields, $K$ and $K^{+}$ preserve a mass only when it is zero, and the type of the momentum symbol does not decide the grade-preserving form of the inversion and enters no proof (the sentence that the type explains conformal covariance is a reading: not supported as an explanation, not refuted as a correlation; transport-convenient; the classical inversion, Kelvin and Bateman-Cunningham from memory, in the series' algebra).")

p = open(D + "proof-main.tex").read()
p = rep(p, "In dimension $n$ the same computation with $\\nabla(x\\,Q^{-n/2}) = 0$ gives the exponent $n/2$.",
        "In dimension $n$ the same computation with $\\nabla(x\\,Q^{-n/2}) = n\\,Q^{-n/2} - n\\,x\\,x\\,Q^{-n/2-1} = 0$ gives the exponent $n/2$, on $Q > 0$ for every $n$ (real powers) and on $Q \\neq 0$ for $n$ even.")
p = rep(p, "If $\\phi = K^{+}\\psi$ also solved the equation of mass $m$,", "The statement is about $K^{+}$ and $K$, the maps of weight $2$; no other map is considered. If $\\phi = K^{+}\\psi$ also solved the equation of mass $m$,")
p = rep(p, "For constant $F$ the field is the kernel listed in Fact \\claimref{field-theory.imported-standard-field-theory}.",
        "For constant $F$ the field is the kernel listed in Fact \\claimref{field-theory.imported-standard-field-theory}. A plane wave $f\\cos(k \\cdot x)$ or $f\\sin(k \\cdot x)$ solves the equation exactly when $kf = 0$, the photon's plane of Proposition \\claimref{field-theory.fock-space-maxwell-modes}(2) at a nonzero null $k$; the polynomial solutions $(p \\cdot x)^{d}f$ with $pf = 0$ on which the check tests (iii) are built on that plane.")
old_tail = p[p.index("Last, in $\\Cl(1,3)$: $k\\,a\\,k = 2(k \\cdot a)k$"):p.index("\\emph{The Reading.}")]
new_tail = """The one-sided field: for a constant multivector $A$ of any grade, $\\nabla(xA\\,Q^{-n/2}) = \\bigl[\\nabla(x\\,Q^{-n/2})\\bigr]A = 0$ by (i), in every dimension; $xA$ has parts of grades $r - 1$ and $r + 1$, so the map does not preserve the grade.

"""
p = p.replace(old_tail, new_tail)
old_read = p[p.index("\\emph{The Reading.}"):]
new_read = """\\emph{The Reading.} The statements about what holds are (i) to (iv) with Theorem \\claimref{transport.totality}. The statement about the type is read off the proofs: (i) uses $\\nabla(x\\,Q^{-2}) = 0$ and the chain rule for $x^{-1}$, which are statements of homogeneity; (ii) to (iv) use (i), the commutation of right multiplications and the identity $\\sum_{a} e^{a}M_{s}e_{a} = (-1)^{s}(n - 2s)M_{s}$ of the Preliminaries; none uses that the symbol is a zero divisor or of which type. By (v) the type is the same in every grade and dimension while the grade-preserving form exists in the middle grade only, so the type does not fix that form; and by (i) and the one-sided field of (v) the map $K$ carries the massless solutions of every grade. Hence: not supported as an explanation, not refuted as a correlation. That the factor of $K$ is the Fourier transform of the reciprocal of the momentum is standard and is not used. The classical sources (the Kelvin transform of Clifford analysis; Bateman and Cunningham for Maxwell's equations) are cited from memory in the extraction note as prior art.
"""
p = p.replace(old_read, new_read)

c = open(D + "check.py").read()
c = rep(c, """(v)   the grade-preserving inversion x A x / Q^p of a constant r-vector in Cl(1,n-1) has zero gradient only
      for n = 2r, p = r + 1; the null symbol has a hyperbolic partner in every one of these algebras; in
      Cl(1,3) the two-sided annihilator of a null k has pure grades 1, 2, 3 of dimensions 1, 2, 1.
""", """(v)   the grade-preserving inversion x A x / Q^p of a constant r-vector in Cl(1,n-1) has zero gradient only
      for n = 2r, p = r + 1; the one-sided x A / Q^p has zero gradient for every grade exactly at p = n/2;
      the null symbol has a hyperbolic partner in every one of these algebras.
""")
old_v = c[c.index("def check_grade_preserving_inversion_holds_only_in_the_middle_grade_with_one_type_of_symbol():"):c.index('if __name__ == "__main__":')]
new_v = '''def check_grade_preserving_inversion_holds_only_in_the_middle_grade_with_one_type_of_symbol():
    premise("transport.no-fourth-rule")
    found = []
    one_sided = []
    formula = True
    type_n = True
    for n in SCAN_DIMS:
        S = GA.sig(1, n - 1)
        x = fx(n)
        for r in range(1, n):
            blades = [b for b in GA.all_blades(n) if len(b) == r]
            for p in SCAN_P:
                if all(not inverted_numerator_gradient(fmul(fmul(x, fconst({b: ONE}, n), S), x, S), p, S, n)
                       for b in blades):
                    found.append((n, r, p))
            # the closed form at one exponent and two points
            b0 = blades[0]
            A = {b0: ONE}
            num = inverted_numerator_gradient(fmul(fmul(x, fconst(A, n), S), x, S), F(1), S, n)
            for x0 in SCAN_POINTS:
                xv = vec(x0[:n])
                xa = mul(xv, A, S)
                dot, wed = grade(xa, r - 1), grade(xa, r + 1)
                rhs = scal((-1) ** (r - 1) * qval(x0[:n], S),
                           sub(scal(2 * n - 2 * r + 2 - 2, dot), scal(2 * r + 2 - 2, wed)))
                formula = formula and GA.eq(feval(num, x0[:n]), rhs)
        # the one-sided field x A / Q^p on every basis blade of every grade 0 <= r <= n: exponents that pass
        every = [{b: ONE} for b in GA.all_blades(n)]
        passing = [p for p in SCAN_P
                   if all(not inverted_numerator_gradient(fmul(x, fconst(A, n), S), p, S, n) for A in every)]
        mixes_grades = all(len({len(b) for b in mul(vec(SCAN_POINTS[0][:n]), {bl: ONE}, S)}) == 2
                           for bl in GA.all_blades(n) if 0 < len(bl) < n)
        one_sided.append((n, passing, mixes_grades))
        # the null symbol k = e_0 + e_1 with its partner and idempotent
        k = add(gen(0), gen(1))
        wv = scal(F(1, 4), sub(gen(0), gen(1)))
        idem = mul(wv, k, S)
        type_n = type_n and not mul(k, k, S) and not mul(wv, wv, S) \\
            and GA.eq(add(mul(k, wv, S), mul(wv, k, S)), GA.sc(1)) and GA.eq(mul(idem, idem, S), idem) \\
            and not mul(k, sub(GA.sc(1), idem), S)
    ok = found == [(4, 2, F(3)), (6, 3, F(4))] and formula and type_n \\
        and one_sided == [(3, [F(3, 2)], True), (4, [F(2)], True), (5, [F(5, 2)], True), (6, [F(3)], True)]
    GA.check("x A x / Q^p of a constant r-vector, 0 < r < n, in Cl(1,n-1), n = 3 to 6, p = 0, 1/2, ..., 8: zero "
             "gradient exactly for (n, r, p) = (4, 2, 3), (6, 3, 4); the closed form; the one-sided x A / Q^p has "
             "zero gradient on every blade of every grade exactly for p = n/2 and mixes two grades; the null symbol "
             "has a partner and its idempotent in each algebra", ok)
    return ok


'''
c = c.replace(old_v, new_v)

y = open(D + "coverage.yaml").read()
y = rep(y, "    - '(v) the null vector e_0 + e_1 has a null partner and an annihilating idempotent in each of the four algebras; k Cl(1,3) k has dimension 4, by grade 0, 1, 2, 1, 0'",
        "    - '(v) the one-sided x A / Q^p on every basis blade of every grade: zero gradient exactly at p = 3/2, 2, 5/2, 3 for n = 3, 4, 5, 6, with values of two grades'\n    - '(v) the null vector e_0 + e_1 has a null partner and an annihilating idempotent in each of the four algebras'")

open(D + "entity.md", "w").write(s)
open(D + "proof-main.tex", "w").write(p)
open(D + "check.py", "w").write(c)
open(D + "coverage.yaml", "w").write(y)
print("applied")
