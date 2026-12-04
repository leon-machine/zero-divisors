# attack-CA (cluster C, constructive): Kerr ring, Cauchy horizon, weighted limits

Status: DONE (one derived entity, two imports; gates clean). Plan above drafted on Claude Fable 5.2; continued and executed on Claude Opus 5.5.

## Split of each record: standard geometry against the series' construction (first pass)

### op.cauchy-horizon-transport
- Standard-geometry part: existence of a continuous continuation and the blow-up class at the perturbed
  Cauchy horizon (Dafermos 2005; Luk and Oh 2019 in spherical symmetry; Dafermos and Luk 2017 for Kerr).
  Already imported in part: interior.imported-mass-inflation-stability v3.
- Series part: whether the stored crossing theorem (synthesis.tractor-transport-weak-null-crossing v5,
  sharp form synthesis.crossing-transport-tipler-threshold-sharp v5) applies to those solutions, and in
  which slot transport fails. The store's own notes say this is "not confirmed against Luk-Oh" and that
  scalar-field horizons are "not covered" (charged Vaidya entity).

Routes.
- R1 (the record's attack item 1). Verify the crossing hypotheses for the spherically symmetric
  Einstein-Maxwell-scalar interior, importing Dafermos's theorems for the hypotheses. Delivers the success
  clause in spherical symmetry. Needs: Schouten map along outgoing radial null rays, integrability of the
  non-singular part, finiteness of the Tipler integral. Fails if a second component is non-integrable.
- R2 (own; from the Raychaudhuri equation). Along an outgoing radial null free-fall worldline the area radius
  r obeys r'' = -(const) r (phi')^2, which should be the stored removal equation y'' = nu^2 S y itself. If so
  y = r is an explicit positive solution, the Tipler condition is r having a positive limit, and
  int |S| < infinity iff r' is bounded, which by 1 - 2m/r = (const) (d_u r) r' is boundedness of the Hawking
  mass on the ray. Delivers: "unique limit iff no mass inflation on the ray", exact, no decay rates needed.
  Fails if the coefficient or sign does not match, or if d_u r has no finite limit.
- R3 (other subject: vacuum reduction, clause (4) of the crossing theorem). For Kerr the tractor question is the
  Levi-Civita one; Dafermos-Luk give C^0 only. Delivers a classification only (L^1 strong cosmic censorship
  is open in the literature). Not pursued beyond stating the residue.

Choice: R2 carried inside R1 (R2 supplies the exact mechanism, R1 the named class by import).

Kill conditions (registered before computing).
- KC-CH1: along the ray the Schouten map has a component other than the rank-one null one that is not
  integrable under the hypotheses the literature supplies (for example d_u phi unbounded). Then the stored
  crossing theorem does not apply and the residue is that component.
- KC-CH2: the area radius does not solve the removal equation with the store's sign and coefficient (then R2
  is dead and only R1's qualitative reading remains).
- KC-CH3: Dafermos's published theorems do not supply (a) a positive limit of r and (b) bounded variation of
  phi along outgoing rays. Then the result stays conditional on those as named hypotheses.
- Run kill condition C1: a stored Cauchy-horizon result assumes a regularity the rigorous results refute.
  To test: the "continuous D-transport along the worldline" hypothesis of the crossing theorem against
  C^2-inextendibility (Luk-Oh) and the L^s, s > 1, inextendibility (Cameron-Sbierski, to be verified).

### op.generic-weighted-limit
- Standard part: BKL/Kasner map and its rigorous status for Bianchi VIII/IX (Ringstrom 2000, 2001).
- Series part: the limit on the holonomy algebra; tangential-derivative control (analysis of the series'
  admissible class; no standard theorem covers the admissible class as defined in the store).
Routes: G1 import Ringstrom's Bianchi IX theorems and prove the dichotomy Lambda^2 W against one dimension
for vacuum Bianchi IX; G2 weighted energy for the derivative hypothesis (own analysis, no standard result);
G3 Fuchsian results (Andersson-Rendall; Fournodavlos-Rodnianski-Speck) for derivative control in the
stable regime. Choice pending the midpoint (budget: at most two derived entities).
Kill condition KC-G1: Ringstrom's theorems, as published, do not give an alpha-limit Kasner point with all
three exponents nonzero for every non-Taub vacuum Bianchi IX solution; then the dichotomy is not a theorem.

### op.kerr-ring
- Standard part: the ring, the second sheet r < 0 and the maximal extension (Boyer-Lindquist 1967, Carter
  1968); entropy A/4 (imported: synthesis.imported-kerr-surface-gravity-entropy).
- Series part: everything else in the record (the fibration conjecture, the count's placement).
Routes: K1 restate the conjecture from stored results; K2 import the maximal extension; K3 count via Wald.
Choice: classification in this file; no entity planned unless something is established.

## Established (continuation)

### op.cauchy-horizon-transport (filed)
Derived: synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon v1, status proved.
Imports (status imported, looked up this session): synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry
v1 (Dafermos, CPAM 58 (2005), Thms 1.1, 1.2, 11.1, 12.4, (142), (148)); synthesis.imported-luk-oh-blow-up-of-the-radial-
derivative-at-the-spherical-cauchy-horizon v1 (Luk-Oh, Ann. Math. 190 (2019), Thms 5.1, 5.4, 5.5, (5.15)-(5.19)).
Reference appended: Dafermos2005 (LukOh2019a already existed).
- (i) radial parallel frame k = (c/Ups) d_v, l = (2/c) d_u, unit angular vectors; Sch(k) = S n + (l.Sch(k)) k, n = l, nu = 1
  [proved; computed exactly at 5 jets].
- (ii) r'' = S r for EVERY spherically symmetric field, no field equation [proved by the R_vv computation; computed
  exactly at 5 jets, pinned]. So y = r is the removal function, f = r'/r; integral identities for |S| r and the Tipler integrand.
- (iii) 1 - 2m/r = -2 r' l(r) [proved, computed]. (iv) EMS: S = -4 pi phi'^2, l.Sch(k) = -(8 pi/3) phi' l(phi) - e^2/(2 r^4),
  (r l(phi))' + l(r) phi' = (r/2) box phi [proved; scalar part algebraic, Maxwell part computed on RN].
- (v) given Dafermos (p > 1): every approach-side hypothesis of the crossing theorem holds on outgoing radial rays near i+,
  INCLUDING continuous D-transport (frame continuous, no Christoffel integrability needed); (1) int|S| < inf iff (2) r' finite
  limit iff (3) Hawking mass bounded iff (4) d_V phi in L^2 on the ray; else divergence in g1 slot along n, f = (2m - r)/(2 r^2 l(r)).
- (vi) under Dafermos's pointwise lower bound: mass inflation on every ray, g1-slot divergence; across any continuation of the
  stated kind, transport defined modulo exp(R N_n) [conditional; no continuation constructed].
- (vii) under Luk-Oh's averaged (generic) lower bound: r' -> -inf on every ray near i+, int|S| = inf; on rays in both regions the
  Hawking mass is unbounded and the slot statement holds [proved given both imports]. Note: Luk-Oh do not prove Hawking-mass
  blow-up (their Rem. 1.10); combined with Dafermos's (142) it follows on those rays (a consequence of two imports, not new
  analysis).
Gates: lint 0/0, checkone 10/10 pass, check4 0 errors 0 findings (after pinning check_label_invariance), mutants every function ok.
Kill conditions: KC-CH1, KC-CH2, KC-CH3 not fired. Run C1 not fired for the tested hypotheses (continuous D-transport along radial
rays holds in the C^0 extension; C^2 / L^s-Christoffel inextendibility concern the field on open sets). CB's A2 (Hawking-mass
reading needs d_u r bounded away from 0; charged Vaidya is a counter-model) is respected: clause (v)(3) uses Dafermos (142), and
the general identity (iii) is stated without a mass claim.

### op.generic-weighted-limit (classification only, nothing filed)
- Standard-geometry part: vacuum (and orthogonal perfect fluid) Bianchi IX dynamics. Ringstrom, The Bianchi IX attractor,
  arXiv:gr-qc/0006035, doi 10.1007/PL00001041 (abstract checked this session: generic convergence to the closure of the vacuum type
  II orbits; for all Bianchi class A except vacuum Taub type a curvature invariant is unbounded along incomplete causal geodesics).
  Not imported: the abstract does not state the alpha-limit statement on the Kasner circle that the dichotomy needs (non-Taub
  Kasner points in the alpha-limit set), and the body was not read. KC-G1 therefore undecided, not fired.
- Series part: (1) the dictionary from Wainwright-Hsu variables (Sigma_+, Sigma_-, N_i) to the Hubble-normalised rotation-gauge
  field of obj.interior.weighted-blow-up-hubble-normalisation-admissible (not in the store; needed before any import is usable);
  (2) the tangential-derivative control for the admissible class (no standard theorem covers the store's admissible class).
- Exact observation (argued, trivial, not filed): on the Kasner circle sum p = sum p^2 = 1 every point with one p_i = 0 is a Taub
  point (p_j p_k = 0), so every non-Taub point has all p_i != 0 and its three values -p_i B_i generate Lambda^2 W. So given
  Ringstrom's alpha-limit theorem and the dictionary, "curvature blow-up => accumulated values generate Lambda^2 W" would follow
  from synthesis.bkl-bounce-invariant-holonomy-and-bound only if its return hypothesis is read as "an alpha-limit point on the
  Kasner circle off the Taub points", which is a restatement for Leon to decide.

### op.kerr-ring (classification only, nothing filed)
- Standard-geometry part: the ring, the r < 0 sheet and the maximal extension (Boyer-Lindquist 1967; Carter 1968; cited from
  memory, not looked up); A/4 already imported (synthesis.imported-kerr-surface-gravity-entropy). These answer none of the
  record's open questions, which are all about the series' construction (bundle of limit algebras, deck action as sheet
  connection, the count's placement).
- Bearing of this run's result: none directly (Kerr is vacuum, S = 0 along every null curve, so the scalar-field result does not
  transfer; the vacuum question is Levi-Civita extendibility, where Dafermos-Luk give C^0 only). The record's argued sentence
  "the ring's region is not determined by data" is supported for spherical charged holes by the imports here (transport to the
  Cauchy horizon fixed only modulo exp(R N_n) generically), and remains argued for Kerr.

## Unexpected links
- The removal function of synthesis.tractor-transport-weak-null-crossing is, in every spherically symmetric field, the area
  radius: the store's gauge device is the focusing equation of the outgoing light cone. Link to CB's filed scale-slot result
  (sigma'' = Sch(k,k) sigma along any null free-fall worldline): r and sigma solve the same equation, so in spherical symmetry the
  scale slot of a parallel tractor is a combination of r and of a second solution r * int ds/r^2 (argued; not filed).
- f = (2m - r)/(2 r^2 l(r)): the bottom-slot divergence rate is the Hawking mass, so "mass inflation" and "the lost nilpotent
  datum" are one quantity read two ways.
- Luk-Oh (5.18) is exactly int |S| ds = infinity on each ray (S = -4 pi phi'^2, ds = Ups dV / c).

## Proposed text for the open-problem record (op.cauchy-horizon-transport, to append to "known")
(4 December 2026.) Attack item 1 is answered on the approach side for outgoing radial light rays. Along an outgoing radial null
free-fall worldline of any spherically symmetric gravitational field the area radius solves the removal equation, r'' = S r, so
the crossing theorem's gauge function is f = r'/r, the Tipler-type condition holds whenever r has a positive limit, and the L^1
condition is boundedness of r' (\claimref{synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon},
proved). On Dafermos's Einstein-Maxwell-scalar interior with Price-law data (p > 1; Fact
\claimref{synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry}) every approach-side hypothesis holds
on the rays near timelike infinity, continuous Levi-Civita transport included (no integrability of the Christoffel symbols is
needed), and transport has a unique limit at the Cauchy horizon exactly when the Hawking mass stays bounded on the ray,
equivalently d_V phi is square-integrable along it. [Fix round: given Dafermos's condition (141), see fixes-CA.md.] Under Dafermos's pointwise lower bound, or Luk and Oh's averaged lower bound,
which is generic (Fact \claimref{synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon}), the
L^1 condition fails on every such ray, the Hawking mass is unbounded, and the divergence is in the nilpotent slot along the
conormal, at the rate f = (2m - r)/(2 r^2 l(r)); across a continuation with continuous D-transport, smooth beyond, with no
surface layer and finite far-side Tipler integral, transport is defined exactly modulo exp(R N_n). Open: the continuation itself;
non-radial and timelike crossing curves; rays away from timelike infinity for one-sided data; Kerr (attack item 2).
Attack item 1 replaced by: "Construct a continuation of Dafermos's or Luk and Oh's extension across the Cauchy horizon meeting the
far-side hypotheses (smooth beyond, no surface layer, finite Tipler integral), or show none exists; and treat non-radial crossing
curves, where the Schouten map has components the symmetry does not remove."

## What would make the target premise a theorem (the maintainer's change, exactly)
There is no postulate in this target. The maintainer's changes: accept the two imports; record the proposed text above in
op.cauchy-horizon-transport (known, attack item 1, entities list += the derived entity and the two imports); optionally add to
the note of synthesis.tractor-transport-weak-null-crossing that in spherical symmetry the removal function is the area radius.
The success clause ("a theorem stating, for a named class of perturbations, whether tractor transport along crossing causal curves
is integrable, with the slot in which it fails") is then met for the class "spherical Einstein-Maxwell-scalar, Price-law data,
outgoing radial crossing rays near i+, generic (Luk-Oh averaged lower bound)": not integrable, failing in the g1 slot along the
conormal; uniqueness across is conditional on a continuation. Status suggestion: stays partial (Kerr open).

## Decisions for Leon
1. Accept import synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry (Dafermos 2005, CPAM).
   Recommendation: accept. Caveat: theorem numbers are those of arXiv v3; the lower bound on nu(u, Vbar) imported only as
   "finite and negative" because the fetched rendering was ambiguous.
2. Accept import synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon (Luk-Oh 2019, Ann.
   Math.). Recommendation: accept, or fold into interior.imported-mass-inflation-stability as a new clause (ii''), with that
   Fact's (ii') wording scoped as CB proposes (A4). Caveat: the admissible range of alpha_0 in (5.15) is imported as "the
   range of the source's (5.15)".
3. [Fix round: superseded, see fixes-CA.md; the mass conclusion of (vii) now needs Dafermos's (141).] Clause (vii) combines the two Facts on the rays near i+ and so concludes Hawking-mass blow-up there under the averaged bound,
   which Luk-Oh do not state (Remark 1.10). It follows from their (5.17) and Dafermos's (142) by an identity; flagging because it
   reads as a new literature-level statement. Recommendation: keep, with the referee checking that the two data settings agree
   (both are characteristic data on the event horizon near i+; the entity asks for both sets of hypotheses).
4. Ringstrom's Bianchi IX theorems: not imported (abstract checked; the alpha-limit statement needed was not confirmed). If wanted
   for op.generic-weighted-limit, a later run should read the body (Ann. Henri Poincare 2 (2001), from memory) and first store the
   Wainwright-Hsu to Hubble-normalised-connection dictionary.
5. Boyer-Lindquist 1967 and Carter 1968 (Kerr maximal extension) cited from memory only; no import made or needed.
