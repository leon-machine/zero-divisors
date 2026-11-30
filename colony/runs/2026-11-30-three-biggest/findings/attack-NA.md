# attack-NA (problem N: op.the-number-n with op.rung-unit; constructive), run 2026-11-30-three-biggest

Status: COMPLETE (one entity filed, gates clean). Sections 1 to 3 were written before any computation or audit script was run.

## 0. Read before choosing
RUN.md, BRIEF.md, conventions; op.the-number-n and its ten entities at formal level; op.rung-unit;
synthesis.rung-unit-second-free-number v3; the 10 November findings (attack-NA.md, audit-NA-number-n.md: the
pattern search, 45 claims, 40 postulates of which 28 by symbol search only, notes not searched); ROUTES.md 6a to 6c.

What is stored and what is missing. The stored freedom result
(synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations) proves: a vacuum at one level xi G for every
H; two exact models (N = 21, 16); the listed identities. It ARGUES that no further stored relation contains N,
on a pattern search that (a) read 28 of 40 postulates by symbol search only, (b) covered only the postulates in
the joint past cone of 45 claims (40 of the store's 74), (c) skipped the notes, objects, predictions and
quantities, (d) left integrality of the horizon count untreated, (e) held the Majorana input and the other
registered inputs out of the statement. It also records that the change of N is "a change of datum, not a
symmetry".

## 1. Routes considered
R1 (the problem's own, attack item "Freedom by two models"). Enlarge the two stored models to models of the full
   register (N, xi G, the Majorana input, the other registered inputs), tabulate every audited relation in both.
   Delivers: independence on the audited set. Needs: a complete list of relations (the audit). Fails if a stored
   relation fails in a model (N1), or if the audit cannot be made complete enough to state a scope.
R2 (from another subject: dimensional analysis as a grading; the technique of the smallness-monomials result,
   synthesis.smallness-monomials-exact-hierarchy-casimir, and of the trichotomy's rescaling). Treat the audited
   relations among scales as relations among a finite list of named quantities. Assign each quantity a weight
   under the one-parameter rescaling R_s: Lambda -> s^2 Lambda at fixed G (and fixed unit of action). A monomial
   relation is invariant exactly when its exponent vector is orthogonal to the weight vector: integer linear
   algebra, exact. Delivers: freedom as an exact symmetry of the set of monomial relations, for N and v/H
   together, and a statement of which quantities must move with N (the horizon entropy and count, v/H, each
   mass in Hubble units) and which must not (xi G, v/M_P to leading order, the Majorana scale in Planck units).
   Needs: every audited relation to be either a monomial in the named quantities or the definition of a derived
   quantity as a function of the inputs. Fails: a relation that is neither (N1), or a relation that is not
   homogeneous.
R3 (my own: the classical homothety). The classical field equations of the gravitational gauge field with
   Lambda are invariant under the constant rescaling of the displacement gauge field with Lambda -> s^2 Lambda at
   fixed G (lengths scale by 1/s); the only relations that see the rescaling are those containing the unit of
   action. So N^2 is, up to pi, the de Sitter horizon's action in units of the quantum, and "N is free" is the
   statement that no stored relation fixes the unit of action against the classical field's own scale. Delivers:
   a structural reason why classical statements cannot fix N, and it isolates the finite list of relations that
   could (those that count: entropy, mode density, KMS period, masses). Needs: the stored quantum relations to be
   monomial in the count. Fails if a stored relation ties a count to a classical dimensionless number.
R4 (model theory, coarse). N is free because under the promotion the solution space contains every positive
   Lambda (stored: synthesis.promoted-norm-one-global-pair). Delivers nothing new; it is the gravitational
   sector only and is already cited by the stored result.

## 2. Choice
R2 as the theorem, with R1 as its exact models and R3 as the explanatory remark if it survives a check against
the stored texts. Reasons: R2 is the "exact symmetry" form the run's route names; it is mechanical once the audit
exists; its hypotheses can be stated exactly (the audited set and its sorting), which is what the settlement of
the negative clause needs; and it treats N and v/H together because the weight vector is one vector on all
registered scales. The stored result's sentence "not a symmetry" is about a symmetry of one model; R_s is a map
on the space of inputs under which the set of audited relations is carried to itself, which is what freedom
needs, and I will keep that distinction in the entity.

Plan.
 A. Audit script (work/NA/audit.py): list every entity of status postulate (all 74, not a cone), every imported
    entity, and every stored statement (claims, objects, notes, predictions, quantities, questions; all four
    levels and proof files) in which one of the symbols N (as M_P/H), H, Lambda, G, M_P or the horizon count
    occurs, by regular expressions on the LaTeX. Output saved beside the script. Sort the postulates into those
    that name a state or a value and those that do not (postulate_sorting.md, written early for SA).
 B. Read every hit that is a postulate or an imported Fact in full at formal level, and every proved or
    conjectured hit whose formal text carries two or more of the scale symbols in one relation. Extract the
    relations into a table (work/NA/relations.py): name, exponent vector or "definition of derived quantity",
    source entity.
 C. Theorem: weight vector; exact models (a two by two grid in N and xi G with whole horizon counts); integrality.
 D. Counting rules: scope = every stored statement that names a floor, a residue of the floor index or a pair
    count; show both rules' sequences are compatible with each, or find the selector (N2).
 E. Selection claim: only if time allows.

## 3. Kill conditions (registered before computing; N1, N2 are the run's)
- N1 (the run's). A stored relation in the audited set is not invariant under R_s, that is, it constrains the
  inputs: it fixes N, bounds it to a compact set, or ties it to another registered number. Then that is the
  result; report at once here and work out what it fixes.
- N1a (mine, sharper). The same for an inequality: a stored inequality among scales that R_s violates for some
  s. An inequality does not fix N; if one is found, freedom is restated "on the open set it leaves" and the bound
  computed.
- N1b (mine). A postulate or imported Fact that names a value of a scale (a record value) on which a proved
  result with N in its statement depends as a premise. Then the freedom proof holds "for models of the premises,
  not of the record" only, and the entity must list those record premises by id.
- N2 (the run's). A stored result selects a counting rule (it singles out a floor, residue or count that one of
  3, 8, 256, 2^256 and 3, 4, 8, 128, 2^127 meets and the other does not, by a structure and not as a number).
- K-A (audit completeness). If the regular-expression audit cannot separate the cosmological N from the many
  other uses of the letter (mode numbers, the Hermitian norm, premise names), the scope is stated as "the
  statements listed in the saved file, each read", and no wider claim is made.
- K-I (integrality). If a stored statement asserts that a horizon count is a whole number, N is free only on
  the discrete set where it is; if two different stored counts must both be whole and their ratio is irrational,
  no N satisfies both and the two statements conflict (that would be a finding against the store, to report).
- K-M (models). The grid of models is killed if at fixed (G, couplings) some (N, xi G) in the grid has no stable
  vacuum, or a dimensionless audited number that should not move differs between models at one xi G.

## 4. Results

### 4.0 State at the midpoint (written 11:55, before the entity text)
- N1: DID NOT FIRE on any asserted relation. Seven stored formulas (class X of work/NA/formulas_sorted.md) are
  not carried to themselves by the rescaling or are conventions; each is stored as excluded by the record, a
  failed route, conditional on hypotheses that are not premises, or a convention: the weight-two Majorana tie
  M^2 = k^2 (v^4/(2H^2) - H^2); the relation m_h^3 ~ M_P^2 H (and N^(a-1)); the de Sitter root
  H^2 = Mbar_P^2/(2 alpha) and the bound H^2 < Mbar_P^2/(4 alpha) of the anomaly-corrected equation (hypotheses
  (A), (E), Lambda neglected); the cut-off convention Lambda_max = M_P^2; the product law m_u m_d = Lambda/3 and
  m_nu = m_u = Lambda/3 of the reading through c ("not the series' reading", excluded by the top and bottom
  masses; as a statement about the two vev components it is the lift locus and holds in every model).
- N1a (inequalities): FIRED IN A WEAK FORM, on a relation that is not stored. With Lambda restored in the
  anomaly-corrected equation (the stored clause neglects it) a de Sitter rate exists only for
  N^2 >= 64 pi alpha = 508/(45 pi), about 3.6, for the stored content alpha = 127/(720 pi^2): a lower bound of
  order one under the named hypotheses (A), (E), b = 0, not a value. Computed, exact.
- K-I (integrality): FIRED AS A FINDING ON THE TEXTS. No stored statement says a horizon count is a whole
  number, but the stored object obj.synthesis.cosmological-horizon-boundary-modes makes |J| the size of a finite
  set and the stored count theorem equates it with 4 pi kappa_c N^2 under its hypothesis; taken together and
  exactly they put N^2 in (ln 2/pi) times the positive whole numbers (capacity convention). N is then free on
  that discrete unbounded set and the rescaling is restricted to s^2 = n/n'. The two conventions' counts differ
  by the factor ln 2, so they are not both whole.
- K-A: partly fired, as expected: the letter N, H, G and Lambda have many other uses; the scope is therefore
  stated as the saved lists, with the reading depth of each.
- K-M: did not fire.
- Sibling NB (read at 11:40 and 11:50): NB's route R5 is the one relation my symbol audit cannot see, because
  no stored statement writes it: the rung potential's value at its vacuum is a source in the frame equation, so
  the de Sitter rate of the record and the frozen point's norm differ unless a constant in the potential
  removes it. I take that into my models as a named hypothesis (the constant w0 of the added invariant chosen so
  that the vacuum is source-free) and compute what my own route needs of it: at kappa = 0 the vacuum value is
  g^2 g'^2 xi^2/(8 (g^2 + g'^2)), with no H in it, so ONE constant does it for every H at a given level, and the
  one-parameter family in H is a family at fixed constants of the action; with the stored kappa N*^2 the vacuum
  value moves by kappa (H'^4 - H^4). The statement and consequences of the two rates are NB's entity, not mine.

### 4.1 The audit (mechanical; scripts and outputs in work/NA/)
- symbols.py: the six symbol classes as regular expressions on the LaTeX (LAMBDA, H, G, MP, N, COUNT).
- audit.py -> audit_hits.json, audit_list.md, audit_postulates.tsv, audit_summary.txt. Reads every entity.md
  and proof file under store/{claims,objects,notes,predictions,quantities,questions}: 2477 entities, 748 with
  a class somewhere, 312 with a cosmological class together with G, MP, N or COUNT at formal level (tier 1),
  352 with some class at formal level (tier 2), 84 outside the formal level only (tier 3). All 74 postulates
  listed with their classes: 26 have a class at formal level. sha256 of the texts read is in the summary.
- relations_extract.py -> relations_candidates.md: 661 sentences in 206 entities in which a cosmological
  symbol occurs with G, M_P, N or a count.
- formulas_extract.py -> formulas.md, formulas.json: 1685 formulas with a relation sign in 411 entities.
- sort_formulas.py -> formulas_sorted.md: the 1504 formulas with a cosmological class sorted into X 7, T 381,
  D 244, E 158, R 84, P 503, O 127 (rules heuristic; class X by hand).
- postulate_sorting.md: all 74 postulates sorted V/S/K with reading depth (for SA as well).
Reading done: every formula of classes X, T, D, R (unique forms) and the two-scale formulas (135 distinct in
113 entities) in full; the 306 distinct formulas pairing a cosmological scale with a matter scale; all 74
postulate one-liners; the formal level of 13 postulates in full and every symbol context of 13 more; the
ten entities of the problem at formal level. Not read in full: the 661 sentences (searched and sampled, not
read one by one), proofs, technical and lay levels, the 891 notes beyond their formulas.

### 4.2 The entity filed
store/claims/synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g/ (entity.md,
proof-main.tex, check.py), status proved with the completeness clause labelled argued, extraction.open_problem
op.the-number-n. Gates (lock 0): tp.lint 0 errors, 0 warnings; tp.checkone 6 of 6 functions pass; tp.mutants ok
on all six (sampled survivors 0, 0, 1, 0, 1, 1 of 8; with --every the survivors are sample inputs: an
evaluation point, the list of whole counts, a discriminant instance, and one coefficient multiplying an exact
zero that the next line pins).
What it states, with labels:
- (i) PROVED (given the stored D-term theorems and hypothesis (V0)), COMPUTED in three exact models: a family
  M(H, xi, M_R) of de Sitter fields with the pure D-term rung vacuum, on which every relation of a table of 31
  monomial relations holds and (N, xi G, M_R^2 G) takes every value in (0, inf)^3; (N, v/H) takes every value
  with N > 0, v/H > sqrt 2. Models A (H = 48), B (H = 63) at one level and Majorana scale, N^2 = 441 ln 2/pi and
  256 ln 2/pi; C at the N of A and another level.
- (ii) PROVED by exact linear algebra: exponent matrix of the table, rank 28 in 38 quantities; the scalings
  preserving the table form a space of dimension 10 containing the rescaling of the route and the change of
  unit; with G pinned the exponents of N, the level and the Majorana scale are independent (rank 29 -> 32), and
  S, |J|, H are tied to N. So no monomial relation among N, xi G, M_R^2 G follows from the table. What must
  move with N: the horizon entropy, both counts, the area in Planck areas, the Euclidean action, the stored
  charge Q = epsilon N (weight -1), v/H and every mass in Hubble units. What must not: G, xi G, M_R sqrt G,
  epsilon, couplings; v/M_P moves by the relative order (H/v)^4.
- (iii) PROVED: the relations with a sum (N*^2 = m*^2 + H^4, the weak-scale relation, the Casimir value) hold
  on the family; the vacuum value of the pure D-term potential is g^2 g'^2 xi^2/(8 (g^2 + g'^2)), no H, so one
  constant makes the vacuum source-free for every H: the family is a family of solutions of ONE action.
- (iv) COMPUTED: three stored formulas fail the rescaling, each stored as excluded, failed or conditional.
- (v) COMPUTED, given (A), (E), b = 0 of the stored anomaly result: N^2 >= 508/(45 pi) with Lambda restored.
- (vi) whole counts: stated; the freedom is then on a discrete set (PROVED for the family; that the two
  conventions are not both whole is ARGUED from the irrationality of ln 2, imported from memory).
- (vii) ARGUED: that the table and the listed relations are all there is in the audited set.
Transport-absent. The rescaling is not a symmetry of one model (the stored result's remark stands): it is a map
on the space of inputs under which the set of audited relations goes to itself.

Route R3 (the classical homothety) was not put in the entity: it is true and short (a constant rescaling of the
position gauge sends a solution at Lambda to one at s^2 Lambda at fixed G, so only relations containing the
unit of action can see N; N^2 is, up to pi, the de Sitter horizon's action in units of the quantum), but it
adds no check and would have needed its own audit of which stored relations contain the unit of action. ARGUED,
kept here as a remark.

### 4.3 Counting rules (step 3): N2 did not fire; ARGUED, no entity
Audit: work/NA/tower_audit.py -> tower_audit.md, 93 claims and objects whose formal level names floors,
residues, periods or the rules' counts; one-liners read for fifteen of the tower-subject ones, not all.
- The stored invariants of a floor that do not depend on the floor index take ONE value on all floors of a
  tower: tower.rigidity-clock-frozen (charge p - q mod 8, division-ring type, centre, simplicity class, Morita
  class, obstruction taxonomy), obj.tower.tower, dark-matter.imported-eight-towers-mod-8-clock (the residue
  labels towers, not floors). So no predicate built from them separates the floors 8, 256, 2^256 from 4, 8, 128,
  2^127 or from any other floors. This is a stored theorem, and it is the reason behind "nothing stored
  selects a rule": a selector would have to be a predicate on the floor index itself.
- Stored predicates on the floor index found by the audit: the pair count j and state count 2^j
  (tower.witt-index-quantum-capacity); the parity condition k not congruent to 2 mod 4 for a symmetric
  invariant form (the stored second-rule result itself); the base three as a complex count
  (standard-model.pair-count-dimension); the five modes of a composite's slot and pair system
  (standard-model.slot-module-hypothesis); "further rungs arise one per shadow wall"
  (tower.answers-iteration-question), which ties the floor index to a count of walls, a datum of the solution.
  Neither sequence is characterised by any of these; both pass over the floor five, the one floor above the
  base at which the store holds specific structure.
- Limits: 78 of the 93 entities were not read beyond the pattern; the statement is ARGUED on that list. A proof
  on a stated scope would be: for each stored predicate P on j, compute {j : P(j)} against both sequences. I
  did not file it: it would be a list of non-coincidences, and the rigidity theorem already carries the content.

### 4.4 The selection claim (step 4): stated; one line PROVED, the rest ARGUED; no entity
As a statement about automorphism structures: for the hierarchy C^a (x) C^b (a, b >= 2) the automorphism
algebra is su(a) + su(b) + u(1), of dimension a^2 + b^2 - 1 (the stored cases: 12 at (2,3), 17 at (3,3),
standard-model.gauge-algebra-minimal-massive-composite). It is isomorphic to the Standard Model's exactly for
{a, b} = {2, 3}: a^2 + b^2 = 13 has that one solution in whole numbers >= 1, and (1, b) has no second simple
factor. PROVED (elementary; transport-absent). So "matter of the observed kind exists only at the minimal
massive level" is true as a statement about these algebras, and "near the base case" means "at the base case".
What it does not give: anything about N. By the entity's clause (i) the level, the gauge algebra, the couplings
and every tree mass ratio are the same in every member of the family, for every N and every whole horizon
count; so a selection of descents by their automorphism structure selects the level and leaves the horizon
count free. "A count of order 10^122 is typical of descents near the base case" has no content on the stored
structure: it needs a measure over N, and the one the promotion names is flat in the promoted function of the
norm (synthesis.promoted-norm-one-global-pair (v)). REFUTED as a route to N on the audited relations (argued,
resting on the entity); the claim about algebras stands.

### 4.5 How the six conjectured claims could be restated if the result stands (for Leon)
1. standard-model.what, clause (ii): replace "a parameter of the laws or a state-count according to an open
   choice" by "defined from the frozen point's norm, N is free on the audited relations jointly with the level
   and the Majorana scale (the new result); under the promotion it is initial data"; add that the count moves
   as N^2 and that the store's own definition of the horizon modes makes it the size of a finite set.
2. standard-model.why-large, clause (v): cite the new result in place of "argued there on a pattern search":
   "proved for the 31 relations of the table and the relations with a sum, argued for the store on a
   mechanical audit of stated scope"; clause (i): give the reason no rule is selected (the stored invariants of
   a floor are the same on every floor, so a selector must be a predicate on the floor index, and none stored
   characterises either sequence; argued); clause (iii): state the selection as the algebra statement of 4.4
   and say it fixes the level and not the count.
3. standard-model.one-number-explain: keep; add that the two smallness problems are N^-2 by the definition of
   N, that N, xi G and the Majorana scale are jointly free on the audited relations, and that the value of the
   rung potential at its vacuum is a further number unless hypothesis (V0) holds (with NB's result).
4. standard-model.largeness-number-universes-boundary-modes: keep; add the weight -2 of the count under the
   rescaling and the whole-number remark.
5. programme.n-parameter-of-the-laws: add that the promoted reading is realised with the rung sector
   included: at kappa = 0 and under (V0) the members of the family are solutions of one action (constants
   G, g, g', xi, w0), N being constant on each.
6. refuted.the-number-n-is-a-mystery-of-largeness: stays conjectured and open; its text can now say that
   nothing in the audited set fixes or bounds N, the one bound found (N^2 >= 508/(45 pi)) being of order one
   and under hypotheses that are not premises. Its id still says "refuted"; a rename is the maintainer's.

### 4.6 Notes for the siblings
- NB: your one-liner says "at fixed constants of the action they agree at one norm at most". That holds when
  the added invariant varies along the family (kappa or w1 nonzero). For a constant added invariant
  (W = w0, kappa = 0) the vacuum value has no H in it, so at fixed constants the two rates agree at every norm
  (w0 = -V_D*) or at none. My clause (iii) states and checks the kappa = 0 case; please qualify the sentence.
  Your result is cited in my extraction note as "a result filed alongside this one", not as a premise.
- SA: work/NA/postulate_sorting.md has all 74 postulates sorted, with the nine that say something about the
  deposit and what each says by its own text.

### 4.7 What failed or was not done
- No product grid of four models with rational frames: the search (integer frames, H up to 1500) found none;
  three models (two sides of the grid) are exhibited and the fourth corner exists by clause (i).
- The 661 candidate sentences were not read one by one; proofs and technical levels were not read.
- The sorting of formulas into classes is by heuristic rules between four of the seven classes.
- No literature was fetched; everything cited is from memory and flagged.
- Steps 3 and 4 of the route are argued in this file, not filed.

## Unexpected links
- To problem E (Einstein's equations from the field theory). The freedom of N rests on the frame equation
  holding on the de Sitter field with no source, which needs the rung potential to vanish at its vacuum
  (hypothesis (V0)). Whether the vacuum value of a matter potential IS a source is the whole-stress clause of
  op.einstein-from-the-field-theory: condition (C) of the stored reduction (a conserved stress map as the whole
  source). If (C) holds for the rung field, the registered N of the record depends on the constant of the
  potential; if the trace part of the vacuum stress were not a source, (V0) would not be needed. So problem E
  decides how many continuous inputs the register holds. The stored result
  synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel
  is where the two meet (not read by me beyond its title).
- To problem S (the primordial spectrum). (a) The sorting of postulates: none of the nine postulates about the
  deposit names its two-point function on a band (see postulate_sorting.md). (b) The stored thermal-holographic
  amplitude at the frozen point's temperature is P_Phi = 2 lambda/(pi N^2): it is in my table with weight +2,
  so any mechanism whose amplitude is a function of N alone gives 10^-122 and any mechanism that matched A_s
  through N would be a relation fixing N, which the audit would have listed; none is stored. (c) The anomaly
  bound N^2 >= 508/(45 pi) uses the same coefficient alpha = 127/(720 pi^2) (Euler weight 1016) as SB's lead on
  cancelling the anomaly: if added content cancels the Euler weight, alpha = 0 and the bound disappears.
- The horizon modes' stored definition is "the construction of the tower with one plane per mode", so |J| is
  literally a floor index of a split tower; the counting rules' levels are floor indices too. The stored
  bracket 2^407 < |J| < 2^408 then says the horizon's floor is not a level of either rule (NB's integrality
  lead tests this exactly).
- The tie D with R1 and R2 ("one quantum per de Sitter ball", argued in the note of
  dark-matter.d-democracy-total-mass) relates the dark towers' densities to Lambda with no G; it is homogeneous
  under the rescaling when the deposited densities move, and is one of the few places where a matter datum is
  tied to Lambda at all.

## Proposed text for the open-problem record
op.the-number-n, status: partial (was open).
Add to "known": "(30 November.) Freedom on a stated scope. A mechanical audit of every stored text in which
Lambda, H, G, M_P, N or a horizon count occurs (748 of 2477 entities; all 74 postulates sorted; 1685 formulas)
yields a table of 31 monomial relations and four kinds of relation with a sum; all hold on a family of de
Sitter fields with the pure D-term rung vacuum on which N, the level xi G and the Majorana scale vary
independently, given that one constant makes the vacuum source-free
(\claimref{synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g}; proved for the
listed relations, argued for the store on the audit, whose limits are stated there). Three stored formulas
fail the rescaling and each is stored as excluded, failed or conditional. With Lambda restored the
anomaly-corrected equation gives N^2 >= 508/(45 pi) under its hypotheses and no value. The stored definition
of the horizon modes makes the count the size of a finite set; if the count theorem is taken exactly, N is free
on a discrete set. No stored invariant of a floor depends on the floor, so a selector of a counting rule would
be a predicate on the floor index, and none stored characterises either rule's sequence (argued)."
Replace the attack items "Freedom" and "Freedom by two models, for N and v/H together" by: "Done on the stated
scope (30 November). Left: relations stated in words alone, proofs, and joint consequences of two stored
statements; one such consequence is known, the vacuum value of the rung potential as a source of the frame
equation, which the freedom result takes as hypothesis (V0)." Keep the counting-rule item, with: "the stored
invariants are floor-independent (\claimref{tower.rigidity-clock-frozen}); what is left is to compute, for
each stored predicate on the floor index, the floors it selects against both sequences." Keep the selection
item, with: "as a statement about automorphism algebras it holds at the base case only and fixes the level, not
the count." Add: "The whole-number reading: decide whether the horizon count is the size of a finite set
exactly."
op.rung-unit: add to "known" that the level is free jointly with N and the Majorana scale on the audited
relations (the same result, clause (ii)).

## Decisions for Leon
1. Which rate Premise (N) registers. Its text defines N from the frozen point's norm and takes the value from
   the record; these are one number only if the rung potential vanishes at its vacuum. Options: name (V0) in
   the premise; or register the constant of the potential as a further continuous input; or register N_dS and
   make the norm derived. (With NB's result.)
2. Whether the six conjectured claims are restated as in 4.5.
3. Whether the horizon count is a whole number. The stored object makes it the size of a finite set; no stored
   statement draws the consequence. If adopted, N is registered on the set N^2 = n ln 2/pi (capacity
   convention) and the one-nat convention cannot be held with it exactly.
4. Whether the freedom result supersedes the pattern-search clause of
   synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations (its clause (iii) and its extraction
   note's audit), a corrected version of that entity being the maintainer's to file.
5. Whether to open the residual audit (sentences, proofs, joint consequences) as an attack item, or accept the
   stated scope as the settlement of the negative clause for relations; the counting-rule half stays argued.
6. Whether hypothesis (V0) and the pure D-term branch (kappa = 0, m_h = M_Z, excluded by the record) are
   acceptable as the models of record for an independence statement; with the stored kappa N^2 the constant
   must move with H, so the family is then not at fixed constants of the action.
7. Literature: Starobinsky 1980 (the anomaly-driven de Sitter root), Lindemann 1882 (transcendence of pi and
   of ln 2), Buckingham 1914 (monomial relations and changes of unit) are cited from memory and not read; none
   is a premise.
8. Maintainer-only items not done: no postulate, imported entity or assumes edge was created; (V0) is local.
