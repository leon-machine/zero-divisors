# attack-SB: op.descent-state-and-spectrum, adversarial and novel ("a mechanism from the wall")

Attacker SB, run 2026-11-30-three-biggest. Model: Claude Fable 5.2. Status of this file: kept current; the
section "Pre-registration" was written before any script was run and is not edited afterwards (later
remarks go under "Execution").

## 0. Orientation (direct lookups, no computation)

Read in full: BRIEF.md, RUN.md, conventions, op.descent-state-and-spectrum (known, attack, success), and the
stored results named in the task (trace anomaly at a tame wall; imported Sakharov coefficients, clause (c);
attachment modules; descent-slice constraints; null-surface data and the focusing equation; null-plane data;
Premise (TT); local conversion; red-tilt criterion and ledger), the report and findings of run
2026-11-16-spectrum, ROUTES.md and the report of run 2026-11-24-three-routes with the bridge notes B2, B7 and
attack-H-B's "Unexpected links".

Stored facts the leads rest on:
- Anomaly weights per field, in units of 1/(360 (4 pi)^2): real conformal scalar 3 W^2 - E, Weyl field
  9 W^2 - (11/2) E, gauge vector 36 W^2 - 62 E (trace-anomaly result, clause (ii), computed from the stored
  a_4). Content: 48 Weyl fields, 12 vectors, 8 real scalar components of two doublets: Euler weight 1008
  (1016 with the scalars), Weyl-square weight 864 (888 with the scalars; 296 in units of the channel weights).
- Stored Fact (c): cancelling vacuum energy and both anomaly coefficients by dimension-zero scalars needs
  n_{1/2} = 4 n_1, n'_0 = 3 n_1, n_0 = 0.
- Attachment result (iv): at three generations the L^4 (zero-point) coefficient vanishes only if N_S = 72.
- Slice rule of the problem record: a slice correlator homogeneous of degree -2 Delta gives n_s - 1 = 2 Delta.
- The store holds the Thomas operator (imported, mass.imported-thomas-operator) and assigns an equation to a
  weight through the frozen point (the mass dictionary m^2 = -w(w+3)H^2): second order. A search of the
  store's LaTeX finds no fourth-order scalar equation and no weight-zero scalar field with a conformally
  invariant equation ("Paneitz" occurs only as an author name of the cone classification).
- The rung field's working branch is elementary doublets (standard-model.chain and the Krein-quartet result
  (iv)); its doublets carry xi = 0 at tree level.

## 1. Literature read before use (step 4 of the task)

Read on the web in this session (by a page-summarising fetch of the arXiv PDF or abstract page, so equation
numbers are as extracted, not checked against the typeset PDF by eye):
- L. Boyle and N. Turok, arXiv:2110.06258 (PDF fetched). Eq. (13): n_0 - 2 n_{1/2} + 2 n_1 + 2 n'_0 = 0;
  (16a): n_0 + (11/2) n_{1/2} + 62 n_1 - 28 n'_0 = 0; (16b): n_0 + 3 n_{1/2} + 12 n_1 - 8 n'_0 = 0. Unique
  solution n_{1/2} = 4 n_1, n'_0 = 3 n_1, n_0 = 0: the Higgs doublet cannot be elementary. On the number 36 the
  paper says it has no conclusive answer; its own numerology: one phase per Weyl field less twelve gauge
  phases (48 - 12), or the 36 components of the spin-connection field strength. No representation is
  assigned. Action -(1/2) phi Delta_4 phi, equal-time spectrum 1/(4 k^3) per mode. The shift symmetry
  phi -> phi + chi, box chi = 0, removes local degrees of freedom. The graviton's own contribution is not
  included; the Einstein-Hilbert (quadratic) divergence is not discussed.
- N. Turok and L. Boyle, arXiv:2302.00344 (PDF fetched). The dimension-zero fields enter through their mean
  chi = (1/N_0) sum phi_j, coupled linearly to the trace of the Standard Model plasma (the trace from the
  running of the gauge couplings), rho -> rho (1 + c_chi chi), c_chi = 15 c_beta/(pi^2 N_eff),
  c_beta = (125/108) alpha_Y^2 - (95/72) alpha_2^2 - (49/6) alpha_3^2, N_eff = 106.25 (no Higgs doublet).
  Comoving curvature perturbation R = (1/4) c_chi delta chi; <|R_k|^2> = c_chi^2/(64 k^3 a N_0) (a the anomaly
  coefficient). Tilt n_s - 1 = (2/alpha) beta_alpha = -7 alpha_3/pi with alpha_3 taken at the Planck scale
  (0.0189), giving 0.958; amplitude (12.9 +- 4.5) x 10^-10. Two assumptions that the paper itself calls
  unverified: the running factor depends on the spatial wavelength at which the field couples to the plasma,
  and the Planck-scale expressions extend to observed scales with a constant index. So the orchestrator's
  recollection is right in outline; "amplitude and tilt from Standard Model couplings" holds only under those
  two assumptions, and the coupling coefficient d = -1/N_0 is a further posit.
- N. Turok and L. Boyle, arXiv:2210.01142: abstract page only. Gravitational entropy of the analytic
  Friedmann solution in imaginary conformal time; the abstract does not mention dimension-zero fields. Not
  used below.
- P. McFadden and K. Skenderis, arXiv:0907.5542 (PDF fetched). Eq. (16): Delta_S^2 = -q^3/(16 pi^2 Im B(-iq)),
  Delta_T^2 = -2 q^3/(pi^2 Im A(-iq)); A, B the transverse-traceless and trace coefficients of the stress
  two-point function of a THREE-dimensional large-N theory; per minimally coupled scalar or vector
  A = B = N^2 q^3/256; conformally coupled scalars and massless fermions have B = 0; N of order 10^4 is
  needed for the amplitude; the tilt is fitted through g_eff^2, not predicted.
- I. Antoniadis, P. Mazur and E. Mottola, arXiv:astro-ph/9611208: abstract page only (the conformal factor
  with the anomaly-induced fourth-order action; index greater than one). Prior art for the "one weight-zero
  field the content already has" variant below. The formulas I use for it are derived here, not taken from
  the paper.
From memory, not read: Eastwood and Singer 1985 (the conformally invariant gauge condition, whose residual
parameter obeys the fourth-order equation); Fradkin and Tseytlin (the weights -28, -8 of the fourth-order
scalar); the factorisation of the fourth-order operator on Einstein fields. None is used as a premise.

## 2. Routes considered

R1 (RUN.md lead 1, the problem's "added content that cancels the Euler weight"). Weight-zero scalars with a
   fourth-order equation: (a) the count; (b) a stored source of the fields; (c) amplitude and tilt.
   Delivers: a scale-invariant slice correlator with no horizon exit, outside the scope of the stored
   "reads as the vacuum" theorem (which covers the unitary series; weight zero with a fourth-order equation
   is outside it) and outside (HD) (the two-point function is logarithmic, not of Hadamard form).
   Needs: a whole number of fields from a stored structure; a stored coupling to the deposit; no chosen number.
   Fails if: the count is not whole for the stored content, or no stored structure gives the fields, or the
   amplitude needs a posited coupling.
R1' (my own variant of R1). The one weight-zero variable the stored content has without any addition: the
   conformal factor of the gravitational field. Given hypotheses (A) and (E) of the stored trace-anomaly
   result, the Weyl-flat field equation contains the anomalous term, of fourth order in the conformal factor,
   with coefficient the stored Euler weight. Delivers, if read as a quantum variable: a scale-invariant
   spectrum whose amplitude is a pure number fixed by the Euler weight, with nothing chosen. Fails if that
   number misses A_s (kill S3), and it is one variable of the gravitational field beyond first order, which
   (TT) does not grant.
R2 (RUN.md lead 2). The vacuum of the (TT) pair acting through the focusing equation at second order.
   Delivers: an expansion perturbation with no chosen number. Fails if white or blue (kill S4), or if the
   premise's scope (first order, no state selected) does not reach it.
R3 (RUN.md lead 3, route 2b). The spectrum as a response (McFadden and Skenderis). Fails if the count the
   amplitude needs matches no stored count.
R4 (from another subject: the mass subject's tractor calculus). The Thomas operator on weight zero: does the
   store's own calculus produce the fourth-order equation without a scale? This is a technique for R1(b), not
   a route of its own.
R5 (adversarial, RUN.md item 4). Attack SA's two models: find the stored premise they violate.

## 3. Choice

R1 first, in the order (a), (b), (c), because (a) is arithmetic on stored weights and (b) is a finite list of
stored structures: each can end the route in one step. Then R3 (one count against one number), then R2 (a
degree count and the stored Hermite-rank theorem), then R1' (it needs R1's formulas), then R5 once SA's
findings file exists. Reason for the order: fastest kill first, as the task asks.

## 4. Pre-registration (written before computing; not edited afterwards)

What would count as a mechanism: a stored structure (no new content premise) that supplies fields or
variables whose slice correlator has a computed index, AND an amplitude or a running from the same structure
with no further chosen number, both fixed in this file before the stored record's A_s and n_s are looked up.
What would not count: an index match alone (standing rule of the problem record); a count that equals 36 by
dimension only; a mechanism that needs a posited coupling (such as d = -1/N_0), a posited state, or a content
premise the store does not hold; a published mechanism restated with the store's numbers.

Kill conditions (RUN.md S1 to S4, with my refinements):
- K-a (S2, first half). For the stored Weyl and vector counts (48, 12) and n_0 real scalars of weight one,
  the two anomaly weights vanish with a whole number n' of weight-zero scalars for some n_0 only. If the
  stored n_0 = 8 is not among them, R1 is dead on the working branch (elementary doublets) and can live only
  on a branch with no elementary scalar. Prediction before computing: n' = 36 exactly at n_0 = 0 and nowhere
  else (the two conditions differ by 720 = 20 n').
- K-b (S2, second half). A candidate structure passes only if its elements are (1) invariant under the
  Lorentz bivectors (scalars, not components of a vector or bivector field), (2) of dilation weight zero,
  (3) thirty-six in number with no choice, (4) carry in the store's terms an equation of fourth order.
  Candidates fixed now: (b1) the part of Cl(2,4) odd under reversion (dimension 36 = 15 + 20 + 1);
  (b2) the standard tractor module (vectors of Cl(2,4)) and the conformal-spinor module; (b3) the families
  sector's face modes; (b4) phases of the 48 Weyl components less the 12 gauge phases (Boyle and Turok's own
  reading); (b5) three copies of the gauge algebra, one per separate generation module (my reading,
  36 = 3 x 12). (b1), (b2) are decided by exact algebra: count the elements commuting with the six Lorentz
  bivectors and with E = e_+ e_-. Prediction: (b1) fails (1) (most of its elements are not Lorentz
  scalars). (b3) to (b5) are decided by whether the store holds the fields with a weight and an equation.
- K-c (S3). Only if K-b is survived: the prediction is the pair (A_s, n_s) computed from stored couplings.
  If the route reaches here only by importing Turok and Boyle's two unverified assumptions and their
  coupling d, it does not count (see "what would not count").
- K-R1' (S3). Fixed now, before any lookup of the stored record: with the anomaly-induced quadratic action of
  the conformal factor sigma on the flat chart normalised as Gamma = -(Q^2/(16 pi^2)) integral (box sigma)^2,
  Q^2 = (Euler weight)/180, the equal-time spectrum is P(k) = 2 pi^2/(Q^2 k^3), Delta^2_sigma = 1/Q^2, and
  with R = sigma/2 on the radiation field (the stored slice formula, to be checked), Delta^2_R = 1/(4 Q^2):
  for the stored weights 1008 or 1016 this is 45/1008 or 45/1016, about 0.044, index 0. (The normalisation
  Q^2 = weight/180 is to be derived from the stored alpha, not recalled; if my derivation gives another
  factor the prediction is 1/(4 Q^2) with the derived Q^2.) The route dies if this misses the stored A_s by
  more than a factor of ten. I expect it to die: the order of magnitude of A_s (about 2 x 10^-9) is common
  knowledge, so this prediction is not blind in order of magnitude; it is blind in that nothing is tuned.
- K-R3. The count N^2 n_B needed by the published formula is 16/(pi^2 A_s) per minimally coupled species
  (from Delta_S^2 = 16/(pi^2 N^2 n_B)). The route ends if no stored count (8, 48, 12, 207, 296, 888, 1008,
  1016, or a stored tower count) is within a factor of ten of it. Also to be stated: the published formula is
  for a three-dimensional theory, and conformal content has B = 0.
- K-R2 (S4). The expansion sourced at second order by the vacuum of the (TT) pair is a quadratic functional
  of a Gaussian field. If its slice correlator falls faster than the third power of the separation, the
  stored Hermite-rank theorem gives an index of 3 or more: white or blue, dead. Also dead if the mean is
  fixed to zero by Poincare invariance and the premise's scope (first order, no state) does not cover the
  second-order source.
- K-R5. SA's two models are refuted only by a stored premise or stored theorem they violate, named by id.

What I will file: at most one entity, and only if exact results of independent interest come out (the count
theorem with the exact algebra of K-b). A dead lead with no exact content is recorded here only.

## 5. Execution

Scratch scripts: work/SB/k_a_count.py, k_b_algebra.py, k_cov.py (exact arithmetic, GA.py). Labels:
proved / computed / argued / conjectured.

### 5.1 R1(a), the count. K-a FIRED on the working branch (S2, first half). [proved, arithmetic]
- Weights of a weight-zero scalar with the fourth-order operator, from the stored Fact (c) and the stored
  weights of the other spins: Euler -28, Weyl-square -8 (in units of the scalar's), zero-point +2. They agree
  with Boyle and Turok's Eqs. (13), (16a), (16b) as read.
- Stored Weyl and vector counts (48, 12): Euler weight 1008, Weyl-square weight 288. With n_0 real scalars of
  weight minus one the two weights ask for (1008 + n_0)/28 and (288 + n_0)/8 weight-zero scalars. The
  difference of the two conditions does not contain n_0: 720 = 20 n'. So both vanish exactly at n' = 36,
  n_0 = 0, and at no other n_0.
- Stored content with the eight components of the two elementary doublets: 254/7 against 37. No whole number.
- Stronger: with n_0 fixed and nonzero, the three conditions (two anomaly weights, zero-point) have no
  solution in (Weyl fields, vectors, weight-zero scalars) at all, whole or not: the coefficient matrix has
  rank two and the scalar's column is outside its image. One elementary scalar of weight minus one obstructs
  the triple cancellation whatever the gauge algebra and the fermions.
- The Euler weight alone (which is all the tame wall needs, the Weyl part being zero on the fields of the
  stored anomaly result): 1016 = 8 x 127 is not a multiple of 28. On the working branch the option "added
  content that cancels the Euler weight" of the problem record cannot be met by weight-zero scalars alone.
  The stored sentence "needs thirty-six dimension-zero scalars, which the content does not have" understates
  it: thirty-six cancel 1008, not 1016, and the count 1016 holds on fields of zero scalar curvature whatever
  the doublets' curvature coupling (stored).
- What it says about the working branch: R1 lives only where the rung field is not an elementary field of
  weight minus one (Boyle and Turok's own conclusion for the Higgs doublet). The store records the rung field
  as the elementary linear field with two doublets (standard-model.chain, the Krein-quartet result (iv)).

### 5.2 R1(b), a stored source of the fields. K-b FIRED (S2, second half).
- (b1) [proved, exact algebra] In Cl(2,4) the elements commuting with the six Lorentz bivectors and with
  E = e_+ e_- are span{1, I_4, E, I_4 E}: dimension 4 (the kernel of the joint commutator map on the 64
  dimensions). The part odd under reversion has dimension 36 = 15 + 20 + 1 and contains two of them, E and
  I_6 = I_4 E. The other 34 are: 6 Lorentz bivectors, 8 = 2 x 4 vectors of weight +-1, 4 trivectors (a
  pseudovector), 12 = 2 x 6 bivectors of weight +-1, 4 = a vector times E. So the part odd under reversion,
  read as the components of one field with values in the algebra, gives two Lorentz scalars of weight zero,
  not thirty-six. Fails criterion (1). Dead as predicted.
- (b2) [proved] The vector module: the Lorentz-invariant vectors are e_+, e_- (the plane of n_0, n_inf), of
  weights +-1 under E; none of weight zero. The conformal-spinor module has no Lorentz-invariant element
  (it is two Weyl spinors). Dead.
- (b3) [lookup] The face modes are six bosonic modes of the families sector, an internal space, not fields
  on spacetime with a weight and an equation; six, not thirty-six (36 is the real dimension of the Hermitian
  forms on a six-dimensional space, a count by dimension only). Fails (3), (4). Dead.
- (b4), (b5) [lookup] 48 - 12 phases (Boyle and Turok's own reading) and 3 x 12 (one copy of the gauge
  algebra per separate generation module): both give 36 = n_{1/2} - n_1 = 3 n_1 by construction, since
  n_{1/2} = 4 n_1. The store holds neither set as fields: no stored entity gives the phases of the Weyl
  components, or a group-valued frame per generation, a weight and an equation. A count by dimension only:
  numerology under the standing rule. Recorded as conjectured readings, not pursued.
- R4 (technique) [proved on the flat chart; computed for the tractor form]. What the store's own calculus
  says about weight zero: (1) for the special conformal generator K on scalars of scaling dimension
  Delta = -w, box^j K^(Delta) - K^(Delta + 2j) box^j = 4 j (Delta + j - 2) d_b box^(j-1) (verified for
  j = 1, 2, 3 on a generic sextic; derived by hand for all j). So among the translation- and Lorentz-
  invariant operators (polynomials in box) the conformally covariant ones on weight zero are the identity and
  box^2, and box is covariant on weight minus one only. Weight zero with no scale forces fourth order.
  (This is covariance under the conformal maps of flat spacetime; the extension of the operator to
  gravitational fields, under which the conformal factor of a Weyl-flat field drops out, is cited.)
  (2) The stored Thomas operator on a density of weight zero is D sigma = (0, 2 grad sigma, -box sigma), of
  weight -1, and applied again (tractor-coupled form) gives D D sigma = (box^2 sigma) n_0 (x) n_0 on the flat
  chart. With the frozen point (a scale) contracted in, I . D sigma = -box sigma is the second-order
  equation of the stored mass dictionary at w = 0. So in the store's terms: the second-order equation of a
  weight-zero scalar uses the frozen point; without it the equation is the fourth-order one. The store holds
  no field obeying the latter.
- Outcome of (b): no stored structure supplies thirty-six weight-zero Lorentz scalars with a fourth-order
  equation. S2 fired in both halves. (c) is not reached.
- For the record, had (b) survived, (c) would not have counted as it stands in the literature: the amplitude
  needs the posited coupling d = -1/N_0 of the mean field to the plasma's trace and the two assumptions the
  authors call unverified; the tilt -7 alpha_3/pi needs alpha_3 at the Planck scale (the store holds the
  running, so that number is available), and is an index only.

### 5.3 A by-product on the stored regulator. [proved for the polynomial counts and sums; the identification
of degree with conformal energy cited]
- The homogeneous polynomial solutions of box^2 phi = 0 of degree n number 2 n^2 + 2 (1 at n = 0), against
  (n + 1)^2 for box phi = 0 (exact ranks, n <= 6; in general C(n+3,3) - C(n-1,3)). With energy = degree - w
  (the rule under which the stored scalar module has energies k = n + 1 of multiplicity k^2) the weight-zero
  module has energies k - 1 and k + 1 of multiplicity k^2.
- Its regulated zero-point sum is exactly twice the scalar module's plus sum_k k f(k/L): an L^4 coefficient
  twice a scalar's (this is the zero-point weight 2 of Boyle and Turok's Eq. (13), now from the store's own
  regulator: the stored "N_S = 72" of the attachment result (iv) is 2 x 36), and an L^2 coefficient
  + int x f per module where the scalar module has none.
- So with the content (12 vectors, 48 Weyl fields, 36 weight-zero modules) the stored L^4 coefficient is 0
  and the stored L^2 coefficient is +36 int x f: the cancellation that the stored attachment result finds at
  three generations is lost. The four conditions together (two anomaly weights, L^4, L^2) have only the
  solution with no weight-zero scalar. The stored caution applies: the L^2 order is read as the induced
  Einstein-Hilbert term only under a hypothesis, and the store holds that this coefficient is regulator
  dependent (the Krein-quartet result). Under the other stored regulator the weight-zero operator factorises
  on Einstein fields into a minimal and a conformal scalar operator (from memory, not checked), weight +1
  per field, +36 in all: nonzero in both. Boyle and Turok do not discuss this divergence (checked in the
  fetch of arXiv:2110.06258).

### 5.4 R1', the one weight-zero variable the content already has. K-R1' FIRED (S3), and the route has a
free number.
- [proved, exact series identity on the Robertson-Walker field in conformal time, s = log a, a prime the
  derivative in conformal time] a^4 E = 8 d(s'^3)/d eta, a^4 box R = 6 s^(4) - 36 s'^2 s'',
  a^4 (E + (2/3) box R) = 4 s^(4). So the stored trace alpha E + b box R of hypothesis (A) is, at
  b = (2/3) alpha in the store's sign, exactly 4 alpha s^(4)/a^4: the fourth-order operator of a weight-zero
  variable applied to log a, with coefficient the stored Euler weight. The stored condition
  2 alpha p^2 = 3 b (2p - 1) for power laws is reproduced by the identity.
- Correction to the pre-registration. The term of the trace linear in s is 6 b s^(4): it comes from box R
  alone (E is a total derivative, cubic in s'). So the quadratic form of a fluctuation of the conformal
  factor about the flat field is 3 b (box sigma)^2, set by the coefficient b that the stored Fact (d) and
  hypothesis (A) leave FREE, not by the Euler weight. The pre-registered normalisation Q^2 = weight/180 is
  the value at b = (2/3) alpha only. In general Delta^2_sigma = 1/(48 pi^2 b) and, with zeta = sigma/2 from
  the stored slice formula on the data (psi, delta, u) = (-sigma, -2 sigma, sigma/2) (these follow from the
  stored constraints for a static rescaling outside the Hubble length), Delta^2_zeta = 1/(192 pi^2 b).
- [computed, given (A), (E), b = (2/3) alpha, and the further hypothesis (Q) that the conformal factor
  carries the Gaussian state of that quadratic form, which the store does not hold: (TT) grants states on
  the two transverse trace-free directions at first order and on nothing else] Delta^2_zeta = 45/1016 (or
  5/112 without the doublets), about 0.044, at index 0 inside the Hubble length. Against the stored record
  A_s = (2.100 +- 0.030) x 10^-9, looked up after the prediction was fixed: too large by a factor between
  2.0 x 10^7 and 2.2 x 10^7. S3 fired.
- With b free the amplitude is a fit: A_s at b about 2.5 x 10^5 (b/alpha about 1.4 x 10^7). That is the
  square-of-R coefficient of Starobinsky's model without the e-folds (attack-H-B of 24 November,
  unexpected link 3, noted the same coefficient): a one-parameter family that reaches the amplitude with
  certainty, which the standing rule gives no weight.
- Not a mechanism on three counts: a chosen number (b); at the one scheme-fixed value a miss by 2 x 10^7;
  and hypothesis (Q) is outside (TT). Outside the Hubble length the fluctuation equation has the lower-order
  terms in alpha and the Einstein term, so even the index 0 is not established on the observed band.
- Prior art: Antoniadis, Mazur and Mottola (abstract only read) take the same variable with the same action
  and obtain an index above one from its anomalous dimension.

### 5.5 R3, the response route. K-R3 FIRED. [computed from the published formula as read]
- McFadden and Skenderis, Eq. (16): Delta_S^2 = -q^3/(16 pi^2 Im B(-iq)); per minimally coupled scalar or
  vector of a three-dimensional large-N theory B = N^2 q^3/256, so Delta_S^2 = 16/(pi^2 N^2 n_B) and the
  count needed is N^2 n_B = 16/(pi^2 A_s), between 7.6 x 10^8 and 7.9 x 10^8 for the stored A_s.
- Stored counts: 8, 12, 48, 207, 296, 888, 1008, 1016 are short by factors from 7.6 x 10^5 (1016) to
  9.7 x 10^7 (8). The stored tower counts (256, 2^127, 2^256) and the horizon count miss by more in the other
  direction or are not counts of fields. No stored count is within a factor of ten.
- Two further points from the reading. (1) The formula is for a three-dimensional theory; the stored content
  is four-dimensional fields, whose stress two-point function goes as q^4 log q, not q^3. (2) Conformal
  content has B = 0 (stated in the paper for conformally coupled scalars and massless fermions): the scalar
  spectrum comes from the trace part, and the flagged count 296 is the weight of the transverse trace-free
  part (the stored channel weights), which would enter the tensor spectrum. The trace part of the stored
  content is the eight doublet components at xi = 0 and the anomaly.
- The four-dimensional form of the response route is R1': the response of four-dimensional conformal
  content induces a fourth-order quadratic form for the dimensionless gravitational variables, the
  conformal factor among them, with amplitude one over a count. Same miss.

### 5.6 R2, the vacuum of the (TT) pair through the focusing equation. K-R2 FIRED (S4). [argued; the
ingredients are stored theorems]
- Scope. The focusing equation is second order in the shear; the premise is first order only, posits no
  self-coupling and selects no state (its limits (d), (e)). The second-order source is the stored
  second-order stress, conditional on its hypotheses (M1), (M2). So the lead is outside what (TT) grants
  before any computation.
- Granting it: the mean. For a Poincare-invariant state the expected stress map is a multiple of the
  identity, so its null-null component K . T(K) is that multiple times Q(K) = 0; with normal ordering it is
  zero term by term. The vacuum of the pair shifts the expansion of no null congruence in the mean. It fixes
  no expansion datum of a slice (and a datum at wavenumber k has zero mean in a translation-invariant state
  in any case).
- The fluctuation. The source <sigma, sigma> is the square of a Gaussian field (Hermite rank 2). The shear
  sigma = (1/2) d_n h^TT has scaling dimension 2, its equal-time correlation falls as the fourth power of
  the separation, that of its normal-ordered square as the eighth (Wick), and that of the expansion it
  sources, one integration along the generator, as the sixth. A correlation that is integrable over the
  slice has a spectrum analytic at k = 0: Delta^2 goes as k^3 or a higher power, index 3 or more. This is
  the conclusion of clause (iii) of the stored Hermite-rank theorem in its case n_0 m > 3 (here the Gaussian
  field itself already has m = 4, outside that clause's hypothesis 0 < m < 3, and the same argument applies).
  White or blue: S4 fired. The size, of order (k/(a M_P))^4 on the observed band, was not needed.
- A state of the pair other than the vacuum with a red occupation law would be the free datum of the
  problem moved to another field, and the induced scalar spectrum would be the square of a tensor spectrum
  that the record bounds: not a mechanism.
- This answers gap (g2) of attack-SA 4.3 at the level "argued": the (TT) vacuum at second order has index 3
  or more. It is not filed and has no exact check; SA's entity may keep it as a named gap or cite this
  paragraph as an argued bound.

### 5.7 What this says to SA (scope of a negative settlement)
1. A negative settlement must name its scope as: the stored content; the gravitational field with states on
   the two transverse trace-free directions at first order only; no added field. Outside that scope there is
   a published mechanism (weight-zero scalars) that evades each stored no-go by leaving its scope, not by
   contradicting it: the stored "reads as the vacuum" theorem covers the unitary series of the weight
   dictionary, and weight zero with the fourth-order equation is not in it; (HD) names the free Dirac and
   scalar fields of the descended phase, and the weight-zero two-point function is logarithmic, not of
   Hadamard form; the finite-range bound does not apply to a logarithmic correlator. In the stored slice
   language that mechanism is a deposit with slice data (psi, delta, u) = (-sigma, -2 sigma, sigma/2) on the
   slice of constant conformal time (on the slice psi = 0: contrast 2 sigma and velocity u = -delta/4, so
   reading (LC) with a velocity tied to the contrast, neither (FR) nor (FM)), sigma with spectrum k^-3:
   index 0 in the stored ledger, zeta = sigma/2 = (1/4) delta C / C with C the constant of the stored
   anomaly result (checked against the stored projection formula).
2. On the working branch that outside mechanism is closed by arithmetic (5.1): with elementary doublets no
   set of weight-zero scalars cancels the weights. SA can cite this as the reason the "added content" option
   of the 24 November attack item is not available on the working branch.
3. The three leads of this side all died (5.1 to 5.6). K7 of attack-SA does not fire: nothing here cuts SA's
   scope beyond point 1.

### 5.8 R5, the attack on SA's two models. K-R5 NOT FIRED: no stored premise found that they violate.
SA's entity (synthesis.band-data-of-the-descent-are-free-on-the-stored-postulates-and-no-stored-later-source-supplies-them)
was read at its formal level after it was filed, with attack-SA 4.1 to 4.5. What I tried, and the outcome:
- Channel G against the stored sentence "at first order the field is fixed by its source at every non-null
  momentum" and (TT). The member with the deposit "uniform and at rest on the slice" has no matter
  perturbation in the slice-adapted description while the field has one; this looks like a free scalar
  variable of the gravitational field. It is not: the four constraints tie the field to the matter on every
  slice, and in slice-independent terms the two members differ in the matter's own data (the comoving
  contrast and the shear of the matter flow, equivalently the growing amplitude). SA's clause (i) says the
  same. No violation. A wording point only: "the same stored thermal deposit in both members" is true in the
  slice-adapted description and not in a slice-independent one.
- Channel G against the proved quasi-free theorem (contrast = vacuum + shot noise, below 10^-77 at the pivot).
  On the comoving slice member 1 has contrast (4/9) zeta / X^2, far above the shot term at low descent
  temperatures. The theorem bounds the contrast of a quasi-free deposit on the descent slice; which slice
  that is was left free on 16 November. So member 1 is excluded under (LC) and allowed without it: the
  independence model is the 16 November decision in explicit form, as SA says. No violation.
- Channel G at the wall. With the descent at the origin, the growing amplitude is the conformal factor
  exp(2 zeta(x)) of the wall's intrinsic geometry. A premise fixing the wall's intrinsic geometry as flat
  would be the selection. Tameness does not say it (SA's reading agrees with mine); the stored tame-wall
  results are stated for the homogeneous wall and say nothing on a perturbed one. Not a violation; it names
  where a future premise would bite.
- The collar hypothesis. Member 1 has a Weyl part of first order (of size k^2 zeta / a^2), so "Weyl-flat on
  the collar" and the admissible reference vacuum of (HD) hold for it at zeroth order only. SA labels (HD)
  on the perturbed field "argued". Agreed; it is a limit of scope, not a violation, and the record's own
  universe has the same first-order Weyl part.
- Channel M. The carrier is the eight doublet components; a soft mode of an interacting scalar relaxes fast,
  which SA states. The Bogoliubov maps must respect the gauge invariance that (HD) asks of the fermion
  deposit; SA lists neutrality among the preserved properties. No violation found.
- Independent recomputation of three of SA's numbers by my own route (from the stored constraint formulas,
  in 5.4 and in this section): delta_H = psi/(3 X^2) for the data (psi, 0, 0); the relabelling of that
  member to the slice psi = 0 as (0, -4 psi, psi); zeta_inf = -psi at leading order. All three agree.
- What my side adds to SA's scope sentence: (1) "no added field" must be part of the scope, with the
  published weight-zero mechanism as the example of what lies outside (it violates SA's hypothesis (CS):
  its correlations are logarithmic); on the working branch that example is closed by the count. (2) SA's
  gap (g2), the vacuum of the (TT) pair at second order, has an argued bound here (5.6): index 3 or more.
  (3) Not covered by either side: the audit is of the 74 postulate entities; requirements that live only
  in the conventions (the requirement of 18 November that no signal pass outside the light cone) are not in
  that list. I see no way that requirement constrains initial correlations, but it was not audited.

### 5.9 Filed
One entity (the second slot is not used):
`store/claims/synthesis.weight-zero-scalars-against-the-anomaly-weights-count-order-and-no-stored-source/`
(entity.md, proof-main.tex, check.py), version 1, status proved, every clause labelled: (i) computed from the
stored Fact, (ii) proved, (iii) proved, (iv) computed on the flat chart, (v) proved (the integral; the
extension of the operator to gravitational fields cited), (vi) proved, (vii) proved for counts and sums with
the identification of degree and conformal energy cited, (viii) identity proved, amplitude computed under
(A), (E), (S), (Q); the Reading argued. Three references appended to store/references.yaml (BoyleTurok2021,
which the stored Fact (c) already cites and which was missing from the list; TurokBoyle2023;
McFaddenSkenderis2009), arXiv numbers only.
Gates, all three clean (logs in work/SB/): `python -m tp.lint`: 0 errors, 0 warnings, 6 check functions run;
`python -m tp.checkone`: all 6 pass; `python -m tp.mutants`: exit 0, every function "ok", no W413 (4 of 48
sampled perturbations survive: the upper end of a search range, a duplicated row, the start of a loop that
the n = 0 case does not need, one high-order coefficient of a sample series). The first mutants run gave
W413 on the last function; it was fixed by pinning computed values in place of inequalities, not by
removing content.
Corrections made to my own draft before the final gates, for the record: a closed form for a regulated sum
that I had written from memory was wrong and the check caught it; a sentence of the proof claiming that the
sign of the tractor connection does not matter was false (it matters; the sign is now fixed by the
prolongation property and checked); the claim that clause (iii) alone removes the scale factor was too
strong (it gives covariance under the conformal maps of flat spacetime; the extension to a Weyl-flat field
is cited).

## Unexpected links

1. The stored trace of the anomaly result is the fourth-order operator on a weight-zero variable. On the
   Robertson-Walker field, a^4 (E + (2/3) box R) = 4 (log a)'''' exactly, so at b = (2/3) alpha the stored
   trace is 4 alpha times the fourth-order operator applied to log a. And the part of the trace linear in
   log a comes from b alone. The stored free coefficient b is therefore the one number that sets the size
   of any fluctuation of the conformal factor: the store imports, as a renormalisation freedom, the
   coefficient of the best-known one-parameter mechanism (attack-H-B said this on 24 November; the
   identity makes it exact). [proved identity; the reading argued]
2. Two stored coincidences at three generations are one relation. The stored attachment result reads
   N_W = 4 N_V as the vanishing of the induced Einstein-Hilbert coefficient; the stored Fact (c) reads the
   same relation as the condition for cancelling the anomaly with weight-zero scalars. In the stored
   regulator the two readings exclude each other: the weight-zero modules add +N_Z int x f to the L^2
   coefficient. [computed; inherits the stored caution on the L^2 order]
3. The frozen point is what makes a weight-zero scalar second order. The Thomas operator once, contracted
   with the frozen point, gives box (the stored mass dictionary at w = 0); twice with no scale it gives
   box^2. So "a field with no scale has a fourth-order equation" is a statement in the store's own
   calculus. [computed on the flat chart]
4. Link to E (op.einstein-from-the-field-theory). Under hypotheses (A) and (E) of the stored anomaly
   result the stored content hands the field equation terms that are not affine in the curvature: alpha
   times a quadratic map of the Ricci map, with alpha = 127/(720 pi^2) fixed by the content, and b box R
   with b free. That is an instance of EB's independence model (iii) that needs no invented coupling: it is
   excluded by condition (Q) of R2 only if the anomalous stress is counted as source and not as part of
   the field's side, which is the ruling "is T_A part of the source" left open on 24 November. [argued]
5. Link to N (op.the-number-n). The same hypotheses with b = 0 and no quanta give the stored de Sitter
   solution H^2 = Mbar^2/(2 alpha). Its horizon count pi/(G H^2) is 16 pi^2 alpha = (Euler weight)/360 =
   1016/360 = 127/45, about 2.8: an exact number from stored rules with no chosen number, at the opposite
   end from the measured count. It is a candidate for NB's list of exact counts (lead 4), and it misses by
   about 122 orders. [computed from clause (v) of the stored anomaly result; arithmetic only]
6. The published weight-zero mechanism in the store's slice language is the modulation of the constant C of
   the stored anomaly result's clause (iii): zeta = (1/4) delta C / C. [checked against the stored
   projection formula]
7. Boyle and Turok's own suggestion for the number thirty-six (one phase per Weyl field less the gauge
   phases) and the reading 3 x 12 (the gauge algebra once per separate generation module) both restate
   n' = n_{1/2} - n_1 = 3 n_1. If the series ever takes a composite rung field, these are the two places
   to look for a content premise; today they are counts by dimension. [conjectured]

## Proposed text for the open-problem record

To add to "known" of op.descent-state-and-spectrum (the record itself is not edited by this run):

"Results of 30 November 2026 (the weight-zero route). The option of the attack item of 24 November, added
content that cancels the Euler weight, was followed to its end. With the stored anomaly weights the
forty-eight Weyl fields and twelve vectors are cancelled in both weights by a whole number of scalars of
conformal weight zero only if there is no scalar of weight minus one, and then by thirty-six; with the eight
components of the elementary doublets the two weights ask for 254/7 and 37, no whole number cancels the
Euler weight 1016 alone, and with any elementary scalar present the two anomaly weights and the zero-point
count cannot all vanish whatever the other content. A scalar of weight zero has a scale-free equation only
at fourth order (the Thomas operator applied twice; the second-order equation of the weight dictionary uses
the frozen point), and the store holds no field obeying it. The conformal algebra holds four Lorentz-
invariant elements of weight zero, two of them in its thirty-six-dimensional part odd under reversion; the
face modes, the phases of the Weyl components and copies of the gauge algebra give thirty-six by dimension
only. So the published mechanism that uses such fields (Boyle and Turok) is not available to the series as
stored: it would need a rung field that is not elementary and a content premise for the thirty-six, and its
amplitude rests on a posited coupling and two assumptions its authors call unverified. It lies outside the
scope of the stored theorems that close the other routes and does not contradict them. The one weight-zero
variable the content has, the logarithm of the scale factor, gives under four named hypotheses, two of
them held by no stored result, a curvature spectrum 45/1016, more than ten million times the record's;
without the hypothesis that fixes the free coefficient of the stored trace the amplitude is a fit of that
coefficient (\claimref{synthesis.weight-zero-scalars-against-the-anomaly-weights-count-order-and-no-stored-source}).
Closed without a stored result (argued, working notes of 30 November): the response route needs a count of
about 7.7 x 10^8 minimally coupled field components against stored counts of at most 1016, and its
published form is for a three-dimensional theory with no trace part for conformal content; the vacuum of
the (TT) pair acting through the focusing equation at second order gives an expansion spectrum of index 3
or more, is zero in the mean, and is outside the premise's first-order scope. The position is unchanged: no
mechanism."

Attack items: the item "New (24 November). The spectrum as a response" to be marked closed at its flag
(the count), with the correction that 296 is the weight of the trace-free part and would enter the tensor
spectrum; the item on the junction rule to carry the proviso that "added content that cancels the Euler
weight" is not available through weight-zero scalars on the working branch of the rung field. A new item,
if Leon wants the route kept alive: "On a branch with no elementary scalar the count thirty-six is forced.
It ends unless a stored structure supplies thirty-six weight-zero Lorentz scalars with the fourth-order
equation and no chosen number, and it counts only with the coupling to the deposit derived."

## Decisions for Leon

1. The filed entity: accept, restate or reject. It is a negative result with exact clauses; its Reading is
   argued. My view of its weight: clauses (ii), (iii), (vi) are solid and elementary; (vii) is exact
   arithmetic resting on one cited identification and on the stored caution about the L^2 order; (viii) is
   an exact identity plus a conditional number that should not be quoted without its four hypotheses.
2. The sentence of the stored trace-anomaly result's Reading, "the cancellation of Fact (c) needs
   thirty-six dimension-zero scalars, which the content does not have": restate by clause (ii)? Thirty-six
   cancel 1008; with the eight scalar components no whole number cancels 1016.
3. The attack item of 24 November on the junction rule: keep the option "added content that cancels the
   Euler weight" with the proviso, or strike it on the working branch.
4. Whether the weights (-28, -8, 2) are to be imported as part of the stored Fact (c) (maintainer-only).
5. (S) and (Q) of clause (viii): kept local to that clause. I recommend adopting neither: (S) fixes a
   number the store leaves free, and (Q) gives a state to a variable of the gravitational field that (TT)
   does not cover.
6. Whether a branch with a rung field that is not elementary is to be recorded as a route at all. For: it
   is the only place the published mechanism could enter, and it would also remove the Euler weight
   obstruction at the wall. Against: it reverses the working branch, needs a content premise for the
   thirty-six, and in the stored regulator it undoes the stored cancellation at three generations.
7. The three appended references carry arXiv numbers only; the journal data were not checked.
8. For the E side: the ruling left open on 24 November, whether the anomalous stress T_A is part of the
   source, now also decides whether the stored content itself supplies a field equation that is not
   affine in the curvature (link 4). For the N side: whether the count 127/45 of link 5 is to be listed
   among the exact counts the stored rules produce.
9. Not for decision, for the record: nothing was fitted. The amplitude 45/1016 was fixed in section 4
   before the stored A_s was looked up, though its order of magnitude was known to me in advance, and the
   pre-registration's normalisation turned out to hold only under hypothesis (S), which the execution
   section says.
