# Attack GA (cluster G, angle A constructive): the pair as the only gravitational variable

Target: op.einstein-from-the-field-theory, attack item of 30 November (second run): derive that the pair
(h-bar, Omega) is the only gravitational variable (equivalently: conserved sources exchange no state at null
momentum besides the two free directions of Premise (TT)) from a stated principle of the series, showing that
each of the four stored independence models violates it; or find the weakest principle that does.

## Orientation (direct lookups, before computing)
- Four models (synthesis.source-of-the-gravitational-field-...-four-models): A scalar admixture and B unequal
  couplings violate the source clause (C'); C fourth-order massive mode and D self-source quadratic in the
  curvature violate (Q'). By the stored ledger B and D add NO variable and NO state: B is a statement about
  the source, D about the order of the equation at second order.
- synthesis.first-order-field-with-one-scalar-mixing-in-two-frames: one scalar mixes with h in one way,
  2c C_p chi; a change of frame removes it; with a mass the null kernel is the displacements and the two free
  directions only (clause (ii)), without a mass it is model A; exact model C is the auxiliary case z = 0.
- B1 of the second run of 30 November: on conserved sources at null k the form <T1,T2> + beta tr tr has rank 2
  exactly at beta = -1/2, rank 3 otherwise.
- The rung field (synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus,
  synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum): eight real components, three eaten,
  the other five with tree masses M_Z^2 + ..., M_W^2 + 2W', and the normal pair; xi_R is an open datum.
- GTG definition: clause (e) gives the inhomogeneous law of Omega and the law of h-bar.

## Routes
R1 (the problem's own: the gauge principle). Read "gravitational variable" as "field with an inhomogeneous law
   under local displacements or rotations". Delivers: any second such field is the pair plus a covariant field
   (difference of two rotation gauge fields, ratio of two position gauge fields). Needs: nothing. Fails as a
   derivation of the clause: it reclassifies a further variable as a covariant field ("matter") and does not
   forbid it. So by itself it is a definition, not the clause.
R2 (from another subject: the stored content, with the electroweak scalar sector). Classify which covariant
   fields can mix linearly with the first-order field at all (spin selection), then ask which fields of the
   stored content can, and whether any of them is exchanged at null momentum. Delivers, if it works: the pole
   form of the clause at first order as a theorem on the stored content (no premise on xi_R), with the
   Goldstone directions shown not to mix. Needs: one symmetric form (S), displacement invariance (D), at most
   two derivatives (L), the content being the stored one, and the non-Goldstone scalars massive. Fails if a
   field of spin 1/2 or 1 can mix, or if a Goldstone direction mixes, or if the stored rung field has a
   massless direction with a mixing.
R3 (my own: phase-space count). "The pair is a canonical pair and there are no further momenta" forces first
   order in the derivatives of the pair, hence (with covariance) the wedge-only class of route 2 of 30 November.
   That is the hypothesis (P) with (T) already found there to be (Q') in variational form. Expected to be the
   clause restated; not pursued beyond stating it.

## Choice
R2, with R1 as its first clause (it is what makes "a second gravitational variable" a covariant field and so
puts every candidate under the spin selection). Reason: it is the only route that can turn the clause into a
statement decided by stored data, and it tests the bridge lead (Goldstone and scalar sector against model A).

## Kill conditions (registered before computing)
G1 (run): every candidate principle is the clause restated.
G1a: a field of the stored content other than a scalar mixes with h under (S), (D), (L). Then the spin
     selection is false and the route ends.
G1b: a Goldstone direction has a nonzero mixing for an invariant curvature coupling. Then the stored content
     contains model A and the clause is false at first order on the content unless xi_R = 0.
G1c: the stored rung field has a massless non-Goldstone direction along which the mixing does not vanish.
G1d: the principle that excludes fields outside the stored content is only "there are no further fields",
     which is the clause restated for those fields. Expected to fire: say so exactly.
G1e: models B and D are not touched by any reading of "the pair is the only variable". Expected to fire.

## Status (final)
Filed one entity (no import):
  synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole
  status proved (clauses labelled); transport-absent. Gates, all wrapped in flock /tmp/gate-0.lock: tp.lint 0 errors
  0 warnings; tp.checkone 6 of 6; tp.mutants exit 0, no W413; check4 0 errors, 0 other findings.

The clause is NOT derived from a principle of the series. What was established:
- proved: (i) the reach of the gauge principle. Two fields with the law of Omega differ by a covariant map of
  vectors to bivectors; two with the laws of h-bar differ by a covariant field of linear maps. A "second
  gravitational gauge field" is the pair plus a covariant field. The gauge principle sorts, it does not exclude.
- proved on the listed maps (completeness of the lists argued from the first fundamental theorem of invariant
  theory, from memory): (ii) under one quadratic form (S), displacement invariance (D), at most two derivatives
  (L), no vector, bivector, connection difference K or spinor mixes with h (ranks 2/2, 2/2, 6/6; the spinor by
  the rotor -1); (iii) a second symmetric map mixes through a plane (rank 5 of 7), spanned by
  Q q + (p.q(p)) id - Delta_p[q(p)] and tr q C_p, the Einstein map being half their difference.
- proved: (iv), (v) n scalars with mixing vector c, kinetic matrix z, mass matrix mu: change of frame; null
  kernel of dimension 6 + dim ker mu; residue of the exchange at null momentum (B + rho tr tr)/f0 with
  rho = c0.zeta00^(-1) c0/f0 on ker mu; rank 2 iff rho = 0, the third direction worth 4 rho. With positive
  energy: no third state iff c lies in the range of mu.
- proved: (vi) directions t v of a symmetry of the potential and of the coupling are massless and orthogonal to
  c (Goldstone directions are never a scalar admixture). Instance on two doublets with the stored generators.
- argued: (vii) on the stored content only the rung field mixes; the three absorbed directions never do; if every
  other direction carrying the mixing is massive (M) and the coupling is invariant (Inv), the pole clause holds
  at first order with NO premise on the value of xi_R.
- proved from the cited clauses: (viii) A is rho != 0; C is the auxiliary case z = 0; B fails (S) and adds no
  field or state; D adds none and is second order.

## Kill conditions
- G1 (run): FIRED IN PART, exactly as follows. The gauge principle alone is a definition (it sorts a further
  variable among the covariant fields). The frozen point with the stored field-space premise (FS) gives only the
  gauge-field half, and that is already stored: the Cl(2,4) gauge fields preserving the frozen point are exactly
  the pair (synthesis.frozen-point-field-space-is-the-gtg-pair-and-its-omega-equation-is-the-torsion-equation),
  so no dilation gauge field and no free Schouten slot; it says nothing about a covariant scalar. What excludes
  a covariant further variable is "the fields are the stored content" (the clause restated for fields outside
  it), (L) (the derivative bound at first order) and (S) (one source for one response). Not restated: on the
  stored content the scalar part of the clause is a condition on two stored data, c in range(mu).
- G1a did not fire (lists of clause (ii)). G1b did not fire (clause (vi)).
- G1c: fires on the linear rung field in the pure D-term case (GB's filed counter-model: the normal pair is
  massless there and Re Q, Im Q couplings have a gradient along it); does not fire when the normal pair is
  massive or the coupling is a function of N and m only. My instance in clause (vi) shows the same mechanism
  generically; the rung-specific model is GB's, not filed by me.
- G1d fired (expected). G1e fired (expected): B and D are not reached by the clause on any reading.

## Sibling and bridge
- Read attack-GB.md midway. No duplicate filed. Overlap to flag for the orchestrator: GB's clauses (iv) to (vi)
  hold the exchange for n scalars with diagonal masses (beta0 = c0^2/(f0 + 6 c0^2)); mine has general z, mu, the
  residue, the rank and the criterion. Consistent: for one massless direction with z = 1 my rho f0 = c0^2/(1 +
  6 c0^2/f0), which is GB's beta0. GB's objection R3 (Omega propagates with quadratic field-strength terms)
  is correct and is stated in my Reading (b): such mixings are of degree three, outside (L); clause (ii)(c)
  covers degree one only.
- Bridge lead of RUN.md (Goldstone and scalar sector against model A): tested, clause (vi): Goldstone directions
  never mix; the radial and normal directions can. No bridge-hunter message had arrived when I closed.

## Unexpected links
- The pole form of the clause on the stored content is a condition tying two open data of the rung sector (the
  invariant curvature coupling, now four numbers and not one, and the mass matrix with the normal pair's free
  masses 2W' + 4N*(k10 +- r)): cluster E's scalar sector decides cluster G's clause at first order.
- The same mixing vector c = grad F(v) sets the shift of the constant (f0), the short-range model-C-type term and
  the null residue; only its component on ker mu matters for the clause.
- (FS) and the content split the clause into "no further gauge field" (frozen point, stored) and "no further
  state from covariant fields" (content, this entity).

## Proposed text for the open-problem record (op.einstein-from-the-field-theory, under `known`)
(9 December.) The clause that the pair is the only gravitational variable was tested against the series'
principles; it is not derived. The gauge principle sorts a further gauge field as the pair with a covariant field
and excludes none; with the field-space premise the gauge fields preserving the frozen point are the pair
(stored), which covers gauge fields only. Under one quadratic form, displacement invariance and at most two
derivatives, among the maps the product forms only scalars and a second symmetric map mix with the first-order
field (\claimref{synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole});
for scalars with mixing vector $c$ and mass matrix $\mu$ the exchange between conserved sources has at null
momentum the residue $(B + \rho\tr\tr)/f_{0}$, of rank two exactly when $c$ lies in the range of $\mu$
(positive energy), and symmetry directions never contribute. On the stored content the pole form of the clause
therefore holds at first order when the gradient of the rung field's invariant curvature coupling lies in the
range of its mass matrix, with no premise on the coupling's value; it fails for the linear rung field in the pure
D-term case with a coupling through $Q$ (the counter-model filed the same day). The clause, on either reading,
excludes the stored models A and C and not B or D. The two wordings in the attack item of 30 November are
different clauses (no further field; no further state).
Attack item to add: decide (M) and (Inv) for the rung field: a mass for the normal pair (tree or loop) or
invariance of the curvature coupling that removes its $Q$ terms; and classify degree-three mixings of the
rotation gauge field (quadratic field strengths), which (L) excludes by assumption.

## What the maintainer would change, exactly
- store/open_problems.yaml: the paragraph above under `known`; the attack item above; add the entity id to the
  problem's `entities`; reword the 30 November item "equivalently that conserved sources exchange no state ..."
  to "and, separately, that ...".
- synthesis.first-order-field-with-one-scalar-mixing-in-two-frames: a note citing clause (iv) here for several
  scalars (no change of statement).
- No postulate, no assumes edge, no import, no reference entry was created; no stored file was edited.

## Decisions for Leon
1. Restate the clause at first order as the criterion "the gradient of the rung field's curvature coupling lies
   in the range of its mass matrix" in the record (recommended: yes; it is weaker than fixing xi_R).
2. Record hypothesis (Inv) and the fact that the invariant curvature couplings are four numbers, not one xi_R
   (recommended: yes, with GB's entity).
3. Whether the series' content is to be stated as closed for this purpose ("the fields are the stored ones");
   that sentence is the clause for fields outside the content. No recommendation: it is a premise decision.
4. Import the first fundamental theorem of invariant theory (H. Weyl 1939, from memory, not read) so that the
   lists of clauses (ii), (iii) are complete by a stored Fact, or leave completeness argued (recommended: leave).
5. The record should not say the clause suffices: models B and D are not reached by it.
6. Literature from memory, not read: Brans and Dicke 1961; Dicke 1962; Goldstone, Salam and Weinberg 1962;
   Weyl 1939; Sezgin and van Nieuwenhuizen 1980. No import made.
