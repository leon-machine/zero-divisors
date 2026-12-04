# Referee RC: the Cauchy horizon (run 2026-12-04-known-solutions)

Blind: findings/ and work/ not read. Entities read in full (entity.md, proof-main.tex, check.py), with the
formal statements of every pinned premise. Pins checked against the store: all six pins of each derived entity
match the current versions (weak-null-crossing@5, tipler-threshold-sharp@5, imported-tractor-connection@3,
imported-gtg-dictionary@2, gtg-tractor-gauge-field@1, charged-vaidya@2, HWZ Fact@1, the two new imports @1).
Past cones: both derived entities inherit the four foundation postulates (premise-the-bit,
minimal-non-commutativity, superposition-over-the-integers, continuum-completion-premise) through their stored
premises (the crossing theorem, the sharp threshold, the GTG tractor theorem and charged Vaidya all carry the same
four); no new postulate is introduced. Lint: 0 errors, 0 warnings on all four. checkone: 10/10 and 4/4 pass
(logs in verify/RC/). check4 not run by me (no orchestrator log seen).

Sources read this session: arXiv abstract gr-qc/0307013 and the v3 PDF (three summarising fetches, targeted at
Theorems 1.1, 1.2, 11.1, 12.4, (141), (142), (148), (149), footnote 22); the Princeton record of the CPAM paper
(58(4), 445-504, 2005, doi 10.1002/cpa.20071, confirmed); arXiv abstract 1702.05715 and the v2 PDF (two fetches:
Remark 1.10, Theorems 5.1, 5.4, 5.5, Remark 5.2, (4.1)); the Annals page (190(1), 1-111, 2019, doi
10.4007/annals.2019.190.1.1, confirmed).

## Verdicts

| entity | verdict |
|---|---|
| synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry | OVERSTATED |
| synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon | SOUND WITH FIXES |
| synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon | OVERSTATED (clauses (v), (vii) and one-liner); (i)-(iv), (vi) sound |
| synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon | SOUND WITH FIXES (wording at technical, lay, one-liner) |

## 1. Dafermos import: OVERSTATED

The central defect: clauses (a) (finite range of V, Upsilon > 0 on the horizon), (b) (finite NEGATIVE limit of
nu) and (c) (bounded variation (148)) are stated under p > 1 alone. In the source they are proved only under the
extra condition (141), that the integral of kappa(u, v) dv over [V, infinity) is finite for 0 < u < U5. Section 11
splits into the case (141) holds and the case it fails for all u; the proof says "We will omit the proof in the
case where (141) does not hold" and "Assume then (141)"; (142), the bound A(u) < nu(u, Vbar) < -a(u) < 0, and
(148) are all derived in that branch; Theorem 11.1 itself says only "C^0 metric g~ ... If (141) holds, then g~
can be chosen non-degenerate". Footnote 22: "If the conditions of the theorem of the next section hold, then
(141) necessarily holds", i.e. the pointwise lower bound (149) implies (141).

Counterexample to clause (b) as stored: Reissner-Nordstrom data (phi = 0, r = r_+ on the event horizon, nu = -1 on
the ingoing segment) satisfy every hypothesis of the Fact with any p > 1. The source states that RN "belongs to
the latter case" (141 fails). Directly: in RN, kappa = 1 everywhere (d_u kappa = 0, kappa = 1 on the horizon), so
d_v log|nu| = (2/r^2)(M - e^2/r) -> (2/r_-^2)(M - r_+) < 0 as r -> r_-, and nu(u, v) -> 0 exponentially along every
outgoing ray: nu(u, Vbar) = 0, not negative. (Also visible from Luk-Oh's (5.1)-(5.3): d_u r_RN -> 0 at the RN Cauchy
horizon.)

Also, the extraction note's "Not confirmed: the exact form of the lower bound on nu(u, Vbar)" can now be
confirmed: A(u) < nu(u, Vbar) < -a(u) < 0, constants locally uniform in u, under (141).

Exact fixes (true weaker statement):
- formal, after "If p > 1": insert "and if (141) holds, i.e. $\int_{V_0}^{\infty}\kappa(u, v)\,dv < \infty$ for
  $0 < u < U$, where $\kappa = -\Upsilon/(4\nu)$ (independent of the labels: $\kappa\,dv$ is invariant under
  $v \mapsto V$ and $\kappa$ under $u \mapsto u'$)". Then (a), (b), (c) as written, with (b) sharpened to
  "$-A(u) \le \nu(u, \bar V) \le -a(u) < 0$ with $A, a$ locally uniform in $u$" if desired.
- clause (d): add "(the lower bound implies (141), the source's footnote 22, so (a) to (c) hold under it)".
- add a sentence: "Without (141) the source gives only continuity of $r$, $\phi$ and the metric (Theorem 1.1) and
  omits the proof; for Reissner-Nordstrom data (141) fails and $\nu(u, \bar V) = 0$."
- (b) title "(The transverse derivative of the radius.)": nu = d_u r is the derivative ALONG the generators of
  the Cauchy horizon {V = Vbar} (tangent d_u), not transverse. Rename "(The derivative of the radius along the
  horizon's generators.)"; same in technical ("the transverse derivative of the radius has ...").
- (d) "no extension of the field to the Cauchy horizon then has a derived metric of class C^1": source says the
  extensions of Theorem 1.1 ("depicted above") cannot have C^1 metric; Luk-Oh Remark 1.10 confirms the Hawking-mass
  obstruction is to C^1 extension in spherical symmetry. Write "no spherically symmetric extension through the
  Cauchy horizon, of the kind in (a), has a derived metric of class C^1".
- U: the source uses (0, U4) for (d) and (0, U5) for (a)-(c); say "U <= min(U4, U5)" in the note.
- one-liner: insert "given (141) (implied by the lower bound)" after "near $i^{+}$"; lay: delete "and is not torn
  apart" (a tidal-finiteness reading, Ori-type, not in this theorem; C^0 alone does not give it).
- locator: add "Section 11 (condition (141)), footnote 22".

Citation, DOI, theorem numbers 1.1, 1.2, 11.1, 12.4 and equations (142), (148), (149) confirmed (arXiv v3).
Normalisation (Upsilon = Omega^2, scalar field rescaled) and the relation kappa(1 - mu) = lambda: correct
(recomputed: 1 - mu = -4 lambda nu / Upsilon).

## 2. Luk-Oh import: SOUND WITH FIXES

Confirmed: Theorem 5.1 (s > 1, (5.12) |phi| + |d_v phi| <= E v^-s on the event horizon, metric extends
continuously to CH+ = {V = 1}, d_v bounds C v^-s, d_u bounds C|u|^-s for u + v >= A); Theorem 5.4 (s > 2, (5.15),
conclusions (5.16), (5.17) lambda/Omega^2 -> -infinity for u < u_lambda); Theorem 5.5 ((5.18), (5.19) on
CH_1^+ minus its endpoint); Remark 1.10 ("our proof of Theorem 1.5 does not show the blow up of the Hawking
mass"). The label-invariance of lambda/Omega^2 under v -> V is correct; under u -> u' it scales by a positive
constant on each ray, so the -infinity survives. Positivity of Omega^2 at CH+ is not stated in words but follows
from |log Omega - log Omega_RN| bounded.

Fixes:
- (5.15) exponent: the source's non-integer exponent is alpha' with alpha_0 := ceil(alpha') in [3, 4s - 2); (5.15)
  is int v^{alpha'} (d_v phi)^2 = infinity and (5.16) uses log_+^{alpha_0}. The formal and source_formal write
  v^{alpha_0} with "non-integer alpha_0": replace by alpha' and state the range on ceil(alpha').
- Theorem 5.1 also assumes the transversal bound (5.14) |d_U phi|(U, 1) <= E on the ingoing segment: add "with
  $\partial_U\phi$ bounded there" after "on an ingoing null segment".
- (c): the hypothesis of Theorem 5.5 is "the maximal development of an admissible Cauchy data set" (two-ended,
  with omega_0 > 2 in the source's definition), not characteristic data "of this class". Write "For the maximal
  development of admissible two-ended Cauchy data (the source's definition, with $\omega_{0} > 2$)".
- Recommended (useful to the dependent result): record in the note that Theorem 5.1's bound on d_u(r - r_RN) gives
  no sign for d_u r at CH+, since d_u r_RN -> 0 there; this is why lambda/Omega^2 -> -infinity, which is
  (mu - 1)/(4|nu|) -> infinity, does not by itself give mu -> infinity.
- references.yaml LukOh2019a has doi: null; the Fact gives 10.4007/annals.2019.190.1.1 (confirmed). Maintainer may
  fill the key (append-only rule prevents the attacker from doing it).

Point (4), overlap with interior.imported-mass-inflation-stability (ii'): not a duplicate. (ii') states, for
two-ended data, continuity across CH+ and GENERIC failure of L^2_loc Christoffel symbols (Luk-Oh I and II
together). The new Fact states CONDITIONAL ray-wise conclusions under the explicit averaged lower bound, from part
I alone: (b) is local near i^+ and has no counterpart in (ii'); (c)'s continuity and (5.18) overlap the ingredients
of (ii'). Either keep both with a cross-reference in each note, or fold (b) and (c) into the existing Fact as a
clause (ii''), keeping the explicit hypothesis (5.15) (the genericity belongs to part II, not imported here).

## 3. Area radius as removal function: OVERSTATED in (v), (vii) and the one-liner; core sound

Point (1), r'' = S r. Checked every step of (i)-(iv). Recomputed independently (sympy, exact, signature (-,+,+,+),
polar angles, general functions Upsilon(u, v), r(u, v); script /home/claude/scratch/RC/recompute.py):
standard Raychaudhuri R_kk + 2 r''/r = 0 identically for k = (c/Upsilon) d_v; with the store's sign
(Ric_store = -Ric_formula, Ric_formula unchanged by g -> -g; de Sitter calibration consistent) S = -R_kk/2 and
r'' - S r = 0 identically. One rational jet: Upsilon = 1 + uv + v^2/2, r = 2 + u - v/3 + v^2/5 at
(u, v) = (1/3, 1/2), c = 5/3: S = 1446400/3962203, r = 133/60, r'' = 72320/89373, S r - r'' = 0 exactly. Also
recomputed: 1 - 2m/r = -2 r' l(r) identically; RN Maxwell part l.Sch(k) = -e^2/(2 r^4), k.Sch(k) = 0, R = 0; the
scalar parts S = -4 pi phi'^2, l.Sch(k) = -(8 pi/3) phi' l(phi) by hand from Sch = -4 pi Dphi Dphi + (2 pi/3) Q g.
Clauses (i)-(iv) are correct for every C^2 spherically symmetric field, as claimed, and are standard (correctly
labelled: no novelty claimed for them).

Perturbations of the check (copies in verify/RC/pert/, results.txt), each caught:
- a1 store sign flipped (Rs = +Ric): fails store_sign, schouten_split, area_radius_solves_removal, matter.
- a2 non-affine tangent k = c d_v: fails radial_frame_parallel, schouten_split, area_radius_solves_removal.
- a3 g_uv = Upsilon instead of Upsilon/2: fails frame, schouten_split, hawking_mass, wave (r'' = S r itself still
  passes, correctly: it is independent of that normalisation).
- a4 sign of l(r) phi' in the wave identity: fails wave_identity.
Weakness: the check uses bare assert, not GA.check (house rule says report through GA.check); lint does not
flag it. check_label_invariance pins "l(r) < 0 fixed", which is exactly the hypothesis at issue below.

Point (2), clause (vii) versus Luk-Oh Remark 1.10. Same rays: yes (both families are the outgoing rays near the
event horizon near i^+; Dafermos u in (0, U), Luk-Oh u < u_lambda with u -> -infinity at H+). Same gauge: yes,
compatible (Luk-Oh Remark 5.2 allows the gauge d_v r/(1 - mu) = 1 on the event horizon, which is Dafermos's
kappa = 1; the ratio lambda/Upsilon is label-free on each ray). Same data class: the intersection is nonempty
(s > 2 gives Dafermos's p = s > 1; one must ask also for |phi| decay, (5.14) and (5.15)), and (vii) asks for both.
BUT the mass conclusion needs |nu| bounded away from zero on the ray: 2m/r = 1 + 2 r' l(r) and Luk-Oh's
lambda/Upsilon -> -infinity is (mu - 1)/(4|nu|) -> +infinity, which is satisfied by mu -> infinity OR by nu -> 0.
That is precisely the gap behind Remark 1.10 (Theorem 5.1 bounds d_u(r - r_RN) by C|u|^-s and d_u r_RN -> 0 at
CH+). The proof closes it with the stored Dafermos clause (b), which (section 1) holds only under (141); and the
only route to (141) in either source is the POINTWISE bound (149) (footnote 22). So "no pointwise lower bound is
needed" is not established: (vii)'s Hawking-mass conclusion is proved only under (141), and whether the averaged
bound (5.15) implies (141) (equivalently nu(u, Vbar) != 0) is open here.

Clause (v) inherits the same gap: its proof uses Fact (a) (finite V-range, Upsilon > 0), (b) (nu bounded and
bounded away from zero, for l(phi) bounded and for (2) <=> (3)) and (c) (bounded variation), all of which need
(141). With (141) added every step of (v) checks out (finite affine parameter, r_min > 0, continuous frame,
R integrable via (148) and the wave identity, Tipler bound by monotone convergence, the four equivalences, the
one-sided use of the crossing theorem's clause (3), f = (2m - r)/(2 r^2 l(r))). Clause (vi) is then sound, since
(149) implies (141).

Exact fixes:
- (v): replace "Under the hypotheses of Fact ... with $p > 1$" by "Under the hypotheses of Fact ... with
  $p > 1$ and its condition (141) (automatic under the lower bound of its clause (d))".
- (vii), true statement: "If the field satisfies the hypotheses of clause (b) of [Luk-Oh], then along every
  outgoing radial ray in the region of that clause $r' \to -\infty$ at the Cauchy horizon and
  $\int^{s_c}|S|\,ds = \infty$, so (1), (2) and (4) fail. If the field also satisfies the hypotheses of (v),
  including (141), then on every such ray in the region of (v) the divergence is in the $\mathfrak g_1$ slot along
  $n$, the Hawking mass tends to infinity along $\gamma$, and the crossing statement of (vi) holds. The pointwise
  lower bound is replaced by (141); the sources prove (141) only under the pointwise bound, and whether the averaged
  bound implies it is not settled." (Remark: the first sentence needs only Luk-Oh: r continuous and Upsilon > 0 at
  CH+ from Theorem 5.1, r' = c lambda/Upsilon. The slot statement also follows from Luk-Oh alone, since
  int|d_v phi| dv <= C int v^-s < infinity and d_u phi is bounded on each ray by Theorem 5.1, which gives R
  integrable; only the Hawking mass needs (141).)
- proof of (vii): "with $l(r) = (2/c)\nu$ tending to a finite negative limit (Fact ...(b))" must cite (141).
- one-liner: "on Dafermos's scalar-field Cauchy horizon every approach-side crossing hypothesis holds, transport
  is unique iff the Hawking mass stays bounded on the ray" overclaims twice: (141) is missing, and uniqueness ACROSS
  needs a continuation that is not constructed; what (v) proves is that every parallel tractor has a limit at the
  horizon iff the mass stays bounded. Suggested: "Along an outgoing radial light ray of a spherically symmetric
  field the area radius solves the removal equation ($r'' = Sr$), so on Dafermos's scalar-field Cauchy horizon
  (given his integrability condition on kappa) every approach-side crossing hypothesis holds, parallel tractors have
  limits iff the Hawking mass stays bounded on the ray, and under mass inflation, or Luk and Oh's averaged lower
  bound with that condition, the divergence is only in the nilpotent slot along the conormal."
- technical: "with Dafermos's limit of the transverse derivative of the radius, the Hawking mass is unbounded on
  those rays" -> "with Dafermos's negative limit of the derivative of the radius along the horizon's generators,
  available under his condition (141), the Hawking mass is unbounded on those rays"; also add (141) where the
  technical says "Dafermos's theorems supply the rest".
- extraction note: "the L^1 condition is boundedness of the Hawking mass on the ray" add "(given (141))"; add
  (141) to the decisions list.
- Regularity, minor: the crossing theorem asks "smooth on either side"; the entity assumes C^2 Upsilon, r. The
  crossing theorem's proof uses only a continuous Schouten map on the approach side, so C^2 suffices, but say so or
  assume smooth data.

Point (5), L^1-Schouten versus L^1-Christoffel. The distinction is drawn correctly. The crossing theorem needs
continuous D-transport along the curve and integrability of the remainder R plus the Tipler condition on S; it
never asks for Christoffel symbols in L^1. On outgoing radial rays the parallel frame is explicit
(k = (c/Upsilon) d_V, l = (2/c) d_u, e_x, e_y), so continuity of Upsilon > 0 and r at CH+ gives continuous
D-transport with no integrability of Gamma^V_VV = d_V log Upsilon. (The angular symbols Gamma^x_Vx = d_V r/r and
Gamma^u_xx, which blow up under (5.19), are still L^1 along the ray because d_V r has a fixed sign near CH+.)
Non-integrability of S = Sch(k, k) along the ray is the same object as Luk-Oh's C^2 obstruction (their Step 5: a
Ricci component blowing up in a parallel frame along a geodesic), so the entity's reading of (5.18) as test (4)
failing ray by ray is consistent. Statements about L^s_loc Christoffel symbols on open sets (Cameron and Sbierski,
cited from the open problem, not verified by me) do not conflict with transport along a single curve. No kill
condition C1 fires: the entity assumes only C^0 plus the source's estimates, not a refuted regularity. The one
regularity it over-assumes is in its imported Fact (nu bounded away from zero without (141)), which is a scope
error of the import, not a regularity the literature refutes.

## 4. Scale slot: SOUND WITH FIXES

Checked (i): with A V = (n_inf ^ k).V - (n_0 ^ p).V one gets sigma' = k.mu, mu' = -rho k + sigma p,
rho' = -p.mu, so sigma'' = -rho Q(k) + q sigma (k parallel, A' has no scale component); consistent with the stored
crossing theorem's N_v and with the sharp threshold's w' = -nu rho, rho' = -nu S w. (ii) is the sharp threshold's
scalar argument with q for nu^2 S; Volterra/Picard bound, the 2/3 lower bound and the divergence in (c) are
correct. (iii) Euler exponents correct. (iv) q_cl = 0 on radial null rays (independently confirmed by my RN
curvature computation: k.Sch(k) = 0); the affine rescaling T(k, k) = c^2 T_VV ~ C/t^2 is correct; the HWZ Fact
pinned states exactly "V affine, C state-independent and generically nonzero".

Point (3): (SC) is named in the title ("given (SC)") and in the one-liner ("given hypothesis (SC)"): yes.

Perturbations (verify/RC/pert/): b1 sign of N_p flipped: scale-slot check fails; b2 one "null" tangent made
timelike (5,3,3,0): fails; b3 Maxwell projector sign swapped: RNdS check fails. Weakness: checks 2 and 4 are
largely self-confirming arithmetic (a list compared with the formula that generated it; pi replaced by 3 in a sign
test); they do not test the entity's analytic comparisons, which live in the proof text. Acceptable, but not
evidence for clause (iv)'s comparison.

Fixes (overclaim at technical, lay, one-liner):
- one-liner "overriding every classical exponential tail" -> "larger near the horizon than every classical
  exponential tail of the charged Vaidya result".
- technical "a classical statement that the semiclassical term overrides at every beta" -> "a classical statement;
  given (SC), the semiclassical term is larger near the horizon at every beta (the semiclassical term on the Vaidya
  field itself is not claimed)".
- lay last sentence "So that uniqueness holds only classically." -> "So that uniqueness is a classical statement;
  whether it survives the quantum term on that field is not decided here."
- Recommended addition to the note (an unexpected link with the area-radius entity): for any spherically symmetric
  field meeting (SC), the area radius obeys r'' = q r on the radial ray (clause (ii) of the area-radius entity), so
  by clause (ii)(c) here r has no finite positive limit at s_c: for C > 0 and exact inverse-square behaviour
  r -> 0. So a backreacted spherical field meeting (SC) has no Cauchy horizon of positive area along that ray; its
  "crossing" is into a Tipler-strong singularity, in line with HWZ's own reading. This bears on K3 and on whether
  "the RNdS Cauchy horizon" is the right name under (SC).
Novelty: sigma'' = P(k, k) sigma along null geodesics is the classical projective-parameter equation (flagged by
the entity as prior art from memory); the trichotomy is the stored one transplanted. Transport-absent: stated.

## Duplicates and contradictions between the proposals
- No contradiction between the two derived entities; they meet at the scale/removal equation (the solutions y of
  the removal equation are the scale components, and r is one of them on radial rays), which is the link above.
- The Luk-Oh Fact partly overlaps interior.imported-mass-inflation-stability (ii') (see section 2).
- The Dafermos Fact's corrected scope (141) should be propagated to the area-radius entity before either is
  accepted; accepting the Fact as written would put a false statement (nu(u, Vbar) < 0 for RN data) in the store.
