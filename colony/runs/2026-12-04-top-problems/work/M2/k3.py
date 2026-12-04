from fm import *
KF = "synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields"
KA = "synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy"
KBG = "synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order"
BRST = "synthesis.self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts"
QH = "synthesis.quartet-homotopy-makes-gluon-and-massive-vector-physical-states-positive-at-every-number-of-quanta"
SS = "synthesis.interacting-fields-of-causal-perturbation-theory-keep-the-spin-statistics-connection-at-even-ghost-number"
ASSUMES = f"  assumes:\n  - {KF}@3\n"

def edges(fm, last_use):
    fm = rep(fm, ASSUMES, "")
    return rep(fm, f"  - {last_use}\n  proof:", f"  - {last_use}\n  - {KA}@1\n  proof:")

# ---------------- A: the self-adjoint BRST charge
t = load(BRST); fm, body = split(t)
fm, v = bump(fm, 4)
fm = edges(fm, "synthesis.imported-brst-kugo-ojima-strocchi-and-gribov@1")
fm = add_credit(fm, [(FABLE, "maintainer pass, the assumes edge to the Krein premise repointed to a uses edge of the free-Krein result, the Reading restated, 'nonzero' added to the null momentum", v)])
fm = add_amendment(fm, v, "correction", "the result carried an assumes edge to the Krein premise for a reading that concerns the free field only, where the form, the ghost pair and the charge are forced and constructed, not assumed; and the momentum of clauses (ii) and (iii) was not said to be nonzero, although at zero momentum the rank of the charge drops")
fm = add_note(fm, f"Version 4 -> 5, at Leon's decision of 4 December 2026 (DK, the split of the Krein premise): the assumes edge to {KF}@3 is removed and replaced by a uses edge to {KA}@1, since the reading of clauses (ii) to (v) concerns the free field, for which the Gupta-Bleuler form, the ghost pair and the charge are forced given covariance, the photon's energy and gauge exactness; the Reading, the lay level, the one-liner and the proof's closing paragraph say so, and name the premise only for the interacting charge and loops. 'Nonzero' is added to the null momentum of the setting and of clause (ii) (at zero momentum no dual null vector exists and the rank of the charge drops: synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops (iv)(b)). Clauses (i) to (v), their computations and the check are unchanged; coverage.yaml excuses the new premise as it excused the old one.")
body = rep(body, "Units and signature of the store; $k$ a null vector, $Q(k) = 0$.", "Units and signature of the store; $k$ a nonzero null vector, $Q(k) = 0$, $k \\neq 0$.")
body = rep(body, "\\emph{(Gupta-Bleuler BRST at a null momentum; proved.)}", "\\emph{(Gupta-Bleuler BRST at a nonzero null momentum; proved.)}")
body = rep(body, "and under the premise that gauge fields carry this indefinite form, Premise \\claimref{" + KF + "}, the covariant route works at the free level with positive physical states.",
 "and at the free level the covariant route works with positive physical states and without a premise: for a free field this form, one ghost pair with this pairing and this charge are forced, up to a unique isomorphism, once a covariant description is asked for that gives the stored photon modes their energy and in which the pure-gauge direction is exact for a nilpotent self-adjoint charge (Theorem \\claimref{" + KA + "}(iii), (iv), under its hypotheses (C), (E), (G); the tower modes that carry the ghosts here are a choice of carrier). For interacting fields the existence of the charge and the use of covariant propagators inside loops are Premise \\claimref{" + KF + "}, which this result does not assume.")
body = rep(body, "The free BRST charge at a null momentum, $Q = L^{\\dagger}b + d^{*}L$", "The free BRST charge at a nonzero null momentum, $Q = L^{\\dagger}b + d^{*}L$")
body = rep(body, "The indefinite measure is a premise for the series, not something it derives, and the series' covariant treatment of force fields holds under it.",
 "For force fields that do not interact the indefinite measure is not an extra assumption: a later result shows it is fixed once a description that treats space and time alike is asked for. For interacting force fields the series' covariant treatment still rests on a premise.")
body = rep(body, "the charge at a null $k$ is nilpotent", "the charge at a nonzero null $k$ is nilpotent")
body = rep(body, "under the Krein-form premise this is the series' covariant gauge fixing at the free level; transport-absent.",
 "at the free level this is the covariant gauge-exact description of the stored photon, forced given covariance, the photon's energy and gauge exactness, with no premise; the interacting charge stays within the Krein-form premise; transport-absent.")
write(BRST, join(fm, body))
p = load(BRST, "proof-main.tex")
p = rep(p, "under the premise that gauge fields carry this indefinite form, Premise \\claimref{" + KF + "}, the covariant route works at the free level.",
 "at the free level the covariant route works, and for a free field the form, the ghost pair and the charge used here are forced, up to a unique isomorphism, by covariance, the energy of the stored photon modes and exactness of the pure-gauge direction (Theorem \\claimref{" + KA + "}(iii), (iv)), so no premise enters; the interacting charge and covariant propagators inside loops are Premise \\claimref{" + KF + "}, not assumed here.")
write(BRST, p, "proof-main.tex")
c = load(BRST, "coverage.yaml")
c = rep(c, f'  {KF}: "the premise under which the reading takes the computed Krein-form charge as the series\' gauge fixing; the check constructs the form itself and computes nothing from the premise"',
 f'  {KA}: "cited in the reading: for the free field the form, the ghost pair and the charge computed here are forced given covariance, the photon\'s energy and gauge exactness; the check constructs the form itself and computes nothing from that result"')
write(BRST, c, "coverage.yaml")
print("BRST ->", v)

# ---------------- B: the quartet homotopy
t = load(QH); fm, body = split(t)
fm, v = bump(fm, 4)
fm = edges(fm, "synthesis.imported-brst-kugo-ojima-strocchi-and-gribov@1")
fm = rep(fm, f"  - {BRST}@4\n", f"  - {BRST}@5\n")
fm = add_credit(fm, [(FABLE, "maintainer pass, the assumes edge to the Krein premise repointed to a uses edge of the free-Krein result, the Reading restated, 'nonzero' added to the null momenta", v)])
fm = add_amendment(fm, v, "correction", "the result carried an assumes edge to the Krein premise for clauses (K1), (K2), which for free gluons at nonzero null momenta are forced and constructed, not assumed; and the null momenta of clause (ii) were not said to be nonzero, although at zero momentum no homotopy exists and the physical space is not positive")
fm = add_note(fm, f"Version 4 -> 5, at Leon's decision of 4 December 2026 (DK, the split of the Krein premise): the assumes edge to {KF}@3 is removed and replaced by a uses edge to {KA}@1; the pin of the self-adjoint-charge result moves to @5 (the same change there, clauses unchanged). For gluons at nonzero null momenta the form and the ghost pair of clauses (K1), (K2) are forced given covariance, the photon's energy and gauge exactness, so no premise enters clause (ii). For the massive vectors of clause (iii) the form with a Goldstone mode of norm 1 is the setting stated in that clause; the free-Krein result treats null momenta only and does not show it forced, and the Reading says so. The Reading also cites clause (i) of the ghost-quanta result (for free fields the subsidiary condition alone gives the same space) and 'nonzero' is added to the null momenta of clause (ii) (zero momentum: synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops (iv)(b)). Clauses (i) to (v) and the check are unchanged; coverage.yaml excuses the new premise as it excused the old one.")
body = rep(body, "For each colour and each null momentum $k$, with polarisation modes", "For each colour and each nonzero null momentum $k$, with polarisation modes")
body = rep(body, "for any number of colours and any finite set of null momenta, is the Fock space of the transverse polarisations, positive.", "for any number of colours and any finite set of nonzero null momenta, is the Fock space of the transverse polarisations, positive.")
old = "\\emph{Reading.} Under clauses (K1) and (K2) of the Krein-form premise (KF, \\claimref{" + KF + "}; the one-particle form of (K1) is restated in the store as the trace form of Clifford conjugation, \\claimref{synthesis.clifford-conjugation-is-the-twistor-adjoint-and-its-trace-form-is-the-one-particle-gupta-bleuler-form}, which does not derive the premise), that the polarisation states carry the Gupta-Bleuler form $-u\\cdot w$ and the ghost pair the pairing $\\langle c, \\bar c\\rangle_K = 1$, the free (asymptotic) gluons"
new = "\\emph{Reading.} With the polarisation states carrying the Gupta-Bleuler form $-u\\cdot w$ and the ghost pair the pairing $\\langle c, \\bar c\\rangle_K = 1$ (clauses (K1), (K2) of the free description recorded with the Krein-form premise, \\claimref{" + KF + "}, and no longer premised: for gluons at nonzero null momenta this form, the pair and the charge are forced, up to a unique isomorphism, given covariance, the energy of the stored photon modes and exactness of the pure-gauge direction, Theorem \\claimref{" + KA + "}(iii), (iv), which also proves the homotopy of (ii) again in its own setting; for the massive vectors the form of clause (iii), with a Goldstone mode of norm $1$, is the setting stated there and is not shown to be forced by that theorem, which treats null momenta only; the one-particle form of (K1) is also restated in the store as the trace form of Clifford conjugation, \\claimref{synthesis.clifford-conjugation-is-the-twistor-adjoint-and-its-trace-form-is-the-one-particle-gupta-bleuler-form}), the free (asymptotic) gluons"
body = rep(body, old, new)
body = rep(body, "The interacting statement is not proved: it needs Kugo and Ojima's hypotheses on the asymptotic fields,", "For free fields the cohomological form is one presentation of a space that the subsidiary condition on the polarisations gives without ghosts (Theorem \\claimref{" + KBG + "}(i)). The interacting statement is not proved: it needs Kugo and Ojima's hypotheses on the asymptotic fields, or the existence of the interacting charge that the premise asserts,")
body = rep(body, "showed, under the Krein-form premise, that the free BRST charge at one null momentum has a positive physical space", "showed that the free BRST charge at one nonzero null momentum has a positive physical space")
body = rep(body, "None of these follows from the series' structures, and the Krein form itself remains a premise.", "None of these follows from the series' structures. The form and the ghost pair of the free gluons are forced once a covariant, gauge-exact description is asked for; the interacting charge remains a premise.")
body = rep(body, "It holds for free particles and assumes two parts of the negative-norm bookkeeping the series has adopted as a premise;", "It holds for free particles, for which the negative-norm bookkeeping it uses is not an extra assumption (for the gluons a later result shows the bookkeeping is fixed once a description that treats space and time alike is asked for);")
body = rep(body, "Under clauses (K1) (Gupta-Bleuler form $-u\\cdot w$) and (K2) (ghost pairing $\\langle c, \\bar c\\rangle_K = 1$) of the Krein-form premise, the free BRST charge of the gluons (null $k$)", "With the Gupta-Bleuler form $-u\\cdot w$ and the ghost pairing $\\langle c, \\bar c\\rangle_K = 1$ (forced for free gluons, not premised), the free BRST charge of the gluons (nonzero null $k$)")
write(QH, join(fm, body))
p = load(QH, "proof-main.tex")
i = p.index("Clauses (K1) and (K2) of the Krein-form premise (KF, \\claimref{" + KF + "}) are hypotheses here:")
j = p.index("neither is derived.", i) + len("neither is derived.")
print("QH proof old:", p[i:j])
p = p[:i] + "Clauses (K1) and (K2) of the free description recorded with the Krein-form premise (KF, \\claimref{" + KF + "}) are the setting here: that the polarisation state space carries the Gupta-Bleuler form and the ghost pair the pairing $\\langle c, \\bar c\\rangle_K = 1$. Neither is derived in this proof; for gluons at nonzero null momenta both are forced given covariance, the energy of the stored photon modes and exactness of the pure-gauge direction (Theorem \\claimref{" + KA + "}(iii), (iv)), so they are not premises, and for the massive vectors the form with a Goldstone mode of norm $1$ is the stated setting of (iii)." + p[j:]
write(QH, p, "proof-main.tex")
c = load(QH, "coverage.yaml")
c = rep(c, f'  {KF}: "clauses (K1), (K2) are hypotheses; the check builds the forms they state (Gupta-Bleuler -u.w, ghost pairing 1) directly"',
 f'  {KA}: "cited for the form and the ghost pair of free gluons being forced; the check builds the forms (Gupta-Bleuler -u.w, ghost pairing 1) directly and computes nothing from that result"')
write(QH, c, "coverage.yaml")
print("QH ->", v)

# ---------------- C: interacting spin-statistics
t = load(SS); fm, body = split(t)
fm, v = bump(fm, 4)
fm = edges(fm, "synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products@2")
fm = rep(fm, f"  - {BRST}@4\n", f"  - {BRST}@5\n")
fm = add_credit(fm, [(FABLE, "maintainer pass, the assumes edge to the Krein premise repointed to a uses edge of the free-Krein result (the one use was the free Feynman-gauge form)", v)])
fm = add_amendment(fm, v, "correction", "the result carried an assumes edge to the Krein premise although its one use of the premise is the Gupta-Bleuler form of the free Feynman-gauge potential, which is forced for a covariant one-quantum form that gives the stored photon modes their energy and is no longer premised", "check.py::check_feynman_gauge_potential_is_local_only_in_the_krein_form")
fm = add_note(fm, f"Version 4 -> 5, at Leon's decision of 4 December 2026 (DK, the split of the Krein premise): the assumes edge to {KF}@3 is removed and replaced by a uses edge to {KA}@1; the pin of the self-adjoint-charge result moves to @5. The one use of the premise here was clause (K1), the Gupta-Bleuler form of the free Feynman-gauge potential, as the form in which that potential is a local commuting field; that form is forced for a covariant one-quantum form giving the stored photon modes their energy (clauses (ii), (iii) of the free-Krein result, under its hypotheses (C), (E)). Read before repointing: the statement is conditional on the imported causal construction of the interacting fields and uses neither the interacting BRST charge nor covariant propagators as a premise of its own, so nothing of the narrowed premise is used. The formal level and the proof name the new source; the check's premise call is moved from the premise to the free-Krein result. Statement and computations unchanged.")
body = rep(body, "we assume the Gupta-Bleuler (indefinite) form, clause (K1) of Premise \\claimref{" + KF + "}, in which its polarisation sum is",
 "we take the Gupta-Bleuler (indefinite) form, which is the covariant one-quantum form that gives the stored photon modes their energy, up to a shear along the momentum that changes no field strength (Theorem \\claimref{" + KA + "}(ii), (iii), under its hypotheses (C), (E); it is clause (K1) of the free description recorded with Premise \\claimref{" + KF + "}, not premised since 4 December 2026), in which its polarisation sum is")
write(SS, join(fm, body))
p = load(SS, "proof-main.tex")
old = "so this is a condition of the present result, clause (K1) of Premise \\claimref{" + KF + "}, with the degree computed)"
assert old in p, "SS proof"
p = rep(p, old, "so this form is an input of the present result: clause (K1) of the free description, forced for a covariant one-quantum form that gives the stored photon modes their energy (Theorem \\claimref{" + KA + "}(ii), (iii)) and no longer part of Premise \\claimref{" + KF + "}, with the degree computed)")
write(SS, p, "proof-main.tex")
c = load(SS, "check.py")
c = rep(c, f'    premise("{KF}")  # (K1): the Gupta-Bleuler form of the potential', f'    premise("{KA}")  # the Gupta-Bleuler form of the potential, forced for the free field (its clause (iii))')
write(SS, c, "check.py")
print("SS ->", v)
