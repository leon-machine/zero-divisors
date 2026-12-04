# Referee brief, run 2026-12-04-known-solutions

LAB = /home/claude/phys-graph (branch run/2026-12-04-known-solutions). Read colony/BRIEF.md (role: referee) and
the sections "Request", "Imports", "How results are filed", "Language rules" and "Standards" of this run's
RUN.md. You are blind: do NOT read colony/runs/2026-12-04-known-solutions/findings/ or work/. Read the store
directly (labcli is slow), the entities under review and what they cite.

For each DERIVED entity: check every proof step and every pin at its version; past cone (no postulate unless
named); run the check (`flock /tmp/gate-<n>.lock python -m tp.checkone <id> --store store`) and break it with
two targeted perturbations of your own (copy check.py to verify/<your-name>/); recompute one key number or
identity your own way in exact arithmetic; hunt hidden hypotheses, overclaiming at any level, labels stronger
than the text, standard results presented as new.
For each IMPORTED entity: open the source yourself (WebFetch the arXiv abstract or full text, or the
publisher page) and check that the stored statement says what the source says, in the source's scope and
hypotheses, at the cited theorem number; that the GA restatement does not strengthen it; that the extraction
note records what was read. A statement stronger than the source is OVERSTATED; one you cannot confirm is
UNCLEAR with what you tried.
Verdicts: SOUND, SOUND WITH FIXES (exact fixes), OVERSTATED (true weaker statement, at every level), WRONG
(counterexample), UNCLEAR. Write colony/runs/2026-12-04-known-solutions/verify/<your-name>.md. No store edits,
no git state changes, no spawning, no full-store check, no killing processes.

## RH (lock 0): the horizon state
- synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit
- synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge
- synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field
- imports: synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields,
  synthesis.imported-haefner-hawking-effect-for-dirac-fields-in-a-collapse-to-kerr-newman
Points: (1) the gauge-covariance entity's clause (i) makes the fibre complex with I_4 acting by LEFT
multiplication; for a massive field left I_4 maps mass m to -m (store/conventions.md "Where the unit stands":
on a massive Dirac line the unit is the right unit). Decide; check the eternal-hole entity's clause (iii) for
the same. (2) Eternal hole clause (i): a Kruskal gauge putting the whole r > 0 extended field on one flat chart;
check it, since stored texts say the whole generator lies beyond one flat chart. (3) Clause (v) of the eternal
hole: is it vacuous if no Killing-invariant Dirac Hadamard state exists across the bifurcation sphere (open)?
Is that said at every level? (4) Smooth Vaidya field: global hyperbolicity of O, (S), (A), fast accretion
v1 - v0 < 4M. (5) The all-channel bound: operator norm or graph norm, and is "all channels" stated with the
right norm in title and one-liner?

## RWJ (lock 1): weights, count, bosonisation, gauge
- synthesis.every-array-has-the-matsubara-frequencies-and-the-weight-clause-is-their-real-time-copy
- synthesis.area-law-repointed-to-the-noether-charge-entropy
- synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon
- synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two
- imports: synthesis.imported-spherical-harmonic-decomposition-of-the-sphere,
  synthesis.imported-hodge-decomposition-theorem
Points: (1) Matsubara entity: Fourier coefficients 2/(w - I_4 nu_n); the "definition, not a consequence" wording
(is the weight clause an identification premise rather than a definition?); (iv)(b) needs Euler's product for
cosh (from memory) and a no-multiplicative-anomaly remark. (2) Area law: S_W independent of matter Lagrangians
quadratic in the fields on vacuum; the spinor Noether-charge argument (argued only?); value uses need alpha = 0.
(3) Current-boson: the Schwinger cocycle coefficient I_4/2pi; the KMS step labelled argued; the neutral-sector
restriction of the isomorphism (charge lattice); hypotheses (M), (SH) named wherever used. (4) Regge-Wheeler:
recompute one gauge-change formula; the sharpness claim at L = 0 or 2.

## RK (lock 0): gauge fields
- synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops
- synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density
- synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field
- import: synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
Points: (1) Gauge change: the on-shell dressing is IR divergent (name an IR photon mass?); closed-loop shift
needs a shift-invariant scheme; scope abelian. (2) Tree tensor: the classical Born series identified with the
quantum tree amplitude (from memory) labelled as such? (3) Zero-momentum subtraction: Ward-Takahashi pair exact;
t^-5 falloff and IR at zero loop momentum; F_2(0) = alpha/2pi with no regulator; is (Cov) named in title or
one-liner? (4) Hurth import: scope (Yang-Mills with Dirac fermions, formal, switching function kept, no
adiabatic limit) stated exactly; page range from memory flagged.

## RC (lock 1): the Cauchy horizon
- synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon
- synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon
- imports: synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry,
  synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon
Points: (1) r'' = S r for every spherically symmetric field; recompute at one jet. (2) Clause (vii) combines
Dafermos and Luk-Oh to give Hawking-mass blow-up, which Luk-Oh's Remark 1.10 says they do not prove: do the
two theorems' hypotheses hold on the same rays, data class and gauge? (3) The scale-slot entity: sigma'' = q
sigma along any null free-fall line; the semiclassical clause is conditional on (SC); is (SC) in title and
one-liner? (4) Luk-Oh overlaps the stored interior.imported-mass-inflation-stability (ii'): duplicate or new
content? (5) The L^1-Schouten versus L^1-Christoffel distinction.
