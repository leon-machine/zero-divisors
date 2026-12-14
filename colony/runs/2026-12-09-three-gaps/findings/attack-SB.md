# attack-SB (cluster S, angle B, adversarial) - run 2026-12-09-three-gaps

Status: DONE. The sections down to "Kill conditions" were written before any computation; Results after.

## Target
op.positivity-of-values (Born part: sharpness on an atom for physical states); op.outcome-selector-premises.
(1) attack SA's sharpness route by counter-models; (2) decide whether the recording limit forces conditional
states to be sharp, or sharpness is independent of the stored premises.

## Orientation (direct lookups, no computation)
- born-weights entity: under (P) a state sharp on an atom Pi is its functional; (iv)(c): sharp on a projector
  that is not an atom does not fix the state. Physical states not shown sharp.
- state-of-a-new-rung (proved): the one extension invariant under both sign changes of a new rung is the
  half weight, "not sharp on the new rung".
- records-of-unbounded-length (proved): vector states Psi_N; limit = mixture 9/25, 16/25 on the algebraic tower.
- tower.algebraic-limit: Cl(p,q) (x) Mat_{2^infty}.
- A purity premise IS stored: clause (U) of singularity.rate-models-kinematic-inputs-l-u (postulate: "the
  ascended description is globally pure"), and state-selection.partner-purification-are-canonical (proved:
  a faithful state of a mode factor has a canonical purification on the partner copy).
- (Q) weights kappa(k + 1/2); p-univalence v3: stationary and late-time states are even.

## Routes
R1 (the problem's own): counter-models to sharpness among the states the store treats as physical:
   faithful (Gibbs) states, the symmetric half-weight extension, the algebraic limit (does it have atoms?).
   Delivers: sharpness fails for named stored states. Needs: nothing new. Fails if: a stored premise
   excludes those states as physical on the algebra where the atom is taken.
R2 (from another subject: the outcome-selector strings and the rate model's purity clause): show that
   sharpness on an atom of a mode algebra is equivalent to extremality (purity), i.e. to clause (U) restated
   on that algebra, and in the occupation context to "a string is actual" (actuality clause of premise (A)
   of op.outcome-selector-premises). Delivers kill condition S2 in the form "sharpness = purity (U)".
   Needs: every state of (P) on Cl_k(l,l) is a positive mixture of atom functionals over any ordered field
   (rank-one reduction, no square roots). Fails if: the mixture needs square roots or the four-square fact.
R3 (my own): stationary resonances. With the stored weights k + 1/2 the generator K = sum (k+1/2)(n_k - 1/2)
   has coincident values from four modes on (1+7 = 3+5 in units 1/2). A state supported on the coincident
   pair is stationary, even, sharp on an atom, and has full interference between two occupation records:
   "stationary" does not give a record-adapted decomposition. Delivers the counter-model asked for in (1).
   Fails if: no coincidence for l <= 4, or evenness/stationarity kills the coherence.
R4 (record limit): the stored coupling with one further system rung in the symmetric half-weight state:
   same interference factor and same limit weights, conditional states sharp on the record projector and
   not on any atom. Delivers the decision in (2): the recording limit does not force sharpness on an atom.

## Choice
One entity combining R2 (the equivalence, the main clause) with R1, R3, R4 as exact models, because the
equivalence alone is classical and the models alone do not say what sharpness is. All in Cl_k(l,l), exact.

## Kill conditions (registered before computing)
K-S2 (the run's): sharpness on an atom is equivalent to a named premise. Test: non-contextuality, (RP), (CP)
   (expected NOT equivalent: every state of (P) satisfies them, sharp or not); purity clause (U) (expected
   equivalent on a mode algebra); actuality of a string (expected equivalent on occupation atoms). If the
   equivalence with (U) holds, S2 FIRES and the equivalence is what is filed.
K-a: R3 dies if every state of (P) stationary under K at l = 4 is a mixture of occupation atoms.
K-b: R4 dies if, in the model, the conditional state on a record is sharp on an atom whatever the state of
   the spectator rung, or if the interference identities fail with the spectator present.
K-c: R2 dies if some extreme state of (P) on Cl_Q(l,l) is sharp on no atom (then purity and sharpness differ
   over Q and the equivalence is false as stated).
K-d: the whole line is moot if SA proves sharpness from stored premises without purity; read attack-SA.md
   midway and test its route on the models here.

## Results

Filed (one derived entity, no imports):
`synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records`
(store/claims/..., status proved, transport-absent; lint 0/0, checkone 6/6, mutants 0 survivors on two runs,
check4 pass). Scratch: work/SB/explore.py, debug.py.

Everything below is on the mode algebras Cl_k(l,l), k any ordered field, with (P) as a named hypothesis.

1. PROVED. Sharpness on an atom = purity. A state is sharp on an atom iff it is extreme iff it is the
   functional of an atom z z^dag of the Fock ideal. One Schur step with elements (R -> R - z z^dag/lambda,
   z = R u), no square root, no four-square fact. Occupation form: every test has value 0 or 1 iff the state
   is a string state.
   KILL CONDITION S2 FIRED, in this form: sharpness on an atom is a premise already named, clause (U)
   ("the ascended description is globally pure") of the stored postulate
   singularity.rate-models-kinematic-inputs-l-u, read on a mode algebra; in the occupation context it is the
   actuality clause of premise (A) of op.outcome-selector-premises. It is NOT equivalent to non-contextuality,
   (RP) or (CP): every state of (P) satisfies those, sharp or not (models in 2, 4, 5).
2. PROVED. Faithful states are sharp on no projector but 1; thermal product states are faithful. Ensemble
   dependence: one mode, weights 4/5, 1/5 = ensemble 1/2, 1/2 of two atoms with overlap 9/25; the weight of
   every projector is the same in both (8/25 on a sample). So "atom-dependence of the weights" is a dependence
   of the ensemble, not of any outcome's weight: this part of the attack on SA does NOT bite.
3. PROVED. No projector of A_l is an atom of A_{l+1}; no state invariant under both sign changes of the new
   rung is sharp on an atom; the stored unique symmetric extension (half weight) is therefore never sharp;
   the algebraic limit of the tower has no atoms, so "sharp on an atom" is undefined where the stored record
   limit is taken. Replacement: extreme on each level.
4. PROVED, counts COMPUTED. Stationary states under K = sum (j+1/2) on_j: (a) even at every l (2K has the
   parity of the number of quanta); (b) mixtures of occupation atoms for l <= 3; (c) at l = 4 the one
   coincidence 1+7 = 3+5: the state of (v0 v3 + v1 v2) is stationary, even, PURE, and has interference 1
   between two occupation strings, so it has no decomposition adapted to the occupation records; commutant
   dimension 18 (2, 4, 8, 18, 48, 138, 428, 1392 for l = 1..8). (e) the thermal product state at q = 1/2 has
   two different ensembles of sixteen orthogonal atoms. Kill condition K-a did not fire.
   Candid scope: the resonant pure state satisfies the hypotheses of the stationary route's univalence
   theorem (stationary, (P)) but is not the state the store's state clause of (Q) selects (the quasi-free
   thermal state, which IS an occupation mixture). So the counter-model is to "stationary implies
   record-adapted", not to the stored thermal state.
5. PROVED for one record pair, values COMPUTED; N pairs ARGUED. Stored record coupling plus one spectator
   rung with weight t: interference factor c unchanged for every t; at c = 0 the conditional state on a
   record is sharp on the record and on the recorded test, and sharp on an atom only for t in {0, 1}. Record
   weights 9/25, 16/25 independent of t. Kill condition K-b did not fire.
   DECISION on target (2): the recording limit does NOT force sharpness on an atom. It forces sharpness on
   the record projector and what was recorded; the rest is the state of every unrecorded rung, on which the
   recording premises are silent and which the symmetric extension sets to the half weight.
   Sharpness is not independent of EVERY stored premise: it is the stored clause (U). It is independent of
   (P), evenness, stationarity and the recording premises (models on both sides: string state against thermal
   state; t = 1 against t = 1/2). "Every stored premise" was not surveyed (74 postulates); the list examined
   is: (P), univalence, (U), recording-irreversible, recorded-sectors-superselected, indifference (through
   the symmetric-extension theorem), (Q) weights. ARGUED on that list.

Attack on SA's expected clauses (read midway; SA had no results yet):
- SA (b) "a complete record makes the conditional state sharp with no premise": true as algebra, but by 3 a
  record projector is an atom only of the algebra it is taken in; on any level with one more rung it is not
  an atom, and in the limit nothing is. So (b) holds only for a closed finite whole. SA should state the
  algebra.
- SA (c), (d), (e), (f): not attacked successfully; my model 5 is an instance of (d) inside the stored
  record coupling. Overlap avoided: I file no convex decomposition, no adapted-decomposition criterion, no
  purification; clause (i) proves only the one Schur step.
- SA's purification (f) and my clause 3 pull opposite ways and both are right: purity needs partner modes
  inside the level; a rung in the symmetric state has no partner in the level.

Not established: sharpness or purity for any physical state; whether (U) holds; other Clifford algebras
(corners of dimension 2 or 4); the infinite-pair record limit with spectator (argued only).

## Unexpected links
- Born account <-> rate model: the Born account's "sharp on an atom" and the Page-curve model's (U) are one
  hypothesis. Two accounts in different subjects rest on the same unproved clause.
- Sharpness <-> outcome selector: sharp on an occupation atom is premise (A)'s "one string is actual". The
  stored theorem that the completion's only symmetric extension is the half weight is then a statement
  against sharpness at any level containing an unrecorded rung, not only against a selector.
- Stationary route: the half-integer offset of the (Q) weights is what makes stationary states even on
  finite mode algebras (parity of 2K = parity of the number of quanta). With integer weights this fails
  (odd resonances). Elementary, but it ties the weight clause of (Q) to univalence on finite systems, where
  the stored continuum theorem says a finite chain does not give evenness from invariance under
  permutations. Not filed separately (it is clause (iv)(a)).
- Bridge lead of RUN.md (record atoms against the window reading): by (W3) the state on the atom's ladders
  is a restriction of the state of the generators' modes; a restriction of a pure state is in general
  faithful, hence sharp on nothing (2), and atoms of the window algebra are not atoms of the continuum (3).
  So under the window reading sharpness can only be a statement about the two-sided continuum state (the
  null vacuum, which is pure), never about the atom's ladders. ARGUED from lookups, no computation. No
  message from the bridge-hunter was relayed to me.

## Proposed text for the open-problem record
op.positivity-of-values, `known`, append:
"(9 December 2026.) Sharpness on an atom is located
(\claimref{synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records};
proved on the mode algebras over any ordered field, given (P)). A state is sharp on an atom exactly when it
is extreme, so the Born account's sharpness hypothesis is the purity clause (U) of the rate model's
kinematic inputs read on a mode algebra, and in the occupation context the statement that one string of
test values is actual; it is not implied by (P), and no condition on weights that (P) implies separates
sharp states from others. It fails for faithful states (the thermal states of the stationary route), for
the one symmetric extension to a new rung, and in the algebraic limit of the tower, which has no atoms.
With the stored half-integer weights stationary states of a finite mode algebra are even, and are mixtures
of occupation atoms only up to three modes (first resonance 1 + 7 = 3 + 5). In an exact record model the
recording makes the conditional state sharp on the record and on what was recorded, not on an atom: that
depends on the unrecorded rungs. The weights of recorded outcomes do not depend on it. So the Born part is
not closed by a derivation of sharpness from recording or from stationarity; what remains is clause (U) for
the closed whole, or a reason why it is not needed (linearity carries the weights to mixtures)."
`attack`, fourth item, append: "Not done, restated (9 December): sharpness for physical states is clause
(U) on the algebra of the closed whole; derive (U), or restate the Born account for states that are not
extreme."
op.outcome-selector-premises, `known`, append one sentence: "Sharpness on an occupation atom is the
actuality clause of premise (A) at a finite level, and by the same result no state invariant under both
sign changes of a rung is sharp on an atom of a level containing it."

## What the maintainer would change, exactly
1. one-relation.measure-indifference-borns-rule-located, Scope: after "physical states are not shown to be
   sharp" add "sharpness on an atom of a mode algebra is purity of the state on that algebra, clause (U) of
   \claimref{singularity.rate-models-kinematic-inputs-l-u}" with a claimref to the new entity.
2. one-relation.record-chain-votes-measurement-without-collapse: the sentence "That the state of system and
   records is sharp on an atom ... is not shown" gains "and is not forced by recording (clause (v) of ...)".
3. synthesis.state-of-a-new-rung-...: a note that (ii) extends from "not sharp on the new rung" to "sharp
   on no atom of the level".
4. Nothing retired, no status changed, no assumes edge added. (P) is a named hypothesis of the new entity
   and reaches it through the pinned Born-weights theorem.

## Decisions for Leon
1. Is the Born account's sharpness hypothesis to be recorded as clause (U)? If yes, (U) becomes a premise
   of two accounts and may deserve to be a postulate of its own rather than a clause of the rate model.
2. The fork in clause (iii): global purity of a level, or the symmetric (indifference) state of its last
   rung. They exclude each other at every finite level. Which does the series hold for a rung that nothing
   has recorded?
3. Whether the Born account should be restated for states that are not extreme (weights by linearity), so
   that sharpness is needed only for uniqueness of the state and not for the weights of recorded outcomes.
4. Whether "records are occupation projectors" is to be a stored reading (used here as a model only).
5. Literature cited from memory, none imported: support projections and pure states (operator-algebra
   textbooks), Schroedinger 1936 and Hughston-Jozsa-Wootters 1993 on ensembles, absence of minimal
   projections in infinite tensor products of matrix algebras.

## Overlap with SA (checked at the end)
SA filed synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp (decomposition of
every state into atom functionals in every Cl_k(p,q), conditioning, the adapted-decomposition criterion, and
a named Hypothesis (GS): sharpness of the state of the whole) and was writing a second on partner modes.
No clause of mine restates those. Two points for the orchestrator: (1) SA's Hypothesis (GS) is, by my clause
(i), the stored clause (U) on a mode algebra: the two entities should cross-cite, and (GS) need not be a new
name; (2) both entities remark that ensembles are not unique (mine with the one-mode instance 4/5, 1/5
against 1/2, 1/2); a referee may ask one of us to drop the remark. My Schur step is the mode-algebra case of
SA's and is kept only because clause (i) needs it and SA's entity could not be pinned while being written.
