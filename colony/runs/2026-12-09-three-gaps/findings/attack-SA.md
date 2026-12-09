# Attack SA (cluster S, angle A constructive): sharpness on an atom for physical states

Problem: op.positivity-of-values (Born part), with op.outcome-selector-premises as context.
Status of this file: routes, choice and kill conditions written BEFORE any computation (first section);
results are appended below and labelled proved / computed / argued.

## Orientation (direct lookups)

- synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional@1: under (P) a
  state with value 1 on an atom Pi is x -> <Pi x>_0/<Pi>_0; atoms exist in every signature; orbit y Pi y^dag/n
  is an atom; every y y^dag is a positive combination of atoms. Says explicitly: physical states are not shown
  to be sharp.
- one-relation.measure-indifference-borns-rule-located@4: (c) weights given (P) and sharpness; scope item (1)
  states that sharpness is assumed.
- one-relation.record-chain-votes-measurement-without-collapse: "That the state of system and records is sharp
  on an atom, and that the record projectors are of that kind, is not shown."
- synthesis.records-of-unbounded-length-on-the-tower-interference-factor-and-limit: model coupling; states of
  unit vectors (sharp by construction); limit is the mixture 9/25, 16/25 of branch states.
- synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three (v): a non-negative symmetric
  matrix over Q is a sum of at most 4n matrices y y^T. So over Q, on a rational matrix algebra, a state is a
  mixture of atoms (used in the dyadic-atoms result). Scope: Mat_n(Q) with transpose; not Cl_k(p,q) with
  corners of complex or quaternion type, not a general ordered field, and no statement about records.
- singularity.purity-output-partner-commutant@5, state-selection.partner-purification-are-canonical@5: for a
  faithful one-mode state the GNS construction gives the partner and the thermofield double (over the reals,
  with the weights' square roots lambda_i). So the stationary route's KMS state is stored as the restriction of
  a vector state on mode and partner.
- (P) for stationary and late-time states: singularity.p-univalence@3 (this is univalence, the other (P));
  it restricts states to even ones and says nothing on sharpness.

## Routes

R1 (the problem's own: conditioning). Define the conditional functional on a record projector R,
   omega_R(x) = omega(RxR)/omega(R), and decide when it is sharp on an atom. Delivers: an exact criterion.
   Needs: only the algebra of the stored Born-weights theorem. Fails if: the criterion turns out to be
   "always" (then nothing to name) or needs classification of the algebras (then not valid in every Cl_k(p,q)).
R2 (from another subject: the dyadic / four-squares results and the purity results). Convex decomposition of a
   state of (P) into atom functionals in every Cl_k(p,q) over every ordered field, by a Schur-complement step
   done with elements (rho -> rho - rho Pi rho / c), not matrices; then purification (restriction of a sharp
   state on a mode algebra with partner modes) with the arithmetic of the weights exact: which weights need how
   many partner modes over Q, and whether an ordered field can forbid purification. Delivers: the Born account
   restated for mixed states; whether "a purification" is a premise or a theorem. Fails if: the Schur step
   needs the classification, or positivity of the remainder fails for corners of quaternion type.
R3 (own: sequences of records). Chain rule: under a sharp state of the whole, the weight of a sequence of
   records is a product of conditional weights each given by an atom; test whether sharpness is preserved by
   each conditioning. Delivers: Born weights "conditional on records" as a theorem given one premise on the
   whole. Fails if conditioning a sharp state on a non-atomic record can leave a non-sharp state.

## Choice

R1 + R2 + R3 as one statement (they share one lemma: Pi rho Pi is a multiple of Pi for an atom Pi and
self-adjoint rho). Reason: the target asks two questions and both reduce to that lemma; the store has the
rational matrix case only.

Expected shape (to be confirmed or killed by the computation):
(a) every state of (P) is a finite convex combination, with weights in k, of atom functionals;
(b) conditioning on an atom gives the atom's functional whatever the state (so a COMPLETE record makes the
    conditional state sharp with no premise);
(c) conditioning a sharp state on any record projector gives a sharp state (R3);
(d) conditioning a mixed state on a record that is not an atom is in general not sharp: an exact model;
(e) a decomposition into atoms adapted to the records exists exactly when the state has no interference
    between the records;
(f) purification: a state on l modes is the restriction of a sharp state on l + m modes under an arithmetic
    condition on the weights; over Q always for m large enough; a one-mode thermal weight t needs one partner
    exactly when t/(1-t) is a square.

## Kill conditions (registered before computing)

K-S1 (the run's): sharpness of the conditional state on a record needs a premise that is not stored. Fires
   if (d) holds, i.e. an exact state of (P) and a record projector with a conditional state that is sharp on
   no atom. Then name the premise exactly (expected: sharpness of the state of the closed whole, or
   completeness of the record).
K-a: a state of (P) in some Cl_Q(p,q), p + q <= 4, that is not a convex combination of atom functionals with
   rational weights (would kill (a); the Schur step failing on a corner of complex or quaternion type).
K-c: a sharp state and a projector R of positive weight whose conditional state is not sharp (kills (c)).
K-f: a rational one-mode weight t with t/(1-t) not a square that IS the restriction of a two-mode atom
   (kills the square criterion), or a rational state on l modes that is no restriction at any m.
K-dup: SB files the same statement; then drop the overlapping clause.

## Results

Filed, two derived entities, no imports (lint 0/0, checkone 7/7 and 6/6, mutants all "ok" after pinning,
check4 pass on both; scratch in work/SA/):

E1 `synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp` (proved, transport-absent)
E2 `synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs` (proved, transport-absent; uses E1)

Both are statements about states (functionals meeting the three clauses of (P)); (P) itself is not used and
no assumes edge is declared.

Answer to target (1), records. PROVED, in every Cl_k(p,q), k any ordered field:
- The conditional functional omega(RxR)/omega(R) is a state sharp on the record projector R.
- It is sharp on an ATOM in two cases: (a) R is itself an atom: then it is the atom's state whatever omega
  was, positivity not even needed; (b) omega was sharp on an atom Pi: then it is sharp on R Pi R/n, the
  weight of a sequence R_1..R_s is ||R_s...R_1 Pi||^2/||Pi||^2, every conditional weight is a squared-norm
  ratio, and unitaries keep sharpness. Kill condition K-c did not fire.
- Otherwise in general NOT: exact criterion (R rho R a multiple of an atom) and exact model (two modes with
  occupation weights 1/3, 1/4, record "mode 0 occupied": conditional state is a mixture 1/4, 3/4).
- A record held on part of the modes is never an atom of the mode algebra, so case (a) is not available for
  records on record modes.
KILL CONDITION S1 FIRED: sharpness of the conditional state needs a premise the stored recording premises do
not supply. Named: Hypothesis (GS), the state of the whole (system and every mode holding a record) is sharp
on an atom of that finite algebra. It is kept by unitaries and by conditioning, so it is needed at one time
only. SB identifies sharpness with the stored purity clause (U) of the rate model
(singularity.rate-models-kinematic-inputs-l-u); (GS) is that clause with the scope "system plus records".

Answer to target (2), mixed states. PROVED:
- Every state is a mixture, weights in k, no square root, of at most 2^m atom functionals (reduction step
  rho -> rho - rho Pi rho/c on elements; corners of dimension 1, 2, 4 alike; no classification used). So the
  Born account for a mixed state is: omega(E) = sum_i lambda_i ||E Pi_i||^2/||Pi_i||^2. Kill K-a did not fire
  (14 signatures computed). The second option of the target (weights not squared norms of any sharp
  decomposition) is FALSE.
- The mixture is not determined by the state (one mode, weight 1/3: (2/3, 1/3) on occupation atoms and
  (5/9, 4/9) on two other atoms); unique in the commutative Cl_k(1,0). The weights of outcomes do not depend
  on the mixture.
- A mixture of atoms below the records exists exactly when the state has no interference between them. A
  sharp state with two records of positive weight always has interference; its average over the records is
  the mixture of the conditional atoms with the squared-norm weights, and that mixture below the records is
  unique. For a non-sharp state it need not be unique.

What (GS) costs on a part (E2). PROVED, mode algebras Cl_k(l+m, l+m):
- Restriction formula: the restriction to l modes of the state sharp on the atom of y Pi_0 is the mixture of
  the atoms of the 2^m components of y Pi_0 along the partner occupations, weights their squared norms; no
  sign from the grading.
- Faithful states need m >= l; if positives are squares m = l suffices; over Q m = l + 2 suffices (four
  squares, stored). One mode over Q: one partner iff 1 - alpha^2 - beta^2 is a square (Gibbs state: the
  Boltzmann weight t/(1-t) is a square); two (occupation state) iff it is a sum of three squares; three
  always. Weight 1/3 needs exactly two, 7/8 exactly three. Kill K-f did not fire.
- Q(sqrt 2), ordering sqrt 2 > 0: the occupation state of weight sqrt 2 - 1 is a state with no sharp
  extension at any m (values of restrictions of sharp states are sums of squares).
- Every state of a part is also the restriction of a state of the whole sharp on no atom. So over Q and R
  no condition on the part's values decides (GS): INDEPENDENT on the scope of one subalgebra. This is not a
  model of the whole premise set.

Labels: every clause proved; tables and instances computed; the two Readings argued.
Not established: (GS) for any physical state; that partner modes are physical; the infinite tower (no atoms
there, as SB shows); (P) itself.

SB's attack on this route (read after SB's results): (i) "state the algebra" for the complete-record case:
done, (GS) and atoms are stated relative to a finite closed algebra, and E1's Reading says so; (ii) SB's
"atom-dependence" attack does not bite the weights, agreed; it is E1 (iii); (iii) SB's symmetric rung: the
non-sharp extension of E2 (iii)(d) is exactly the stored symmetric extension, so both results agree.
Overlap with SB: SB's "a projector of l modes is no atom of l+1 modes" is the one-mode case of E1 (iv)(d);
SB's sharp = extreme is not restated in E1 or E2. Recorded in E1's extraction note.

No bridge-hunter lead was relayed. The lead named in RUN.md (record-chain atoms against the window reading)
was tested by lookup only: the stored incidence vacua are thermofield doubles with exp(-beta) = u^2, v^2
(synthesis.incidence-vacua-thermofield-real-capacity), squares by construction, which is the one-partner
condition of E2 (iv)(a). ARGUED, not filed.

## Unexpected links

- The store's unique symmetric extension of a new rung (half weight) is the "same density" extension of
  E2 (iii)(d): never sharp. A sharp extension by one mode exists only under the square condition. So the
  indifference-motivated extension and (GS) exclude each other on any level with a fresh symmetric rung.
- The one-partner condition for a Gibbs state is that its Boltzmann weight is a square in the scalars: over
  Q the thermofield pair does not exist for weight 1/3, and the number of partner modes (1, 2, 3) is the
  two, three, four squares ladder already stored for the order of Q. After the completion (F4) one partner
  always suffices. This is one more place where the step from Q to R is visible.
- (GS) is the rate model's purity clause (U) with a different scope (SB's finding); the Born account and the
  Page-curve model rest on one hypothesis.

## Proposed text for the open-problem record

op.positivity-of-values, append to `known`:
"(9 December 2026.) Sharpness, the Born part. Two results, both about states in the sense of (P) and neither
using the premise. (1) \claimref{synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp}
(proved): in every $\Cl_{k}(p,q)$ over an ordered field every state is a mixture, with weights in $k$ and no
square root, of at most $2^{m}$ functionals of atoms, so the weight of a projector is always a mixture of
squared-norm ratios; the mixture is not determined by the state. The conditional state on a record is sharp
on an atom if the record is an atom or if the state was sharp, in which case weights of sequences of records
are squared norms and sharpness is kept by unitaries; otherwise in general it is not (exact model), and a
record on part of the modes is never an atom. A mixture of atoms below the records exists exactly when the
state has no interference between them. So what the Born account needs beyond (P) is Hypothesis (GS): the
state of the finite whole, system and records, is sharp on an atom; it is not derived. (2)
\claimref{synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs} (proved): over $\Q$
and over fields whose positive elements are squares every state of a part is the restriction of a sharp state
with partner modes ($\ell + 2$, respectively $\ell$) and also of a state sharp on no atom, so (GS) is
independent of every condition on the part's values (an independence on the scope of one subalgebra, not a
model of the premise set); for one mode the partners needed over $\Q$ are one, two or three by the
arithmetic of the Boltzmann weight; over $\Q(\sqrt{2})$ a state with no sharp extension exists."
Replace in the fourth attack item "Not done: that physical states are sharp." by:
"Narrowed (9 December 2026): sharpness of conditional states follows from sharpness of the state of the
whole (Hypothesis (GS)) and from nothing weaker among the stored recording premises; without it the weights
are mixtures of squared norms. Not done: (GS) for any physical state; the infinite tower, which has no atoms."
`success` unchanged. op.outcome-selector-premises: no change proposed.

## What the maintainer would change, exactly

1. one-relation.measure-indifference-borns-rule-located, Scope item (1): after "physical states are not
   shown to be sharp" add "; every state of (P) is a mixture of sharp states and its weights are mixtures of
   the weights of (c) (E1 (ii)); a state conditional on a record is sharp when the state of the whole is
   (E1 (iv)(b))". Version +1 (restatement), uses E1@1.
2. one-relation.record-chain-votes-measurement-without-collapse: the sentence "That the state of system and
   records is sharp on an atom ... is not shown" gains "; given that it is, every conditional state on a
   record is sharp and the average over records is one mixture below the records (E1 (iv)(b), (v))".
3. op.positivity-of-values: the text above.
4. If Leon adopts (GS) (decision 1): a postulate entity or a widened scope of clause (U); E1 and E2 need no
   change either way.

## Decisions for Leon

1. Hypothesis (GS) (the state of the finite whole, system and records, is sharp on an atom): adopt as a named
   premise, identify it with the rate model's purity clause (U) at wider scope, or leave it a hypothesis
   local to E1. Recommendation: leave local now; it is underivable from the part (E2 (iii)(d)).
2. (GS) against the stored symmetric extension of a new rung: the two exclude each other on a level with a
   fresh rung in the symmetric state. Which one the Born account follows is a choice of reading.
3. Whether the Born account's scope note and the record-chain entity are restated to cite E1 (items 1, 2
   above).
4. Literature cited from memory in E1 and E2 (Schrodinger 1936 and Hughston-Jozsa-Wootters 1993 for ensemble
   freedom; Luders 1951; purification and the thermofield double; sums of three squares): look up or leave
   as prior art. Nothing was imported.
5. E2 states partner counts for one mode only; l modes with fewer than l + 2 partners over Q is open.
