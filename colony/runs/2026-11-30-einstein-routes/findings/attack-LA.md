# Attack LA (constructive), route 3: the low-energy reading of the derivative bound

Target: op.einstein-from-the-field-theory. Session 2026-11-30-einstein-routes. Model: Claude Fable 5.2.
Labels throughout: proved / computed / argued / conjectured. Nothing below the line "RESULTS" was written
before the pre-registration above it.

## Orientation (direct lookups, no computation)
- The problem record (30 November) leaves two clauses underived: the source clause (C') and the bound on
  derivatives (Q'). Models C (first order, G_p + mu (Q(p) id - P_p) R_p, a helicity-zero mode of mass squared
  1/(3 mu)) and D (second order, a conserved self-source l^4 Theta, quadratic in the first-order curvature
  with six derivatives) show (Q') independent; models A and B show (C') independent.
- Stored content on curvature-squared terms:
  - Fact synthesis.imported-heat-kernel-coefficients-and-background-field-gauge (i), (ii): the coefficient
    a_4 and the statement that the logarithmic part of ln det D under a proper-time cut-off is
    -ln(L/mu^2) a_4.
  - synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall (ii): from that a_4, per field,
    in units 1/(360 (4 pi)^2): 3 W^2 - E (conformal real scalar), 9 W^2 - (11/2) E (Weyl field),
    36 W^2 - 62 E (gauge vector with ghosts), remainder 5 R^2 for a minimal scalar. Content: 12 vectors,
    48 Weyl fields, 8 real scalar components: W^2 weight 888, Euler weight 1016. Its clause (iii): under
    (A) the state-independent anomalous stress T_A, quadratic in the curvature with the fixed coefficient
    alpha = 127/(720 pi^2), and one free coefficient b (of Box R). Its clause (v): x = 2 alpha H^2/Mbar_P^2.
  - Fact synthesis.imported-sakharov-induced-gravity-coefficients (d): for a massless field the renormalised
    stress is fixed up to two conserved local tensors of dimension four with free coefficients.
  - synthesis.series-content-induces-a-newton-coupling-only-through-an-unfixed-cut-off and the
    Krein-quartet result: the quadratic term B Lambda^2 depends on regulator and gauge; the logarithmic
    coefficient "is the m^2 part of the t^2 heat-kernel coefficient and does not depend on the regulator".
- Not stored (checked by search): any classification of the first-order operators beyond degree two; the
  first-order form of the curvature-squared terms; the exchange for a general fourth-order member; any
  statement of the derivative bound as an expansion.
- Earlier run (attack-EA, attack-EB, attack-SB): model C's static factor, model D's rank computation, the
  weights 888/1016 and the count of weight-zero scalars are settled and are not redone here.

## Routes considered
R-a (the route of RUN.md). Grade the first-order field equation by its degree in the momentum. Classify the
    local covariant conserved first-order operators at every degree; show that degree two is Einstein's
    alone and that the rest is a module on two generators; compute the exchange of every member, hence the
    exact size of its departure from Einstein's below a mass scale. Then identify the two generators with
    the two curvature squares and read the stored a_4 weights as their logarithmic coefficients.
    Delivers: (Q') at first order as a theorem about the leading term of an expansion, with an exact error.
    Needs: a hypothesis that an expansion exists with finite coefficients (named (DE) below).
    Fails if: the hypothesis is (Q') restated (L2), or the coefficients have no stored size (L1).
R-b (from another subject: quantum fields). Use the stored anomalous stress under hypotheses (A), (E): with
    the whole expected stress as source the stored content itself adds a term quadratic in the curvature
    with a FIXED coefficient (the Euler weight). Then exact (Q') is false for the stored content under (A),
    (E), and only a low-energy form can be true. Delivers: a fixed number in the low-energy statement.
    Needs (A), (E), which are named hypotheses of that result, not premises. Fails if T_A is of the excluded
    kind only on Weyl-flat fields (it is defined only there: scope).
R-c (my own). Unitarity as the selector: show that every member of the fourth-order family other than
    Einstein's has a mode whose exchange has the sign opposite to the massless one (negative energy in the
    sense of the stored model A), so that "positive energy of every mode" would give (Q') at first order
    with no scale. Delivers: a possible replacement of (Q') at first order by a positivity hypothesis.
    Fails if a member has only positive modes (the pure scalar member, model C with mu > 0, is expected to:
    then positivity excludes the helicity-two partner only).

## Choice
R-a as the frame, with R-b and R-c as clauses of the same result, because R-a is what RUN.md asks and R-b and
R-c are short once the engine of R-a exists. One entity at most.

## Kill conditions (registered before computing)
- L1 (RUN.md). The induced curvature-squared coefficients are regulator or gauge dependent with no stored
  datum fixing them: the route gives no size, only a hypothesis.
  My sharpening, to be decided by computation: L1a the logarithmic slopes are not fixed by stored content
  (expected NOT to fire: they are the a_4 weights); L1b the values at a scale are not fixed (expected to
  fire: two free constants, Fact (d)). If L1b fires the size statement is a named hypothesis and is filed
  as such.
- L2 (RUN.md). The suppression needs a hypothesis on tree-level coefficients that is (Q') restated at low
  energy. Test: is there a model satisfying the hypothesis and violating (Q')? If the hypothesis (DE) is
  satisfied by models C and D for every finite coefficient, it is strictly weaker than (Q') and its
  conclusion is strictly weaker too: then the route replaces (Q') by a weaker clause with a weaker
  conclusion, saves no premise, and I say so.
- L3 (mine). The grading does not isolate Einstein's operator at degree two once conservation and
  displacement invariance are imposed (a second conserved operator at degree two): then the leading
  order is not Einstein's and the route fails at its first step. (The stored null-plane theorem (v)
  suggests it will not fire.)
- L4 (mine). The classification at degree four and six has more than two conserved members (something
  other than polynomials in Q(p) times G_p and S_p): then "two coefficients per order" is false and the
  identification with the two curvature squares fails.
- L5 (mine). Models A or B are moved by the grading (their departure from Einstein's changes with the
  scale of the momentum): then the route does touch the source clause. Expected not to fire; test by exact
  scaling p -> s p of each model's exchange.
- L6 (mine, for R-c). The pure scalar member has only positive-energy modes for one sign of mu: positivity
  does not give (Q').
- L7 (mine). The first-order variation of the square of the Weyl part is not in the span of Q(p) G_p and
  S_p, or the Euler combination has a nonzero first-order operator: the identification of the two
  generators with the two curvature squares fails.
- Not fitted: no number in this route is compared with a measured one except the stated orders of
  magnitude (Planck mass, laboratory bounds on a Yukawa term), which are quoted, not fitted.

## Literature (status before reading)
From memory, to be read before citing: Stelle 1977 (renormalisation of higher-derivative gravity) and Stelle
1978 (classical gravity with higher derivatives: the massive modes and the static potential); Donoghue 1994
(general relativity as an effective field theory, leading quantum corrections); Birrell and Davies (anomaly
coefficients), Duff 1994 (twenty years of the Weyl anomaly), 't Hooft and Veltman 1974; laboratory bounds on
a Yukawa term (Kapner et al. 2007). None is a premise.

# RESULTS (appended after computing; the pre-registration above is unchanged)

## Filed
One entity:
`synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms`
(status proved; hypotheses (F), (L), (Nat) named in the statement; transport-absent).
Gates (lock 1), after the last edit of check.py: tp.lint 0 errors, 0 warnings; tp.checkone all 6 checks
pass; tp.mutants exit 0, every function "ok" (survivors 2, 1, 1, 2, 0, 3 of 8, all sample inputs), no W413.
Scratch: work/LA/explore.py. Five reference entries appended to store/references.yaml (DuffLiu2000,
HindawiOvrutWaldram1996, Donoghue1994, Stelle1978, Kapner2007); no other store file touched.

## What was established (labels)
1. PROVED (clause (i)). Every first-order field operator that is polynomial in the momentum, covariant,
   zero on displacements and conserved is a(Q(p)) G_p + b(Q(p)) S_p with polynomials a, b, where
   S_p[h] = R_p[h](Q(p) id - P_p) is the stored model C's map. One operator at degree two (Einstein's), two at
   every higher degree. Proof: Schur on the stabiliser of p (commutant of dimension 2, computed exactly at a
   timelike and a spacelike momentum), invariant polynomials are polynomials in Q(p), regularity at null
   momentum. Also computed by exact rank at degrees 2, 4, 6 (and 8 in scratch): 1 of 5, 2 of 6, 2 of 6.
   This extends the stored null-plane theorem (v) from degree two to all degrees. L3 and L4 did not fire.
2. PROVED given (F) (clause (ii)). Exchange of the member (a, b) between conserved sources:
   8 pi G [(<T1,T2> - tr tr/3)/a - tr tr/(6 c)]/Q(p), c = a - 3 Q b. If a(0) = 1 the pole at Q(p) = 0 is the
   stored exchange: long-range coupling and the residue on the cone are Einstein's WITHOUT any bound on the
   order. Departures are regular at Q = 0, of relative size |Q|/|root|. Model C: static factor
   1 - x/(3(1 - x)), x = 3 mu Q(p) (reproduces the stored 16/15, 16/13, 112/87); at |x| <= 1/10 at most 1/27.
3. PROVED (clause (iii)). Signs: the massive partner of helicity two always has the residue opposite to the
   massless pole; a single massive mode of helicity zero has the same sign. With all roots real, simple and
   positive, the members without a mode of the opposite sign are Einstein's and model C with mu > 0. So
   positivity does not give (Q') either (my L6 fired): it leaves model C.
4. PROVED (clause (iv)). At first order the Euler combination vanishes identically; grad R^2 = 2 S_p; grad of
   the Weyl square = 2 Q G_p + (2/3) S_p (trace-free). With the stored functional:
   a = 1 + 32 pi G c_W Q, b = 32 pi G (c_R + c_W/3), c = 1 - 96 pi G c_R Q; m_0^2 = Mbar^2/(12 c_R),
   m_2^2 = -Mbar^2/(4 c_W), agreeing with Hindawi, Ovrut and Waldram's normalisation (read). L7 did not fire.
5. COMPUTED from the stored a_4 Fact (clause (v)). Logarithmic weights of the stored content: Weyl square 888,
   Euler 1016 (both stored), R^2: 40 (1 - 6 xi_R)^2 (new: through the open datum xi_R). Slopes
   s_W = 37/(480 pi^2), s_R = (1 - 6 xi_R)^2/(288 pi^2). FIXED: the slopes (independent of the cut-off, of
   rescaling the operator, hence of the gauge parameter that moves B). NOT FIXED: the two constants (stored
   Fact (d)). PROVED given (L): the static coupling gains the parameter-free term alpha_V G/r^2 with
   alpha_V = 296/(45 pi) + 2 (1 - 6 xi_R)^2/(9 pi) (about 2.09 for conformal doublets), per field
   (1, 3, 12)/(45 pi): this reproduces Duff and Liu's 45 pi alpha = 12 N_1 + 3 N_{1/2} + N_0 (their text read
   after the computation: an independent check of the sign and the normalisation), and 1/(20 pi) for a
   minimal scalar (Park and Woodard, from memory). Matter loops only; all fields massless.
6. PROVED / COMPUTED (clause (vi)). Models A and B are of degree two: A's static factor 1 - beta/3 is the
   same at every scale; B has no momentum. Model C equals model A with beta = x/(1 - x): beta -> 0 below the
   mass, beta -> -1 (factor 4/3) above it. Model D's self-source is of degree six (2^6 under doubling).
7. ARGUED (Reading). Under hypotheses (A), (E) of the stored trace-anomaly result the exact clause (Q') is
   false for the stored content with the fixed coefficient alpha = 127/(720 pi^2) (relative size
   (127/(360 pi^2)) H^2/Mbar_P^2). Under (E) the stored free coefficient b and model C's mu are one datum,
   mu = -8 pi G b/3 (corrected in the fix round: the first filing had the plus sign; now in the check). Sizes under (Nat): |c_W| <~ 2.2, |c_R| <~ 0.1
   over 282 e-folds of scale, roots at |Q| >~ 0.1 Mbar_P^2. By observation alone: c up to about 1e59.

## Kill conditions
- L1: FIRED IN PART. L1a did not fire: the slopes are fixed by stored content (888; 40 (1 - 6 xi_R)^2 through
  the open datum xi_R). L1b fired: the constants, hence the sizes and the masses, are fixed by nothing stored.
  The route gives a fixed long-range number and a hypothesis for the sizes.
- L2: FIRED IN THE WEAK FORM. The hypothesis needed, (F) (finite order) at first order and (Nat) (sizes), is
  not (Q') restated: models C and D satisfy (F), and (Nat) allows nonzero constants. But it is not derived
  either, and its conclusion is weaker than Einstein's equation. No premise is saved; one is replaced by a
  weaker one with a weaker conclusion. Under (L) even (F) fails in the letter (logarithms are not
  polynomials); what survives is a(0) = c(0) = 1.
- L3, L4, L7: did not fire. L5: did not fire (A, B untouched: the route cannot reach the source clause).
- L6: fired (positivity leaves model C).

## The lead from XB (tested)
"Where B <= 0 the two-derivative term is not induced with the right sign, so the scale is set by a tree-level
1/G the route has to posit; positing it is the leading part of (Q)." Tested against clause (i), (ii): the
FORM of the leading term is not posited: at degree two the conserved operator is unique (G_p). What is
posited is a(0) != 0, which is the stored hypothesis (N), the same input as in the stored first-order route;
it is not part of (Q'), which forbids the higher terms. So the lead holds in this form: the low-energy
statement takes G from (N), not from induced gravity. Where B > 0 and c_W^0 = 0, the zero of a lies at
|Q| = 5 B Lambda^2/(148 L) (computed; 10/(37 L) Lambda^2 at B = 8): the induced scale IS the cut-off, which
the store does not fix, so the circularity XB names is real for the scale of the corrections (not for the
pole). XB6 agrees with clause (vi): a C-type scalar is no counter-model below its mass, and its massless
limit is model A at beta = -1 (Brans-Dicke type, the lead XB gave PA).
bridges.md was not present when this file was closed.

## Literature
Read 30 November 2026 (summarising fetches): Duff and Liu hep-th/0003237 (text: Eq. (1) and the formula for
alpha); Hindawi, Ovrut, Waldram hep-th/9509142 (first 100k characters); Donoghue gr-qc/9405057 (abstract);
Kapner et al. hep-ph/0611184 (abstract); Duff hep-th/9308075 (abstract; no coefficients in it).
NOT read, cited from memory: Stelle 1978 (publisher page not fetchable) and Stelle 1977; 't Hooft and Veltman
1974; Park and Woodard 2010; Birrell and Davies ch. 6; the Fourier transform of the logarithm; the figure
1e59 is my arithmetic from Kapner's 56 micrometres.

## Unexpected links
1. The stored channel weights 1, 3, 12 (pair production, first order) are, over 45 pi, the per-field
   coefficients of the long-range correction to Newton's law: three stored numbers now have a second
   observable reading (given (L)).
2. Model C's coefficient mu and the free coefficient b of the stored trace-anomaly result are one datum under
   (E): mu = -8 pi G b/3 (argued; sign corrected in the fix round). The stored tame-origin conditions on b (b < 0 or b > 2 alpha/3) are then
   conditions on the mass of model C's scalar.
3. The R^2 logarithm vanishes exactly at the stored Sakharov value xi_R = 1/6: at that value nothing stored
   drives model C's coefficient; at xi_R = 0 the stored content does (weight 40).
4. Across clauses: a light C-type mode is model A (beta = -1) above its mass, so the two "independent"
   clauses of the record are linked across scales (a failure of the derivative clause at a low scale reads as
   a failure of the source clause above it). Relevant to PA's kill condition P1 (a second scalar variable).
5. For FA: at first order there are exactly two fourth-order operators, the gradients of the Weyl square
   and of R^2; the Euler form gives none. Any frozen-point functional quadratic in the tractor curvature
   reduces, at first order about the flat field, to a point (a, b) of this family; its helicity-two partner
   has the opposite sign unless c_W = 0.

## Proposed text for the open-problem record (op.einstein-from-the-field-theory), for the maintainer
(30 November, second run.) The bound on derivatives restated at first order
(\claimref{synthesis.bound-on-derivatives-as-a-low-energy-statement-first-order-family-and-its-logarithms}).
A first-order operator of finite order that is covariant, unchanged by displacements and conserved is
$a(Q(p))\mathcal{G}_{p} + b(Q(p))\mathcal{S}_{p}$ with two polynomials (proved): one operator at second
order, two at each higher order, at fourth order the gradients of the two curvature squares. With the whole
stress as source and the stored Newtonian coupling its exchange has Einstein's pole at $Q(p) = 0$ whatever
the order, and departs from it by terms of relative size $Q(p)$ times a squared length (proved). So the
derivative clause can be recorded, at first order, in the form: \emph{the equation is of finite order; then
it is the stored one below a scale, and the scale is a datum}. This is weaker than (Q$'$) and yields less;
no premise is saved. The stored content fixes the logarithmic slopes of the two fourth-order coefficients
($37/(480\pi^{2})$ and $(1 - 6\xi_{R})^{2}/(288\pi^{2})$, from the stored $a_{4}$) and, given that these
logarithms belong to the gravitational functional, a long-range term $[296/(45\pi) + 2(1 - 6\xi_{R})^{2}/(9\pi)]
G/r^{2}$ in the static coupling; it does not fix the constants, so the sizes rest on a hypothesis of
naturalness (then the massive modes lie near the Planck mass) or on observation (then only below about
$50\,\mu$m). Under hypotheses (A), (E) of the trace-anomaly result exact (Q$'$) is false for the stored
content. The massive partner of helicity two always has the opposite sign; positivity leaves the stored
model C. The grading by degree does not act on models A and B: the source clause is untouched. Open: the
same classification at second order (where model D lives); the scale.

## Decisions for Leon
L-1. Whether the record states the derivative clause in the low-energy form above. Recommended: yes, beside
     (Q'), not replacing it (the field-equation theorem still needs exact (Q') for its exact conclusion).
L-2. Whether hypothesis (L) (the matter's one-loop logarithms belong to the gravitational functional) is
     recorded as the functional form of hypothesis (E) of the trace-anomaly result. Recommended: keep it a
     named hypothesis of this result; note the relation in (E)'s text.
L-3. Import Duff and Liu's formula as a Fact? Recommended: no; it is reproduced, and cited as prior art.
L-4. A cross-reference between the stored model C and the free coefficient b of the trace-anomaly result
     (mu = -8 pi G b/3 under (E); argued, signs now in the check).
L-5. The size hypothesis (Nat) (naturalness): keep local. It is the only thing that puts the scale at the
     Planck mass; nothing stored supports it.
L-6. xi_R again: a third stored result now depends on it (the R^2 logarithm, weight 40 (1 - 6 xi_R)^2).

## What is weak, said plainly
- First order only. Nothing here constrains second order, where model D lives; its treatment is a degree count.
- The physics is textbook (Stelle; effective field theory of gravity; Duff and Liu). New to the store only.
- (L) carries the sign of the continuation and the identification of ln(cut-off) with ln|Q|; both assumed,
  tested only by agreement with Duff and Liu's published coefficient.
- "Excluded below which scale" has no answer from the store: the scale is the free datum.
- Not done: graviton loops; massive thresholds; a check of link 2; the non-real-root case of clause (iii).
