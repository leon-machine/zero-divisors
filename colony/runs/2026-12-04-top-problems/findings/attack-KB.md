# attack-KB: the Krein-form premise (KF), adversarial side

Target: synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields (version 3, postulate).
Status of this file: written before computing; updated as results land.

## Orientation (direct lookups, 4 December)
- (KF) has four clauses: (K1) Gupta-Bleuler one-quantum form -u.w; (K2) ghost pair on a tower floor with the
  exchanging involution; (K3) Pauli-Villars fields as negative-norm states; (K4) nilpotent self-adjoint Q_B,
  positive ghost-number-zero cohomology.
- Already stored and proved: a self-adjoint nilpotent charge vanishes on a positive space; the free charge at a
  null momentum is nilpotent and Krein-self-adjoint (self-adjoint-brst... (i), (ii)); free positivity at EVERY
  number of quanta for gluons (any colours, any finite set of null momenta) and Feynman-'t Hooft massive vectors
  by a contracting homotopy (quartet-homotopy... (i)-(iii)); the one-quantum form is the trace form of Clifford
  conjugation (restatement). Strocchi is an imported Fact (imported-brst-kugo-ojima-strocchi-and-gribov (iii)).
- Stated as NOT treated in the store: "forms with a part along k"; the interacting charge; Gribov.
- A dependant uses (K1) to FIX the gauge parameter at one in a gauge-dependent quantity (the induced
  Einstein-Hilbert coefficient B, weight alpha - 5 per vector under the heat-kernel cut-off; Leon's decision of
  9/10 November recorded in op.curvature-coupling-across-subjects). This is the place where "gauge choice or
  forced" matters most.

## Routes
R1 (the problem's own; clause-by-clause split). Classify the one-quantum forms at momentum k invariant under the
   stabiliser of k (covariance), prove the one-quantum Strocchi statement (positive semi-definite => the form of
   the field strength vanishes), show the part along k is a gauge choice (same charge, same homotopy, same
   cohomology, same physical form), show the sign and the ghost statistics are forced.
   Delivers: (K1) = forced part + one free parameter that is pure gauge. Needs: the stored homotopy lemma.
   Fails if: more invariant forms exist, or the part along k changes the physical space.
R2 (from another subject). The store's Coulomb-gauge photon on a positive space (field-theory.elementary-photon-ga,
   fock-space-maxwell-modes) as a counter-model to NECESSITY of (KF): same amplitudes on conserved currents with no
   Krein form; and the locality result (anticommuting scalar local only with weight -1) for ghost statistics.
   Delivers: (KF) is needed only for the covariant local potential, not for the physics. Fails if the loop-level
   equivalence needs an input not stored (it does for the non-abelian case: the Faddeev-Popov determinant).
R3 (own). Interacting positivity as rigidity: in a Krein space graded by ghost number the physical space has
   signature (p - r, q - r), r = rank of Q into ghost number zero; so positivity is the rank condition r = q, it is
   open in the coupling, and for a formal deformation Q(g) = Q_0 + gQ_1 + ... (nilpotent, self-adjoint) the
   cohomology is H(Q_0)[[g]] with the positive form to leading order, because H(Q_0) sits in ghost number zero only.
   Delivers: the interacting half of (K4) reduces to EXISTENCE of the nilpotent self-adjoint charge. Counter-model
   where the rank drops. Fails if the stored homotopy does not give vanishing cohomology off ghost number zero.

## Choice
R1 as the main entity (it answers "gauge choice versus forced" with proofs and closes the store's stated gap
"forms with a part along k"), R3 as the second (it answers "positivity at the order used" and turns K1 into a
rank condition with a counter-model). R2 is argued in this file only (the store already holds its pieces).

## Kill conditions (pre-registered, before computing)
K1 (run): positivity of the physical subspace fails, or needs an input the store does not have.
KB-a: the stabiliser-invariant forms at a null k are more than span{g, k (x) k} (symmetric), or an invariant
      antisymmetric (Hermitian-imaginary) form exists; or a positive semi-definite invariant form with nonzero
      field-strength form exists. Then "forced" is false as stated.
KB-b: the part along k changes the cohomology or its form (then alpha = 1 in (K1) is content, not a choice).
KB-c: a commuting ghost pair admits a nilpotent second-quantised charge with the same one-quantum data.
KB-d: an exact first-order deformation Q_1 (self-adjoint, ghost number +1, anticommuting with Q_0) sends a physical
      state outside im Q_0, or shifts the physical Gram matrix to a non-positive one at first order.
KB-e: a regime the store uses where the quartet theorem's hypothesis fails (zero momentum, where no dual null
      vector exists).

## Midpoint (read attack-KA.md before either side had results, and again after KA filed)
KA registered the same forcing route (invariant forms, one-quantum Strocchi, shear, ghost pair) and the formal
deformation statement. Division agreed through the two files: KA files the forcing and the isometry with the stored
photon Fock space; KB files ghost statistics and necessity, and the deformation statement with its counter-models.
My R1 was therefore dropped as an entity (KA's entity has it); its adversarial content went into the attack below.

## Results

### Entity 1 (filed): synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order
Status proved; uses nothing (the stored homotopy is proved again so that (KF) is not in the past cone).
Gates: tp.lint 0 errors 0 warnings; tp.checkone 4 of 4; tp.mutants all four functions "ok"; check4 0 errors, pass.
- PROVED (i): on the polarisation quanta alone the kernel of the subsidiary operator L is S(k-perp), the Krein form
  on it is positive semi-definite with radical |k> S(k-perp), and the quotient is isometric to the cohomology of the
  free charge at every number of quanta, any momenta and colours. So for free fields (K2) and the cohomological form
  of (K4) are a presentation, not forced.
- PROVED (ii): the second-quantised charge is nilpotent exactly when the ghost quanta are odd (given commuting
  polarisation quanta); with even ghost quanta Q^2(u cb) = -2(k.u) c k. Kill condition KB-c did not fire.
- PROVED (iii): one quantum at each of two null momenta: closed means M(k1,w) = -al k2.w and M(u,k2) = be k1.u; then
  <Psi,Psi> = M.M + 2 al be = sum over the transverse plane, >= 0.
- PROVED for explicit tensors, which are the tree tensors under a named hypothesis (T) (standard tree rules of scalar
  matter; not stored): the part of the two-gluon emission tensor along the commutator of the generators has
  M(k1,w) = -(P.k2/q^2) k2.w, so it leaves the subsidiary subspace and is closed only with ghost components
  +-(P.k2/q^2); the sum over all polarisations overcounts the physical norm by (P.k2)^2/(2 (k1.k2)^2); any other
  coefficient of the cubic self-coupling cannot be closed. COMPUTED instance: 11/50, 354409/992250, 645898/2480625.
  The run's K1 (positivity fails) did not fire in this channel at this order.
- ARGUED: the ghost components are the Faddeev-Popov ghost-pair amplitudes (form of the vertex from memory); the
  stored one-loop gauge coefficient uses the pair through the count 4 - 2.

### Entity 2 (filed): synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops
Status proved; uses nothing. Gates: tp.lint 0 errors 0 warnings; tp.checkone 3 of 3; tp.mutants all three "ok";
check4 0 errors, pass.
- PROVED (i): signature of the physical space is (p - r, q - r), r the rank of Q into ghost number zero; positive
  iff r = q.
- PROVED (ii): a polynomial family positive at one coupling is positive off a finite set; at the exceptions exactly
  q - r(g) negative directions.
- PROVED (iii): formal deformations Q(g) of a charge with cohomology only at ghost number zero: H(Q(g)) =
  H(Q_0)[[g]], no torsion, form = free form + O(g), positive in the formal sense. The free gluon charges satisfy the
  hypothesis (homotopy proved inside). KA holds an independent derivation of the same statement in attack-KA.md; the
  two agree. KB-d did not fire: all 106 first-order deformations on the 36-word sector lift (exhaustive, exact).
- COMPUTED (iv): counter-models. (a) ghost matrix [[1,g],[g,1]]: nilpotent, self-adjoint for all g, positive at
  g = 0, negative-norm physical states exactly at g = +-1 (signatures (5,1) and (16,6)). (b) zero momentum: Q = 0,
  the whole indefinite space is physical. KB-e FIRED in this sense: the stored quartet theorem needs k != 0 (it uses
  a dual null vector) and its statement says "null momentum" without "nonzero".
- ARGUED: the degenerate ghost matrix as a finite model of the Gribov horizon.

### Answers to the four questions RUN.md puts to KB
1. Gauge choice versus forced.
   - (K1): forced up to isomorphism given covariance of the one-quantum form and positivity on one physical
     polarisation (KA's entity; I recomputed its lemma by an independent route: stabiliser of dimension 3, exactly
     two invariant bilinear forms, both symmetric, also for a timelike momentum; work/KB/s4.py). The part along k is
     a choice with no effect on the physical space. NOT forced: that the description is covariant at all. The
     store's own Coulomb-gauge photon is a positive-space description with the same physical modes, so (KF) is a
     premise about the DESCRIPTION used in loops, not about the states of nature (argued; consistent with Strocchi,
     which needs locality and covariance of the potential).
   - The gauge parameter. beta (the part along k) is not the parameter alpha of the Nakanishi-Lautrup family: for
     alpha != 1 the state space is not a Fock space over a one-quantum form (dipole), which neither entity treats.
     So "clause (K1) fixes the gauge parameter at one" (the decision recorded in op.curvature-coupling-across-
     subjects) is a convention inside (KF): nothing in the physical space selects it. The induced Einstein-Hilbert
     weight alpha - 5 of the stored heat-kernel result is then a gauge-dependent number, and by the premise's own
     refutation condition (b) it is not a physical amplitude; the gauge-invariant reading of that result (its clause
     (iii), weight -4 with no parameter) is the one that does not rest on the choice. ARGUED from stored statements;
     no new computation.
   - (K2): a presentation for free fields (entity 1 (i)); forced from second order in a non-abelian coupling
     (entity 1 (iv)); number and pairing forced once a cohomological description is asked for (KA).
   - (K3): a scheme. The store already extends the one-loop vacuum polarisation with no regulator; regulator fields
     never occur in physical states. Not addressed by either entity. ARGUED.
   - (K4): free part proved in store; interacting part reduces, in perturbation theory, to existence of the
     nilpotent self-adjoint charge (entity 2 (iii)).
2. Positivity for the non-abelian free field at the order the store uses: holds. Order g^0 is the stored quartet
   theorem (any colours). The store's one-loop dependants use the free fluctuation charge; the first place the
   non-abelian structure enters the physical space is the two-quantum vector at order g^2, where entity 1 (iv) finds
   it closed with norm equal to the transverse sum. K1 does not fire. What is needed and not in the store: the
   interacting charge itself (existence, renormalised nilpotency) and the tree rules of scalar matter (hypothesis T).
3. Ghost statistics: odd parity is forced by nilpotency on the Fock space (entity 1 (ii)); the store's locality
   result (anticommuting scalar local only with weight -1) is the matching statement on the locality side and was
   not re-derived.
4. What the dependants of (KF) actually use (from the premise's list; KA's table agrees):
   - only the free form and charge (now forced or proved): the self-adjoint charge at a null momentum; the quartet
     homotopy; the free two-point function in the causal spin-statistics result.
   - the ghost count 4 - 2 inside a one-loop determinant: one-loop running coefficients; quartic running (gauge
     terms); slot-module coefficients (gauge parts); the Krein quartet of the induced coefficient (plus a regulator
     statement and, in its heat-kernel clause, the choice alpha = 1).
   - the covariant photon propagator on internal lines, abelian: one-loop electrodynamics, two-loop vacuum
     polarisation, self-energy and vertex extensions, the charge-renormalisation sentence. For these (KF) could be
     replaced by a THEOREM not in the store: the covariant propagator differs from the Coulomb-gauge one by terms
     along the momentum, which drop on conserved currents by the Ward identity at every order. Not proved in this
     run; listed below.
   - (K3): one-loop electrodynamics (self-energy, vertex) only.

### Attack on KA's construction (read before filing and after KA filed)
- Lemma (ii) (invariant forms a plane, all symmetric): confirmed by my own computation, including non-symmetric
  forms and the timelike case.
- Uniqueness of the ghost pair (iv): re-derived by hand (if Q_1 g_2 is not along k then Q_1 V is all of G and
  Q_1 = 0 on G, contradiction; the dual of cbar must lie on the null line of c). Sound.
- What the hypotheses hide. (G) assumes a cohomological description, odd modes and minimality; my entity 1 (i)
  shows (G) is not forced for free fields, and KA's text now says so. (C) assumes a Fock space over a one-quantum
  form on the cone, which excludes the alpha != 1 gauges; KA's text says so. (E) identifies the norm with the
  energy form; only its sign is needed.
- Scope: zero momentum excluded (said). No flaw found. Residual caution for the referee: "forced" in KA's title is
  "forced given a covariant cohomological Fock description"; it is a statement about descriptions.

## Kill conditions
K1 (run): not fired for free fields at nonzero momenta nor in the second-order channel computed. "Needs an input the
store does not have": yes for the interacting theory (existence of the charge), stated as the residual premise.
KB-a not fired (confirmed KA's count). KB-b not fired (KA's shear). KB-c not fired. KB-d not fired. KB-e fired (zero
momentum; a scope correction to two stored statements).

## Unexpected links
- Cluster S: ghost parity from nilpotency (here) is the algebraic twin of the stored locality statement that an
  anticommuting scalar is local only with weight -1; together they say the ghost's "wrong" statistics and the
  indefinite form come as a pair.
- Rank drop and the Gribov horizon; and the stored lattice statement that the BRST partition function vanishes.
- Zero momentum here and the zero-frequency signed count -1 on the closed spatial section in the stored
  Krein-quartet result: the same missing quartet.
- op.curvature-coupling-across-subjects: its "gauge parameter one by (K1)" is a convention (see 1 above).

## Proposed text for the open-problem record
op.qft-non-abelian-gauge-fields, known, append: "(4 December 2026.) Ghosts: for free gauge fields the subsidiary
condition on the polarisations alone gives the same positive physical space as the cohomology, so the ghost pair is a
presentation there; the second-quantised charge is nilpotent only with anticommuting ghost quanta; at second order in
a non-abelian coupling the two-quantum vector of a scalar line leaves the subsidiary subspace by (P.k2/q^2) and is
closed only with ghost-pair components of that size, its norm then being the transverse sum
(\claimref{synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order}).
Positivity: the physical space has signature (p - r, q - r), r the rank of the charge into ghost number zero; for any
nilpotent self-adjoint formal deformation of the free charge it stays positive in the sense of formal series, so the
interacting item is the existence of that charge; a degenerate ghost matrix and zero momentum are exact models with
negative-norm physical states
(\claimref{synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops})."
Attack item 1 reworded: "The interacting charge: existence of a nilpotent Krein-self-adjoint charge to each order
(renormalisation, Slavnov-Taylor identities, absence of anomaly) and its commuting with the scattering operator;
positivity then follows formally from the free result." New attack item: "The abelian covariant propagator inside
loops as a theorem: Coulomb-gauge and covariant propagators differ by terms along the momentum, which drop by the
Ward identity; this would remove (KF) from the electrodynamics results." New attack item: "Tree rules of scalar
matter in the spacetime algebra (hypothesis (T) of the ghost result)."

## What would make the target premise a theorem (the maintainer's change, exactly)
(KF) cannot become one theorem; it splits.
- (K1), (K2), free (K4): theorems given KA's (C), (E), (G) (KA's entity) and, for the free physical space, with no
  ghost at all (entity 1 (i)). Change: restate (KF) so that these three are cited as proved for free fields, and
  move the assumes edges of the three "free" dependants from (KF) to those results (or drop them).
- Interacting (K4): replace "the form is positive definite there" for the interacting charge by the single
  hypothesis "a nilpotent Krein-self-adjoint charge exists as a formal series with the stored free part and commutes
  with the scattering operator"; positivity is then entity 2 (iii). This is a weakening of the premise, not a proof
  of it.
- (K3): keep as a scheme clause or retire when the self-energy and vertex are extended without regulator (already an
  attack item of op.qft-loops-and-renormalisation).
- The words "nonzero null momentum" in the two stored free results.

## Decisions for Leon
1. Accept the split of (KF) above (recommend yes): free clauses cited as proved, the interacting clause restated as
   existence of the charge.
2. The gauge parameter in statements about the induced coefficient B: "alpha = 1 by (K1)" is a convention within the
   premise, not a consequence of positivity or covariance (recommend: keep alpha = 1 as a stated convention, and
   mark the gauge-invariant reading, weight -4, as the one that does not depend on it; the alpha-dependent zeros stay
   inadmissible for that reason, not because (K1) forces alpha).
3. Whether hypothesis (T) (tree rules of scalar matter) is to be stored as a result so entity 1 (iv) can pin it
   (recommend yes, a short derivation entity; not created here).
4. "Nonzero" added to "null momentum" in synthesis.quartet-homotopy-... (ii) and synthesis.self-adjoint-brst-...
   (ii), (iii) (recommend yes; wording only).
5. Whether my two entities should pin the stored quartet result instead of proving its homotopy again (I kept (KF)
   out of the past cone; KA did the same). If the quartet result's assumes edge to (KF) is dropped after KA's
   entity is accepted, a pin is cleaner.
6. Literature cited from memory in the two entities (Gupta, Bleuler, Feynman, DeWitt, Faddeev-Popov, Witt,
   Duetsch-Fredenhagen 1999): import as references or leave as prior-art notes. attack-KA.md says a key
   DutschFredenhagen1999 already exists in store/references.yaml; I found no such key there (grep, 4 December), so
   the paper is not a stored reference and is named in my entity 2 from memory only.
