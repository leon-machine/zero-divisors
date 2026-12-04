# Attack WA (constructive), cluster W: the weights and the count

Run 2026-12-04-known-solutions. Targets: op.residue-killing-weights, op.counted-mode-energy.
Status of this file: routes and kill conditions written BEFORE any computation (first version); kept current below.

## Orientation (direct lookups, nothing recomputed)

- (Q) `singularity.q-joint-quasi-freeness-s-wave` v4: content is the weight clause alone, "the phase flow of the
  s-wave array at Killing time 2 pi/kappa acts as the grading" (weights kappa(k + 1/2), k in Z).
- `synthesis.split-of-q-under-the-edge-premise-and-the-window-reading` v1: (ii) the numbers kappa(k + 1/2), k >= 0,
  are the relaxation rates of the exterior state (Fourier modes on circles of imaginary Killing time at positive real
  offset); (iii) read as real weights for all times they give the filled sea; (iv) the weight clause is the pair
  (recurrence length of REAL Killing time, sign) = (2 pi/kappa, -1); (v) independence.
- `synthesis.half-integer-weight-array-carries-half-ln2` v?: one array carries (1/2) ln 2 (theta identities); the
  remark that the weights are the fermionic Matsubara frequencies and R_{2 pi} = -1
  (`state-selection.where-fermi-dirac-comes`).
- `synthesis.imported-wald-noether-charge-entropy` v3 (first law, local formula, A/4G for Einstein-Hilbert).
- `synthesis.quarter-from-temperature`, `synthesis.hole-mass-is-ground-energy-label`,
  `synthesis.central-label-carries-mass-at-zero-weight`, `synthesis.residue-from-mode-entropy`,
  `synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping`.

## Problem 1: op.residue-killing-weights (the weights; the count unit)

### Routes
R1 (the record's own, standard side): the Euclidean mode decomposition of a KMS state. For a state KMS at beta of a
   flow commuting with the grading, the imaginary-time-ordered function of odd elements is beta-antiperiodic, so its
   frequencies are (2 pi/beta)(k + 1/2), k in Z. Delivers: an object that carries kappa(k + 1/2), all k, each once,
   as a theorem (given (H_E), or given any Gibbs state at beta = 2 pi/kappa). Needs: only the KMS relation and the
   CAR. Fails if: the object is not the array the dependants use (W1).
R2 (another subject: the twist-integral and window results): the array as the crossed channel of the thermal torus.
   The Euclidean spectrum of an array A(delta, r) is the lattice coset (kappa/r)(Z + delta) + I_4 kappa(Z + 1/2).
   Delivers: the weight clause as a symmetry statement (the quarter turn) relating the real weights to the theorem of
   R1. Needs: nothing new. Fails if: it is only a rewording of the stored "fixed point of the exchange of periods".
R3 (my own): the determinant. One mode of real weight w has the whole tower as its Euclidean spectrum, and
   2 cosh(beta w/2) = 2 prod (1 + w^2/nu_k^2). Delivers: the standard carrier of ONE copy of the weights is ONE
   mode, entropy s(beta w) <= ln 2; so in the standard reading the registered ln 2 is one zero-weight mode, not two
   arrays. Needs: Euler's product (classical). Fails if: nothing forces either reading.
R4 (the count from the standard entropy): Wald (stored Fact) or the Gibbons-Hawking action. Delivers: A/4 as a
   theorem of the Lagrangian, independent of the matter content. Expected: this cannot fix the count unit (species
   independence), which would be a proof that the standard entropy does not give "two arrays".

### Choice
R1 + R2 + R3 as one entity (they are one computation: the Fourier coefficient 1/(w - I_4 nu_k)), R4 with problem 2.

### Kill conditions (registered before computing)
- W1 (the run's): the standard object carrying the weights is not the one the dependants use. Test: does the
  theorem of R1 constrain (delta, r) of the array whose Gibbs entropy the count uses? If the Euclidean frequencies
  are kappa(Z + 1/2) for EVERY (delta, r), W1 fires, and the result is the exact statement of what the weight clause
  adds (R2).
- W2 (mine): if the Fourier coefficient at some nu_k vanishes for some real weight, "each once" is false.
- W3 (mine, on R4): if Wald's entropy or the Euclidean action depends on the number of arrays per light ray, the
  count unit could follow; if it does not, the unit is not derivable from the standard entropy and the answer to the
  run's second question is no.

## Problem 2: op.counted-mode-energy (the label's energy function)

### Routes
E1 (the record's): identify the label with a horizon charge of Smarr-Komar type. With Wald's first law as a stored
   imported Fact this is a derivation from the field equations and the Lagrangian, not from the area law assumed.
   Delivers: mu(m) forced by Wald (a), (b) and the unit entropy; M = 2 T S_W. Fails if: it is only Smarr rewritten
   with no gain over `synthesis.quarter-from-temperature` (say so).
E2 (Euclidean): Gibbons-Hawking action I = beta M/2 as the label's partition function (import after verification).
E3 (the record's item 2): follow the window between crossings. Not attempted here (not a standard-solution route).

### Choice
E1, with E2 as an import if the source is confirmed. Kill condition W4: the first law of the stored Wald Fact does
not determine mu without the area law as a separate hypothesis (then the label's function is still the area law
written backwards and nothing is filed for this problem).

(Results follow below as they are established.)

## Continuation (second WA agent, same day; the first stopped at its usage limit after writing the routes above)

Nothing had been computed or filed; work/WA was empty. Read since: the split of (Q) (its clauses (ii) to (iv)
already give the numbers kappa(k+1/2) as the exterior state's imaginary-time frequencies and the weight clause as
the pair (2 pi/kappa, -1)), (Q) v4, the half-ln2 result, the Hurwitz and Wald Facts, attack-WB.md (routes only).

### Refined plan (before computing)
One derived entity for op.residue-killing-weights, proved, transport-absent, no new import:
 (i)   Matsubara expansion of ONE mode of any real weight w in its KMS state at beta (from KMS + CAR alone):
       the imaginary-time function is beta-antiperiodic; on the circle of length 2 beta only the frequencies
       nu_n = (2 pi/beta)(n + 1/2), n in Z, occur, each with coefficient 2/(w - I_4 nu_n), never zero (W2 test).
 (ii)  So every array A(delta, r) (and (Q) v2) has the Matsubara set kappa(Z + 1/2) at beta = 2 pi/kappa, while its
       Gibbs entropy depends on the real weights: A(0,1) has S >= ln 2 > S(A(1/2,1)) (bound proved, no stored
       value used). W1 test.
 (iii) The weight clause of (Q) v4 (flow at beta = grading) is equivalent to: every real weight is a Matsubara
       frequency of the array's own KMS state; within the affine law, each once, equality of the real spectrum with
       the Matsubara set holds iff (c, d) = (kappa, kappa/2). The weight clause is the real-time copy of the KMS
       antiperiodicity: a definition (self-duality), not a consequence.
 (iv)  Euclidean determinant: zeta-regularised prod_{n>=0} nu_n^2 = 2 for every beta, from the stored Hurwitz Fact
       (zeta(s,1/2) = (2^s - 1) zeta(s), so zeta'(0,1/2) = -(1/2) ln 2 without zeta'(0)); with Euler's product for
       cosh (cited from memory) D(w) = 2 cosh(beta w/2), the symmetric-ordered partition function.
 Reading (argued): the count. Wald's local formula gives A/4G for the Einstein Lagrangian whatever the matter
 content whose Lagrangian has no curvature; the array content enters only via entropy matching. So the standard
 entropy constrains (units per area) x (entropy per unit), not the grouping (W3 expected to fire).
Kill conditions as registered above (W1, W2, W3; W4 for problem 2).

## Results (established)

### Problem 1, op.residue-killing-weights: FILED
Entity `synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy` v1,
status proved, transport-absent. Pins: singularity.two-kms-functionals-sign@7,
synthesis.imported-hurwitz-zeta-values-and-dirichlet-l-functions-as-hurwitz-sums@1. No new import.
Gates (lock 0): tp.lint 0 errors 0 warnings; tp.checkone 6/6 pass; tp.mutants ok (survivors are sample-input
literals only; exact values pinned); check4.py 0 errors, 0 other findings, check result pass.
- (i) proved: one mode of ANY real weight w in its KMS state at beta: imaginary-time function beta-antiperiodic; on
  the circle of length 2 beta coefficient 0 at even frequencies and 2/(w - I_4 nu_n) at nu_n = (2 pi/beta)(n+1/2),
  never zero (W2 NOT fired).
- (ii) proved: at beta = 2 pi/kappa every array (every A(delta, r), and (Q) v2) has the Matsubara set kappa(Z+1/2);
  the Gibbs entropy is not a function of it: S(A(0,1)) >= ln 2 > 2/5 > S(A(1/2,1)) (rigorous bound, no stored value).
  W1 FIRED: the standard object carrying kappa(k+1/2) (the Matsubara dual of imaginary Killing time) is common to every
  array; the dependants use the real weights through the array's Gibbs entropy sum_k s(beta omega_k).
- (iii) proved: the weight clause of (Q) v4 (flow at beta is the grading) <=> every real weight is a Matsubara
  frequency of the array's own KMS state <=> the real-time functions are beta-antiperiodic in real time (the real-time
  copy of the KMS antiperiodicity). Within the affine law: containment iff c = m 2pi/beta, d in (pi/beta)(2Z+1);
  equality of real spectrum and Matsubara set iff (c, d) = (kappa, kappa/2). So the weight clause can be written as a
  DEFINITION (the counted array is the self-dual array: real Killing spectrum = own Matsubara spectrum); it is not a
  theorem of the KMS condition, which every array satisfies.
- (iv) proved: (a) given the stored Hurwitz Fact, zeta-regularised prod nu_n^2 = 2 for every beta (zeta(s,1/2) =
  (2^s - 1) zeta(s), so zeta'(0) is never needed): the Matsubara determinant of a zero-weight mode is Tr 1 = 2,
  entropy ln 2; (b) given Euler's product for cosh (cited from memory; the check brackets it independently),
  D(w) = 2 cosh(beta w/2), the symmetric-ordered partition function.
- Reading (argued): one registered unit ln 2 = one Matsubara tower read as the Euclidean determinant of a zero-weight
  mode, or two copies read as real weights of arrays; the standard solution supplies both readings, chooses neither.
  Wald's local formula is blind to curvature-free matter, so the count unit does not follow (W3 not fired; WB's entity
  synthesis.area-law-repointed-to-the-noether-charge-entropy proves the species independence; my paragraph is the
  argued form and can be replaced by a claimref to it at acceptance).

### Problem 2, op.counted-mode-energy: NOTHING FILED (W4 fired, argued)
Route E1: Wald's first law (a) with the local formula (b) on the Schwarzschild family gives dM = T dS_W, S_W = A/4 with
no free constant, hence M = 2 T S_W (Smarr, by homogeneity) and, IF the registered units carry S_W (entropy matching,
EM), mu(m) = (m ln 2/(4 pi))^{1/2}, the stored 4 pi mu^2 = m ln 2. What changes with the imported Fact: the area law
is a theorem of the Einstein Lagrangian, not a hypothesis. What does not: the link between the label m and M is EM,
which no standard result supplies; so the label's energy function is Wald's entropy read through EM, still not derived
from the boundary modes. This is the repointing that WB files; I file nothing separate (no duplication).
E2 (Gibbons-Hawking action I = beta M/2): not imported (WB could not confirm the section number; prior art only).

## Unexpected links
- singularity.euclidean-section-period (smooth tip iff period 2 pi/kappa) + state-selection.where-fermi-dirac-comes
  (R_{2 pi} = -1) are exactly the standard derivation of the Matsubara set kappa(Z+1/2); now cited in the Reading.
- (iv) ties the registered unit to version 2 of (Q): the zero-weight mode that version 3 removed is the Euclidean
  carrier of one full Matsubara tower with Z = 2.
- The Hurwitz identity zeta(s,1/2) = (2^s - 1) zeta(s) gives scale-free regularised products for antiperiodic towers
  (zeta(0,1/2) = 0); the periodic (bosonic) tower is not scale-free. Possibly useful to the number-theory dictionary.

## Proposed text for the open-problem record (op.residue-killing-weights, append)
"(4 December 2026, the standard solution.) The standard object that carries the numbers kappa(k + 1/2) is the
Matsubara decomposition of a KMS state at the Hawking temperature: for every fermion mode of every real weight the
imaginary-time function is antiperiodic at 2 pi/kappa and contains exactly the frequencies kappa(n + 1/2), each with
nonzero coefficient; so every array has them, whatever its real weights, and they do not fix its Gibbs entropy, which
is what the count uses (\claimref{synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy}
(i), (ii)). The weight clause of (Q) is equivalent to every real weight being a Matsubara frequency of the array's own
KMS state, the real-time copy of the KMS antiperiodicity; within the affine law it says that the array's real Killing
spectrum is its own Matsubara spectrum (clause (iii)). It can therefore be worded as a definition of the counted array,
and it is not a consequence of the KMS condition. The regularised Matsubara determinant of a zero-weight mode is 2 at
every temperature (clause (iv)), so the registered unit ln 2 is one Matsubara tower read as a Euclidean determinant, or
two arrays carrying the same numbers as real weights; the standard solution chooses neither reading. Wald's entropy is
the same for every content of arrays (\claimref{synthesis.area-law-repointed-to-the-noether-charge-entropy}). The
count unit is not derived."

## What would make the target premise a theorem (the maintainer's change, exactly)
Nothing in the standard solution does: the KMS condition gives the Matsubara set to every array (W1). The maintainer
can (a) reword the weight clause of (Q) as the definition 'the counted array is the array whose real Killing spectrum
is its own Matsubara spectrum at the Hawking temperature' (same content, so the status stays postulate, or the clause
moves to obj.* as a definition and the results that use the values cite the definition); a theorem would need a new
principle that forces a thermally occupied subsystem's REAL spectrum to equal its Matsubara set, which no standard
result supplies.

## Decisions for Leon
1. Accept synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy (proved,
   transport-absent, no new import).
2. Whether the weight clause of (Q) is reworded as the self-duality definition of clause (iii) (wording only), and
   whether it moves to a definition (obj.*) so that (Q) loses its last premise content (recommend: reword now, move
   later only if the counting results are re-pinned to the definition).
3. Whether the record takes the Reading's two argued paragraphs (Euclidean reading of the unit; Wald species
   independence, proved by WB's entity) as remarks.
4. Whether to import Euler's product for cosh as a Fact (then clause (iv)(b) is proved from stored material); I did
   not import it (it was not needed for the target and I verified no source for it this session).
5. No imports were made by WA; Matsubara 1955 (title and journal confirmed via a search listing) is prior art only.

## Fix round (RWJ 1)
Applied: OVERSTATED framing restated at every level in the referee's wording (identification, not definition);
(iv)(b) value relabelled computed, no-anomaly sentence proved and checked; kappa := 2 pi/beta; note additions;
Wald paragraph replaced by a citation of the area-law entity (iii); checks 3 and 5 strengthened; float defect in
check 2 fixed. Details in fixes-WA.md. 7/7 checks pass under runcheck.
