# Referee RK, run 2026-12-04-known-solutions: gauge fields (lock 0)

Blind: findings/ and work/ not read. Read: colony/BRIEF.md (referee), RUN.md sections Request, Imports, How
results are filed, Language rules, Standards; REFEREE.md section RK; the four entities in full and the formal
statements of every pin. No store edits, no git changes. Scratch in verify/RK/.

Commands run (all exact arithmetic):
- `flock /tmp/gate-0.lock python -m tp.checkone <id> --store store` on the three derived entities: 6/6, 3/3, 8/8 pass.
- `flock /tmp/gate-0.lock python -m tp.lint <id> --store store` on all four: 0 errors, 0 warnings.
- `labcli cone` on each derived entity and on its pins (results below).
- Perturbations: verify/RK/gc_p1.py, gc_p1b.py, gc_p2.py, tt_perturb.py, zm_p1.py, zm_p2.py.
- Own recomputations: verify/RK/rk_recompute.py.
- No orchestrator check4 log for these ids was found (verify/ was empty; /tmp has none naming them); check4 not run by me.

Summary of verdicts
| entity | verdict |
|---|---|
| synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops | SOUND WITH FIXES |
| synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density | SOUND WITH FIXES |
| synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field | OVERSTATED (clauses (iii), (vi) and the cone; core sound) |
| synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills | OVERSTATED |

---

## 1. synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops (v1)

Proof steps. (i) D_xi - D_1 and D_C - D_1 rechecked by hand; c, c_C odd; Coulomb parts correct.
(ii) S(q) - S(q+k) = S(q+k) k S(q) and the telescoping correct. (iii) k S(p-k) = S^{-1}(p)S(p-k) - 1 and the
mirror identity give S^{-1}Y + Y~S^{-1} - 2c; on shell only -2(p+m)c(p+m) survives, odd in k: mass shift
unchanged, correct. (iv), (v): the cross terms cancel as stated; U S(p), S(p')V have single poles. (vi): the
closed-loop telescoping and the counter-model rational identity 2 d/dt(t^2/(t+D)) = t(2t+4D)/(t+D)^2 and the
Pauli-Villars limits rechecked by hand. Pins exist at the cited versions and say what is used (one-loop Fact (ii),
(iv); DR Fact (iv) is shift invariance; LSZ Fact (i) is the constant-Z reduction formula, so the Coulomb reading
(c) correctly says it needs the general form, cited from memory).

Cone: 8 entries, no postulate. Clean.

Check: passes. Perturbations: (P1) c_C with k/2 replaced by k: (ii) fails, also with the literal pin of c_C
removed (gc_p1b.py), so the failure is substantive. (P2) the factor 2 of the odd term in (v) dropped: (v) fails.
Note: checks (iii) to (v) are identities valid for any vector c, so the Coulomb-specific content sits in (ii)
only; that is correct, not a defect.

Own recomputation: on-shell dressing Y(p) = S(p-k)c, c = (1-xi)k/(2Q(k)^2), along k = t v at Q(p) = m^2:
order t^-4 at t -> 0 with a nonzero leading coefficient even in v (two rays). Confirms the stated infrared
logarithm of (v).

Points from the brief.
(1) IR: (IR) is named but abstract. It should be concrete, and one exists that keeps every clause: for the
covariant family a Stueckelberg photon mass lambda, for which the change is still along the momentum with
c = (1-xi)k/(2(Q(k)-lambda^2)(Q(k)-xi lambda^2)), odd, so (ii) to (v) hold verbatim (they hold for any vector c),
and Y is finite at the pole. A photon mass does not exist for the Coulomb line; there continuation in dimension
(d > 4 regulates the t^-4) supplies (IR) and (Sh) at once. Shift-invariant scheme and abelian scope are stated
correctly.

Fixes (exact).
F1. Formal (v), replace "with an infrared regulator for which the integrated $Y$ is finite at $Q(p) = m^{2}$
(Hypothesis (IR))" by "with an infrared regulator that keeps the change along the momentum and makes the
integrated $Y$ finite at $Q(p) = m^{2}$ (Hypothesis (IR); for the covariant family a photon mass $\lambda$ in the
Stueckelberg form, $c = (1 - \xi)k/(2(Q(k) - \lambda^{2})(Q(k) - \xi\lambda^{2}))$; for the Coulomb line
continuation in dimension)".
F2. Overclaim of F_2(0) for the Coulomb line. Reading (c) is argued (general reduction formula, from memory),
yet the Reading's last sentence and the one-liner list F_2(0) among the line-independent quantities without that
label. One-liner: replace "mass shift, $Z_{1} = Z_{2}$, $F_{2}(0)$ (with an infrared regulator) and the two-loop
polarisation (in a shift-invariant scheme) are line independent" by "mass shift, $Z_{1} = Z_{2}$ and the two-loop
polarisation (in a shift-invariant scheme) are line independent, and so is $F_{2}(0)$ (with an infrared regulator;
argued for the Coulomb line)". Same change in the Reading's sentence "gives the same mass shift, ...", and in the
technical level ("the amplitude is unchanged" for the Coulomb gauge: add "(argued)").
F3. Reading (b) "argued from Lorentz covariance": the explicit Feynman-parameter computation that Y integrates to
A + Bp is done in clause (vi) of the zero-momentum entity (below); cite it by mention (not a pin, to avoid
coupling the cones) and relabel (b) computed, or keep "argued".
F4. (iii) "so the wave-function constant $Z_{2}$ changes": what is shown is that the integrand of Z_2 changes;
write "so the integrand of the wave-function constant $Z_{2}$ changes (that the integrated $Z_{2}$ depends on the
line is standard, cited from memory)".
F5. Extraction note: Fact synthesis.imported-one-loop-integrals-and-pauli-villars-regulators@3 (iv) already
imports "on-shell amplitudes between physical external states are independent of xi by the Ward identity"; say
that the covariant-family part restates that import exactly in GA and that the new content is the Coulomb-line
comparison and the closed-loop shift.
Minor: (vi) the sharp cut-off counter-model is the one-loop instance (q contracted into the polarisation), not the
two-loop change itself; say "its one-loop instance".

---

## 2. synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density (v1)

Proof steps rechecked by hand: scalar bilinear form (Q(q) - m^2)<v,z>; emission form
I_4 eps.(q_A - q_B)<v_A, X v_B> from the cross term of (1/2)<D phi, D phi>; contact form -(u.w)<{X_a,X_b}v,z>
(factor: -(1/2) A.A <phi, X X phi>, two colour orders, two scalar assignments); gauge bilinear form -kappa Q(q) at
xi = 1; signs of the Born solution phi_1 = I_4 (2p-k1).u/(2p.k1) X_a v and A_1 = I_4 f V/Q(q); tau_1 from
I_4^2 = -1; P.V = q^2 sigma term by term; the xi independence from P.q = Q(p) - Q(p') = 0; the normalisation
independence. All correct; lambda = -1 follows.

Check: passes. Perturbations (tt_perturb.py): (P1) sign of the cubic vertex flipped: agreement with lambda = -1
fails and with lambda = +1 holds (nine nonzero cases), so the check tracks the coefficient, not just a literal.
(P2) emission vertex made asymmetric (outgoing momentum weighted 2): fails in both stored channels. Control: the
unperturbed model agrees with lambda = -1 in a third channel of my own (p = 3g0, k1 = -2g0 - 2g2,
k2 = (6/5)(1, 3/5, 0, 4/5)), nine nonzero cases.

Own recomputation (independent route, rk_recompute.py, no stored code): the on-shell gauge identity. With w
transverse (w.k2 = 0) and u = k1: M_S(k1, w) = 0 for all lambda and M_A(k1, w) = 0 only at lambda = -1
(values -2, 2, -1 at lambda = 0, -2, -1/2). So lambda = -1 is the gauge-invariant coefficient, consistent with
the Born result.

Point (2) of the brief: the classical-Born-to-quantum-tree identification (Boulware and Brown 1968, from memory) is
labelled "argued, not proved here" in the Reading, technical and extraction note, and the one-liner says "Born
source". Correct, except at the lay level.

Cone: 200 entries with nine postulates (dark-matter.p2-indifference, dark-matter.p3-nearest-dimension-
representatives, scrambling.indifference-structural-premise-series, standard-model.slot-module-hypothesis,
synthesis.continuum-completion-premise, synthesis.premise-minimal-non-commutativity,
synthesis.premise-superposition-over-the-integers, synthesis.premise-the-bit, synthesis.rung-unit-second-free-number),
all through the pin synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge@1 (its cone, 200
entries). None is named. The other two pins have 3-entry cones with no postulate; so does the ghost-quanta result
whose Hypothesis (T) this entity is meant to discharge. The proposed maintainer decision (replace (T) by a pin of
this entity) would therefore put nine unrelated postulates into the ghost-quanta cone.

Fixes (exact).
F1. Drop the pin synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge@1 and cite it by
mention: clause (ii) is proved for any Lie algebra, invariant form and module, and clause (iii) uses only the
bivectors written in the statement. Add to the proof the two-line computation that the quadratic part at xi = 1
is -(1/2)kappa_ab d_mu A^a_nu d^mu A^b_nu up to a total derivative (now quoted from that pin's clause (v)), and
remove the corresponding premise() call from check.py. Alternatively keep the pin and name the nine postulates
and say that the decision on (T) would import them.
F2. Formal: replace "with ... a mass term in place of the potential" by "at the vacuum $v = 0$ with the invariant
potential $V = \tfrac{m^{2}}{2}\langle\phi, \phi\rangle$ (allowed by clause (iii) of that theorem), for which the
't Hooft term vanishes and the gauge fixing is $-\tfrac{1}{2\xi}\kappa_{ab}(\nabla\cdot A^{a})(\nabla\cdot A^{b})$".
F3. Lay: after "This result derives them from the series' own description of the fields" add ", up to the
standard step that identifies the step-by-step classical solution with the quantum rules".
F4 (clarity, U1): in (i) A^c_1 = g I_4 f V/Q(q), I_4 multiplies a vector, so per conventions "Where the unit
stands" it is the coefficient (right unit), not the Clifford product I_4 V (a trivector). Add "($I_{4}$ a
coefficient, the right unit on vectors)" after "the field theory's unit $I_{4}$" in the first sentence of the
formal level.

---

## 3. synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field (v1)

Proof steps rechecked: (i) Ward pair of the subtracted integrands, correct. (ii) Taylor terms, correct.
(iii) UV power counting t^-5, correct; the shift argument for the |l|^-4 vertex terms (O(L^3) x O(L^-4) -> 0)
correct; the three radial primitives rechecked by hand (R_D(0) = 3/2, value D/(u+D) at 0 is 1). (iv) even parts:
sum g^nu (m - l) g_nu = 4m + 2l; (m^2 - Q/2)(-2) = Q - 2m^2; correct. (v) F_2(0): the parameter integral
int dz (1-z) 2z(1-z)/(1-z)^2 = int 2z dz = 1 and e^2/(8 pi^2) = alpha/(2 pi); correct. (vii) B_n =
(n!)^2/(2n+1)!, B_1 = 1/6, B_2/2 = 1/60; f not a polynomial; no local term restores transversality; correct.
(vi): the Feynman parametrisation and the even part x(1-x)Q(p) - Q(l) + m x p are correct (Delta = x^2 Q(p) -
x(Q(p) - m^2), x^2 m^2 on shell).

Check: passes. Perturbations: (P1) sign of the vertex term in sigma_R flipped: the Ward check and the freedom
check fail. Note: the falloff and Taylor checks build their own subtracted integrands (rsigma, rlam) instead of
calling sigma_r, so a defect in sigma_r is caught only by those two; acceptable, but the falloff check would be
stronger if it called the same sigma_r/lam_r. (P2) c = (1-xi)l/(2Q(l)) (one power of Q dropped): the gauge-parameter
check fails.

Own recomputation (rk_recompute.py): order at l = t u -> 0 of the integrands at on-shell p = (5,4,0,0),
p' = (5,0,0,-4), m = 3, along two rays: lambda_R on shell -4; sigma on shell -3; lambda off shell -2.

Defects.
D1 (formal (iii) overstated). It says Sigma_R and Lambda_R "converge absolutely, with no regulator field and no
cut-off" for all external momenta. On the mass shell the vertex integrand is O(t^-4) at zero loop momentum
(computed above), so Lambda_R(p', p) at Q(p) = Q(p') = m^2 diverges logarithmically in four dimensions with a
massless photon (the standard infrared divergence of F_1), and d Sigma_R (Z_2) likewise; this is admitted in the
extraction note and the technical level but not in the formal statement or the one-liner. The proof's radial
pairing ("each convergent, with integral 1/(2D)") is then not integrable on the simplex at z -> 1 for the
non-magnetic part, since Delta = (1-z)^2 m^2 at q = 0. Also, Fact (ii) gives the Wick-rotated integrals for
Delta > 0 only, so momenta with some Delta < 0 are not covered.
True weaker statement for (iii): "Along every ray ... as stated. At external momenta off the mass shell at which
every Feynman-parametrised $\Delta$ is positive (in particular $Q(p), Q(p') < m^{2}$ and $Q(q) \le 0$), after the
Wick rotation $\Sigma_{R}$ and $\Lambda_{R}$ converge absolutely, with no regulator field and no cut-off, and
[Ward identity, Z_1 = Z_2 as stated]. On the mass shell with a massless photon the vertex integrand grows as
$t^{-4}$ at zero loop momentum and $\Lambda_{R}$ has the infrared logarithm of $F_{1}$ (and $\partial\Sigma_{R}$
that of $Z_{2}$); the magnetic part of (v) stays finite." One-liner: after "converge with no regulator field and
no cut-off" insert "off the mass shell (on it the charge form factor keeps its infrared logarithm, $F_{2}$ does
not)".
D2 (formal (vi) and proof (vi)). "the dressing integral is logarithmically divergent in A only" is wrong on the
shell: with Delta = x^2 m^2 the B term has parameter integral int 2(1-x)/(x m) dx and the A term likewise, both
infrared divergent at x -> 0 (the standard xi dependence of the infrared part of Z_2, absent at xi = 3; from
memory). Fix: proof: "the dressing integral is ultraviolet divergent in $A$ only and, on the shell with a massless
photon, infrared divergent in $A$ and $B$; at a fixed infrared regulator that keeps the change along the momentum
(a photon mass $\lambda$ in the Stueckelberg form, $c = (1 - \xi)\ell/(2(Q(\ell) - \lambda^{2})(Q(\ell) -
\xi\lambda^{2}))$) the same computation gives finite $A + Bp$". Formal (vi): insert "at a fixed infrared regulator
of that form" after "after Feynman parametrisation and symmetric integration".
D3 (cone; the brief's "no postulate unless named"). The cone (87 entries) contains five postulates:
synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields (all of it, (K3) included),
synthesis.continuum-completion-premise, synthesis.premise-minimal-non-commutativity,
synthesis.premise-superposition-over-the-integers, synthesis.premise-the-bit, through BOTH pins
(synthesis.one-loop-qed-in-the-spacetime-algebra@5 and the regulator-free vacuum polarisation @5, each assumes the
premise). Only (Cov) is named. So the graph records this entity as resting on (K3), the clause its Consequence
says is not needed. The extraction note admits the one-loop-qed route but not the second pin nor the other four
postulates. Fix (preferred): drop the pin to synthesis.one-loop-qed-in-the-spacetime-algebra (cite by mention) and
compute in check.py the l-free vertex numerator between projectors (b = 2mz(1-z), at rational Feynman parameters)
and the unit-inside identity I_4(k+m)g^nu I_4 = -(k-m)g^nu (the Gordon identity is already re-checked); replace the
regulator-free VP pin by the Epstein-Glaser Fact @2 for the extension statement used in (vii) and re-compute in
the check the joint freedom count used in (iv). Fix (minimal): keep the pins and add to the formal Consequence and
the one-liner "(the arguments here use no Pauli-Villars field; the pinned theorems still carry the premise by their
assumes edges, and the four further postulates listed in the extraction note, until the maintainer restates them)".
D4 (formal (iv), wording). Each subtraction term alone is a divergent integral, so "changes the self-energy by an
element of span{1, p}" holds only formally. Replace "so the subtraction changes the self-energy by an element of
$\mathrm{span}\{1, p\}$ and the vertex by a multiple of $\gamma^{\mu}$" by "so, read under any Lorentz-invariant
regularisation (not used in the Theorem), the subtraction terms lie in $\mathrm{span}\{1, p\}$ and along
$\gamma^{\mu}$".
Point (3) of the brief: (Cov) is in the one-liner ("given the covariant photon line inside the loop"), not the
title; that satisfies the house rule. Ward-Takahashi pair exact: yes. t^-5 falloff: yes. IR at zero loop momentum:
the zero-momentum terms are t^-2 as claimed, but the on-shell full integrand is not (D1). F_2(0) = alpha/(2 pi)
with no regulator: yes.
Overlap: clause (vi) is the covariant-c case of clauses (iv) and Reading (b) of the gauge-change entity; neither
should pin the other (cones), each should cite the other by mention.

---

## 4. synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills (v1)

Sources read in this session: arXiv abstract https://arxiv.org/abs/hep-th/9411080 (WebFetch); full text
https://ar5iv.labs.arxiv.org/html/hep-th/9411080 (WebFetch, all three parts, offsets 0, 100000, 200000); OSTI
https://www.osti.gov/biblio/263124 (Ann. Phys. (N.Y.) 244, no. 2); ACNP index
https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/13653005 (Annals of Physics 244 (2), 1995, pp. 340-425).
(curl to arxiv.org was refused by the proxy.)

Confirmed against the source: SU(N) Yang-Mills in 3+1 dimensions, causal Epstein-Glaser method with free fields
only; Feynman gauge (eq. 2.2); fermions minimally coupled by a vector current (gamma^mu, no gamma_5), real
diagonal mass matrix; no scalars; Q = int d^3x (d_nu A_a^nu <->d_0 u_a), Q^2 = 0, generator of the abelian
(linear) transformations; condition (2.12) [Q, T_n] = i sum_l d_mu^{x_l} T^mu_{n/l}; gauge invariance preserved
in distribution splitting by suitable normalisation (Ch. 6, through the C-number identities of App. B), by
induction; normalisability (Ch. 4, Theorem 4.1, omega <= 4 - b - g_u - g_u~ - d - 3f), "Divergences do not appear
at all"; (7.45) F_perp = {alpha : Q alpha = 0, N alpha = 0}, N the number operator of the unphysical particles
(scalar and longitudinal bosons, ghosts); (7.71b) S_perp(g)^{-1} = S_perp^+(g) + div(g), "a statement about a
formal power series"; the divergence "formally (infrared problem) vanishes in the adiabatic limit", which is not
taken. Page range 340-425 is confirmed (ACNP), so the "cited from memory" flag can be removed.

Overstatements (stronger than the source):
O1. Formal (ii) "at first order this fixes the cubic gauge and ghost couplings". The source takes T_1 of (2.2) as
an input ("the specific coupling of the theory"), notes the ghost term "is needed for the implementation of the
gauge invariance in the first order", and refers the most general first-order gauge-invariant coupling to another
reference; it claims no uniqueness at first order.
O2. Formal (ii) "at second order it generates the quartic gauge and ghost terms"; source_formal "the four-gluon
and four-ghost couplings are generated by it at second order". The source says only the four-gluon term is
generated ("this term is automatically generated in second order by our gauge invariance condition"; Ch. 3(b)
"just the commutator of the usual four-gluon interaction with Q up to a minus sign"); the ghost-containing local
terms there (L_3, L_6) cancel; no four-ghost coupling appears (none exists in the Feynman gauge).
O3. Formal (ii) "normalisable (renormalisable)": the source proves normalisability (Theorem 4.1, the singular-order
bound) and does not use or claim more.
O4 (misquote). Formal (iii) and source_formal state Theorem 7.2 as "P T~_n P = P T_n^+ P, T~_n the products of the
inverse series". In the source, (7.71a) is T~_n^{P_perp} = P_perp T_n^+ P_perp + div, where by (7.69), (7.70)
T~_n^{P_perp}(X) = sum_r (-)^r sum_{P_r} P_perp T_{n1}(X_1) P_perp ... P_perp T_{nr}(X_r) P_perp are the
n-point distributions of (P_perp S(g) P_perp)^{-1}, not P_perp T~_n P_perp. The conclusion (7.71b) is quoted
correctly.
O5 (lay). "probabilities of physical processes add up to one": only up to divergence terms of formal series, with
the switching function kept.

True statement to file (replace formal (ii) and (iii); everything else stands):
"(ii) (Perturbative gauge invariance.) With the first-order coupling $T_{1}$ of the source (the cubic gauge and
ghost terms and the vector-like Dirac coupling, an input; the ghost term is needed for the condition at first
order), at every order $n$ the time-ordered products can be normalised in the distribution splitting so that
$[Q, T_{n}(x_{1}, \ldots, x_{n})] = I_{4}\sum_{l}\partial^{x_{l}}_{\mu}T^{\mu}_{n/l}(x_{1}, \ldots, x_{n})$ for
suitable $T^{\mu}_{n/l}$; at second order the condition generates the four-gluon term and fixes the normalisation
of $T_{2}$. The theory is normalisable in this construction (the singular order of every distribution with $b$
external gauge, $g_{u}$ ghost and $g_{\tilde u}$ antighost operators, $d$ derivatives on them and $f$ fermion
pairs is at most $4 - b - g_{u} - g_{\tilde u} - d - 3f$), with no regulator.
(iii) (Physical unitarity.) Let $F_{\perp}$ be the states $\alpha$ with $Q\alpha = 0$ and no unphysical quanta,
$P_{\perp}$ the projection onto it, $S_{\perp}(g) = P_{\perp}S(g)P_{\perp}$, and $\tilde T_{n}^{P_{\perp}}$ the
$n$-point distributions of $S_{\perp}(g)^{-1}$, the sums over partitions of products
$P_{\perp}T_{n_{1}}P_{\perp}\cdots P_{\perp}T_{n_{r}}P_{\perp}$ with sign $(-1)^{r}$. For every $n$,
$\tilde T_{n}^{P_{\perp}} = P_{\perp}T_{n}^{+}P_{\perp}$ up to divergence terms, so $S_{\perp}(g)^{-1} =
S_{\perp}(g)^{+}$ up to divergence terms, as formal series; the divergence terms vanish formally as $g \to 1$,
which is not taken."
Make the same changes in source_formal ("four-gluon coupling is generated", "T~_n^{P} = P T_n^+ P with T~_n^{P}
the distributions of (P S P)^{-1} (7.69), (7.70)"), the technical level ("normalisability" for "renormalisability")
and the lay level ("add up to one, in the formal sense and before the interaction is switched on everywhere").
Clause (i)'s identification with the store's one-quantum charge is the restatement step and is flagged as such in
the note; acceptable.
Overlap, not duplicate: Fact synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-
products@2 (v) (Hollands 2008) already imports, for Yang-Mills with flat spacetime included, a conserved
interacting BRST current and a nilpotent interacting BRST charge with observables as its cohomology. The note says
Hollands is a statement about observables, which is right, but it should add that the nilpotent interacting charge
of (K4) is already imported there; what Hurth adds is the scattering-operator statement (gauge invariance through
the free charge and physical unitarity, with Dirac fermions).

---

## Cross-entity remarks
- The zero-momentum entity and the gauge-change entity overlap on the covariant-gauge dressing (zm (vi) =
  gc (iv) and Reading (b) for c along l); not contradictory. The gauge-change entity's Reading (b) "argued" is
  computed in zm (vi).
- The zero-momentum entity covers (K3) for one-loop electrodynamics; the gauge-change entity covers the
  covariant line of (K4) for one internal photon, given (C). Taken together, at one loop they reduce the
  premise's use in the abelian results to (C) and the IR regulator, but only after D3 is fixed; as filed, the
  zero-momentum entity's cone still contains the whole premise.
- All three derived entities say transport-absent; correct, and no standard result is presented as new (each
  says "no novelty is claimed").

## For the maintainer's memory (where learned: this review)
- arxiv.org is refused by the proxy for curl; WebFetch of arxiv.org/abs and ar5iv works.
- Hurth (1995), Ann. Phys. 244, 340-425: four-gluon term only is generated at second order; Theorem 7.2 is about
  the inverse of the restricted S-matrix.
