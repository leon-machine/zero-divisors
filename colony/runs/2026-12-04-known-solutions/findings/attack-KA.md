# attack-KA: gauge fields beyond the free theory, constructive side (cluster K)

Targets: op.qft-non-abelian-gauge-fields, op.qft-loops-and-renormalisation.
Status of this file: routes, choice and kill conditions written BEFORE computing; updated as results land.

## Orientation (direct lookups, 4 December)
- (KF) v4 (synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields) keeps (K3) regulators and the
  interacting part of (K4): existence of a nilpotent Krein-self-adjoint charge to each order commuting with the
  scattering operator, and "amplitudes between physical states are those computed with the covariant propagator on
  internal lines and with ghost loops".
- The store's photon is the Coulomb-gauge one on a positive space (field-theory.elementary-photon-ga (4),
  field-theory.coupled-system-tree-level): covariant form proved only at tree level on conserved currents.
- Stored abelian loop results with an INTERNAL photon line: one-loop QED clauses (3) vertex and (4) self-energy and
  Ward identity; the two-loop vacuum polarisation; the Euclidean self-energy and vertex pair. The one-loop vacuum
  polarisation has no internal photon (the photon line there is a tree line between currents).
- Hypothesis (T) of synthesis.ghost-quanta-are-unnecessary-...-at-second-order (iv): tree rules of scalar matter
  (emission vertex, contact term, cubic self-coupling with coefficient lambda = -1, momentum-independent propagator),
  not stored. The store DOES hold the Lagrangian they come from: the Yang-Mills density with F = grad^A + (g/2) f A^A
  (synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent v3), and the scalar term
  (1/2)<D phi, D phi>, D = d + g rho(A), with the canonical normalisation and the Feynman-type gauge fixing at xi = 1
  (synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge v1 (iii), (v)).
- Existence of the interacting charge is ALREADY imported at abstract level:
  synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products v2, clauses (iii)
  (Ward-preserving T-products in QED, Scharf, Grigore), (iv) (Duetsch-Fredenhagen 1999, QED, local Kugo-Ojima charge,
  positivity stable), (v) (Hollands 2008, Yang-Mills, nilpotent interacting charge). So task (3) is not a new
  import by default: verify at theorem level, pin, and say what the import reaches of (K4) and what it does not.

## Task 1: the abelian covariant-propagator clause as a theorem
Routes
- R1 (the record's own): the Coulomb-gauge and covariant propagators differ by terms along the momentum,
  D_delta(a) = (a.k) c + (a.c) k; prove by the Ward identity that such terms drop. Delivers the clause for the
  stored abelian results. Needs: an exact statement of "drop" for an open charged line, where the terms do NOT
  vanish diagram by diagram (the self-energy and vertex change), only in the on-shell amplitude.
- R2 (from another subject, the LSZ result): show the change is a dressing of the charged field,
  G_2 -> (1+X) G_2 (1+X~), G_3 -> (1+X(p')) G_3 (1+X~(p)) + terms with one pole only, integrand by integrand, so
  the double-pole residue normalised by the two-point residues is unchanged. Covers non-covariant c (Coulomb),
  where Z_2 is frame dependent and "F_1 only" arguments fail.
- R3 (import): pin clause (iii)/(iv) of the extension Fact and declare the abelian clause discharged by import.
  Fails: the import is about the Gupta-Bleuler theory itself, not about its equality with the store's Coulomb-gauge
  theory.
Choice: R1 with R2's formulation for the open line, plus the closed-loop telescoping for the two-loop vacuum
polarisation. All identities are algebraic in Cl(1,3) with S(p) = (p+m)/(Q(p)-m^2): checkable exactly.
Kill conditions (pre-registered)
- K1 (run): a stored abelian loop result uses more than the Ward identity gives. Concretely fires if (a) the
  on-shell change of the vertex is not of dressing form for non-covariant c, or (b) the closed-loop sum is not an
  exact shift difference, or (c) a stored clause states a gauge-dependent number (Z_1, Z_2 separately, a
  non-transverse piece) as physical.
- KA-1: D_C - D_F is not of the form (a.k)c + (a.c)k for a vector c (then the "terms along the momentum" premise
  of the record's item is false as stated).
- KA-2: the link from the store's Coulomb-gauge Hamiltonian to Feynman rules with D_C inside loops is not stored;
  if so the theorem is conditional on that link, named as a hypothesis, and the residue of the clause is that
  hypothesis (expected to fire; it is then reported, not hidden).

## Task 2: the tree rules (T) from the stored couplings
Routes
- R1: read vertices off the action as multilinear forms (Feynman rules by definition). Short, but "tree rules"
  then rest on a convention for vertices and symmetry factors.
- R2 (own): classical Born series. Solve the stored field equations (scalar: D.D phi + m^2 phi = 0; gauge field,
  Feynman-type fixing: box A = j) to second order in g with two plane-wave quanta; the amputated source at the
  outgoing scalar momentum is the tree tensor. No symmetry-factor convention; signs and lambda come out.
- R3 (cross-subject): fix lambda by demanding closure (stored clause (iv): only lambda = -1 closes). That is a
  consistency argument, not a derivation of the rules.
Choice: R2, with R3 as an independent cross-check (the derived lambda must be -1).
Kill conditions
- KA-3: the Born tensor from the stored Lagrangian is not X_b X_a tau_1 + X_a X_b tau_2 - {X_a,X_b} u.w
  - [X_a,X_b] sigma (wrong lambda, wrong contact coefficient, or a different propagator form). Then (T) is not
  what the stored couplings give and clause (iv) of the stored entity needs restating.
- KA-4: the result depends on a normalisation the store does not fix (kappa, the factor 1/2 in the density).

## Task 3: the interacting charge
Verify Duetsch-Fredenhagen 1999 and Hollands 2008 (and the Scharf-school perturbative gauge invariance) on the web;
state what they give of (K4) interacting and what they do not (expected residue: the scattering operator and the
adiabatic limit for massless non-abelian fields; positivity as formal series only).
Kill condition KA-5: the verified theorems are about a different object from (K4)'s charge (an algebraic
derivation on local algebras, not an operator on the store's Krein Fock space commuting with a scattering
operator). Then say which object, and what is left.

## Handover (11:58, continuing agent)
The first KA agent stopped at its usage limit after writing this plan and work/KA/born.py. The plan is sound and was
continued, not restarted. The store draft synthesis.gauge-change-...-closed-loops/check.py turned out to be KB's Fable 5.2
draft (KB's findings, "Attack on KA"); KB moved it to work/KB/gauge_change_draft/ around 12:00 and does NOT file it, and
asks KA to file it crediting Claude Fable 5.2. KA filed it (below), with corrected and extended checks.

## Results (all gates clean: lint 0/0, checkone pass, check4 exit 0 with no W413, validate_draft ok)

### Task 1: the abelian covariant line inside loops
Entity (derived, proved): synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops v1.
Pins only postulate-free premises (one-loop Fact @3, elementary photon @5, coupled system @4, LSZ Fact @1, dim-reg Fact
@3); one-loop and two-loop QED are cited by mention only, so (KF) is NOT in its past cone.
- (i) proved: D_xi - D_1 and D_C - D_1 (the stored photon's Coulomb line: transverse exchange plus instantaneous Coulomb
  term) are both (k.a)(c.b) + (c.a)(k.b), c odd in k; c_xi = (1-xi)k/(2Q(k)^2), c_C = (wn - k/2)/(Q(k)(w^2 - Q(k))).
- (ii) proved: telescoping of insertions in a chain with arbitrary multivector vertices; the Ward-Takahashi identity of
  the integrands holds for ANY photon line, so Z_1 = Z_2 is line independent.
- (iii) proved: dSigma = S^{-1}Y + Y~S^{-1} - 2c, Y = S(p-k)c: mass shift unchanged (odd term), Z_2 changes.
- (iv) proved: on-shell vertex change -(gY(p) + Y~(p')g); covariant dressing gives a multiple of the vertex (F_2 safe),
  a dressing along n does not.
- (v) proved (new; not in the Fable draft): the one-loop three-point function changes by Y(p')G3 + G3 Y~(p) + single-pole
  terms - 2(odd), exactly at fixed k; so double-pole and two-point residues are dressed alike. Needs (IR): KB's A1 is
  right, the on-shell Y diverges logarithmically for a massless photon (proof gives the t^-4 even leading term).
- (vi) proved/computed: closed loop = F(l) - F(l+k); zero under (Sh) (dim reg); sharp cut-off counter-model L^2/(L+D).
- Reading (argued where marked): given (C) [the loop rules of the stored Coulomb-gauge electrodynamics are those with D_C
  on internal lines; Weinberg 1995 sec. 8.5, Bjorken-Drell 1965, from memory], the covariant line inside one-loop QED
  (3), (4) and the two-loop polarisation gives the same mass shift, Z_1 = Z_2, F_2(0) (under (IR)) and two-loop
  polarisation (under (Sh)) as the stored photon's own line. Coulomb case of (c) argued (reduction formula with a
  non-scalar residue, cited from memory).
Kill conditions: K1 (run) did NOT fire for the abelian results with one internal photon line (they state only
line-independent numbers); it FIRES for the non-abelian loop results (cubic-vertex defect, ghost loops; KB's R5) and is
not addressed for more than one internal line. KA-1 did not fire. KA-2 FIRED as expected: (C) is a named hypothesis.

### Task 2: the tree rules (T)
Entity (derived, proved): synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density v1.
Pins two-doublets BRST @1, Yang-Mills BRST @3, ghost-quanta @1 (none carries (KF)).
- Proved for any real module with antisymmetric generators: the Born series of the stored density (1/2)kappa<FF>_0 +
  gauge fixing + (1/2)<D phi, D phi> - (m^2/2)<phi,phi> gives exactly the tensor of the ghost-quanta clause (iv) with
  lambda = -1; independent of xi on shell (P.(k1+k2) = 0; answers KB's A5), of kappa and of the factor 1/2.
- Computed on the stored doublet (su(2) + u(1), hypercharge y): mechanically, with the cubic vertex formed as the
  polarisation of the stored GA term, numbers in span{1, I4}; annihilation and Compton channels; doubled cubic gives
  lambda = -2, no contact term fails, xi and normalisation irrelevant. Independent of born.py (hand-written current, so(3)),
  which agrees.
KA-3, KA-4 did not fire. What stays outside: the quantum reading of the Born source as the tree amplitude (tree graphs
= classical field equations; Boulware-Brown 1968, from memory).

### Task 3: the interacting charge
Import (status imported, no check): synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
v1, Hurth, Ann. Phys. 244 (1995), arXiv:hep-th/9411080. Looked up this session: arXiv abstract, OSTI record (journal,
volume, issue), ar5iv full text (Q, eq. (2.12), Feynman gauge, Dirac fermions, Sec. 7 physical subspace (7.45) and
Theorem 7.2 (7.71), the adiabatic limit not taken). Page range cited from memory. Also confirmed: Duetsch-Fredenhagen
1999 abstract (already imported, clause (iv) of the extension Fact) and Hollands 2008 abstract (clause (v)).
KA-5: PARTLY FIRED. What the verified theorems reach of (K4) interacting:
- Hurth: (K4) with Q_B(g) = Q_0 (the free charge, all higher Q_j = 0): [Q_0, T_n] = divergence at every order, and the
  scattering operator restricted to the physical subspace is unitary up to divergence terms, as formal series; with the
  covariant (Feynman-gauge) propagators and ghost loops; NO regulator fields. Limits: switching function g, adiabatic
  limit not taken (infrared problem for massless fields; so "S commutes with Q" holds only formally, KB's A4); Dirac
  (vector-like) fermions only, no chiral couplings, no scalars.
- Duetsch-Fredenhagen (QED): local algebras, no adiabatic limit; BRST as a derivation implemented by a Kugo-Ojima
  operator; positivity stable. Not an S-matrix statement.
- Hollands (Yang-Mills on gravitational fields): pure Yang-Mills; observables as cohomology of the interacting BRST
  differential; positivity/unitarity not addressed in the abstract.
Residue of (K4) interacting for the SERIES' content: chiral fermions (anomaly cancels per generation, stored), the two
doublets and the 't Hooft gauge, and the adiabatic limit. (Dutsch-Scharf causal electroweak, cited from memory only.)

## Unexpected links
- The Coulomb line's time-time part is the instantaneous Coulomb term of the stored coupled-system result, and its
  spatial part the two time orderings: so the stored tree-level Coulomb-gauge computation already contains the off-shell
  line D_C; only the loop rules (C) are missing.
- lambda = -1 from the density coincides with the unique closing value of the ghost-quanta clause (iv): the BRST
  closure and the Lagrangian are one statement read two ways (a check of both).
- KB's zero-momentum subtraction entity (no regulator field for the one-loop self-energy and vertex) and KA's gauge-
  change entity together leave one-loop QED (3)-(5) resting on (C) and (IR) only, not on (KF).

## Proposed text for the open-problem records
op.qft-non-abelian-gauge-fields, attack item "The abelian covariant propagator inside loops as a theorem": append "Done
4 December 2026 for one internal photon line
(\claimref{synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops}): the covariant and
Coulomb lines differ along the momentum with c odd; the self-energy and three-point function change by a dressing of
the legs, closed loops by a shift; mass shift, Z_1 = Z_2, F_2(0) (with an infrared regulator) and the two-loop
polarisation (in a shift-invariant scheme) are line independent, given the standard Coulomb-gauge loop rules (C), a
named hypothesis. Left: (C) itself, more internal lines, the non-abelian case."
Attack item "The tree rules of scalar matter": append "Done 4 December 2026
(\claimref{synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density}): the Born source of the
stored density is the tensor of the ghost-quanta clause (iv) with lambda = -1, for every gauge parameter on shell; left:
the standard identification of the classical Born source with the quantum tree amplitude."
Attack item "The interacting charge": append "(4 December 2026.) Imported
(\claimref{synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills}, Hurth 1995):
for Yang-Mills with Dirac fermions in the Feynman gauge, the free charge commutes with every time-ordered product up to
divergences and the scattering operator is unitary on the physical subspace up to divergence terms, as formal series
with the switching function kept; so (K4)'s charge exists there with Q_j = 0 for j >= 1, formally. Not reached: chiral
couplings, the two doublets, the adiabatic limit."
op.qft-loops-and-renormalisation, known, last sentence: replace "neither is done" by "the first is done for one internal
photon line given the standard Coulomb-gauge loop rules
(\claimref{synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops}); the causal
construction is imported (clauses (iii) to (v) of the extension Fact, and
\claimref{synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills})."

## What would make the target premise a theorem (the maintainer's change, exactly)
(KF) (K4) interacting part, "covariant propagators inside loops", for the electrodynamics results: (1) add to
synthesis.one-loop-qed-in-the-spacetime-algebra (v6) and to
synthesis.two-loop-qed-in-the-spacetime-algebra-continued-in-dimension-gives-the-second-beta-coefficient (v5) a uses pin
of the gauge-change entity @1 and the sentence "the covariant internal line gives the same stated quantities as the
stored Coulomb line (that result, under its hypothesis (C), and (IR) for F_2(0))"; (2) then the two-loop result needs
nothing from (KF) given (C) (dim reg is (Sh)) and its assumes edge can go if Leon adopts (C) (as an imported Fact or a
named hypothesis); one-loop QED keeps (K3) unless KB's zero-momentum entity is adopted. Nothing changes for the
non-abelian dependants. (K4) "the charge exists and commutes with S": for Yang-Mills with Dirac fermions, cite the Hurth
import as reaching it formally; keep it premised for the series' chiral content with scalars.
Ghost-quanta entity clause (iv): replace Hypothesis (T) by a pin of the tree-tensor entity @1.

## Decisions for Leon
1. Accept the import synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
   (Hurth 1995; verified as above; page range from memory). Recommendation: accept.
2. Accept synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops (proved; credit Claude
   Fable 5.2 for the first draft of the checks and Claude Opus 5.5). Recommendation: accept.
3. Hypothesis (C) (Coulomb-gauge loop rules): adopt as an imported Fact (needs a looked-up source, e.g. Weinberg vol. I
   sec. 8.5; not looked up here) or keep as a named hypothesis. Recommendation: import after lookup; it is textbook.
4. Accept synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density and let the ghost-quanta
   clause (iv) pin it in place of (T). Recommendation: accept.
5. Whether the two-loop electrodynamics result drops its assumes edge to (KF) once (C) is settled. Recommendation: yes.
6. Not imported, cited from memory only: Boulware-Brown 1968 (tree graphs and classical fields), Landau-Khalatnikov-
   Fradkin (gauge dependence to all orders), Duetsch-Scharf causal electroweak theory.
