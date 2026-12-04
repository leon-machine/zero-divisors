# Maintainer pass, run 2026-12-03-r-theorem (4 December 2026)

Done in the cloud workspace, branch run/2026-12-03-r-theorem, store edited in place. No git state change,
no agents spawned, no process killed, no tp repin / lock / build / six-layer check. All gates under
/tmp/gate-0.lock.

## Summary

(R) is now `proved` at version 5, with one derivation `eternal-and-late-time` that uses the eternal-hole
result and the window theorem and assumes two new postulates. Its derived state:

- effective_status: proved
- holds_given: [synthesis.premise-boundary-state-regular-at-the-edge,
  synthesis.premise-window-reading-of-the-atom-ladders]
- past cone 82, future cone 175 (was 176: the ingoing-sheet collapse result no longer rests on it)

The store does NOT validate clean yet: `tp check --layers 1,2,3` reports 11 errors, all E203 on the eleven
direct dependants of (R) ("assumes -> singularity.r-regularity-fixed-locus: target is not a postulate"),
which are outside my ownership. No error or warning is on an entity I own. See "Not done".

## Entities created or changed

| entity | version | what |
|---|---|---|
| synthesis.premise-window-reading-of-the-atom-ladders | new, 1 | postulate (D2): clauses (W1) ladders are window ladders, (W2) J matched to I_4 with the orientation clause, (W3) state restricted from the continuum, (W4) omega_k the effective Killing weight; names no state and no period; says it is a modelling identification no theorem supplies; what it is for, who uses it, refutation condition |
| synthesis.premise-boundary-state-regular-at-the-edge | new, 1 | postulate (H_E): (H0) Killing flow is the carrier's boost, (H1) gauge-invariant quasi-free, (H2) boost-stationary, (H3) the edge condition in any of forms (a) to (d); time orientation stated; "Strength" paragraph (equivalent to the continuum form of (R) on the exterior half, strictly stronger on the whole generator); scope note for collapse holes (supported, not implied; field-level limit open); refutation condition |
| singularity.r-regularity-fixed-locus | 4 -> 5 | postulate -> proved; displayed relation verbatim; hypotheses named ahead of it; the two notes replaced; derivation, proof-eternal-and-late-time.tex and check.py added; lineage motivated_by -> the collapse entity; credit, amendments (restatement), maintainer_pass_2026_12_04; the "no derivation" sentence of extraction.typing removed |
| synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet | 6 -> 7 | uses edge positive-null-energy-gives-r-premises@9 -> null-vacuum-on-a-horizon-generator@1; uses edge r-loc-needs-sheet-labelled-modes@4 removed (citation kept as a mention); citations in formal (iii), (v) and in proof-main.tex repointed to clauses (i), (ii), (iii) of the null-vacuum theorem; check.py premise() calls follow; orig-proof-main.tex and coverage.yaml untouched |
| synthesis.imported-car-algebra-is-simple-with-trivial-centre | new, 1 | imported Fact (item 6): CAR algebra unique and simple (Bratteli and Robinson vol. 2, Thm 5.2.5), centre the scalars |
| store/open_problems.yaml, op.r-premises-external | record | dated paragraph (4 December 2026) appended to `known`; one attack item appended (the double-limit propagation estimate); eight ids added to `entities`; `source` extended; status stays reformulated |
| store/open_problems.yaml, op.helicity-per-boundary-mode | record | one sentence appended to `known`: (T) is not J3 and is false of the Dirac field at finite distance |

The five run entities were not touched.

## Item 3: (R) in detail

- Check (new, three functions, exact arithmetic, premise() for both postulates and both theorems): window
  modes of the Fermi state at the period in Cl(4,4) give n = 7/25 and 133/1014, weights e^{p w} = 18/7 in
  (2,3) and 881/133 in (5,7), uncorrelated and jointly the product state; on the atom ladder in Cl(1,3) with
  J = e_2 e_3 the displayed relation holds for all four pairs (a, b) at four rotor angles; it fails at twice
  and at minus the period, at the window's end weights, at the other mode's weight, and with the ladder
  reversed; it is even in J; a state at three times the period puts the fitted weight outside the window.
- Gates: runcheck 3 of 3 pass; check4 0 errors, 0 other findings (a first W413 on the control function
  was fixed by pinning its values); tp.lint clean; tp.checkone all pass.
- The link to the collapse entity is `lineage.motivated_by`, not `supports`. A `supports` edge runs from the
  supporting result to the supported one, so the correct one would sit on the collapse entity pointing at
  (R)@5, and that entity is final. Decision for the orchestrator: add `supports:
  [singularity.r-regularity-fixed-locus@5]` to the collapse entity if wanted.
- amendments kind is `restatement` because the formal level's text changed (hypotheses and notes); the
  validator derives the kind from the formal digest. The displayed relation is byte-identical.

## Item 4: holds_given of the ingoing-sheet collapse result

Before (version 6), past cone 230, ledger essential:
hawking.joint-j3-s-wave-reduction, scrambling.intrinsic-clock-ic-flagged-premise, sheaf.tameness,
singularity.c1-curvature-cutoff, singularity.c2-cell-density, singularity.p-univalence,
singularity.r-regularity-fixed-locus, synthesis.c-loc-local-horizon-premise,
synthesis.n-plus-null-ground-state, synthesis.r-lambda-regularity-cosmological-horizon.

After (version 7), past cone 33, ledger absent:
hawking.joint-j3-s-wave-reduction.

So it shrinks from ten postulates to J3 alone, as the audit predicted. runcheck 7 of 7 pass, check4 0
errors (I405 only: J3 declared and untouched, as recorded in coverage.yaml), lint clean. Its amendment is
also declared `restatement`, for the same mechanical reason: two citations inside the formal level were
repointed; what it asserts is unchanged. The derived ledger moved from essential to absent; that is a
consequence of the smaller cone and worth a glance.

## Dependants whose content might be affected

- The eleven direct dependants of (R), all of which pin it as `assumes: ...@4`:
  angle.imported-singularity-papers-state-selection,
  hawking.imported-modular-descent-premises-geometric-normalisation,
  one-relation.imported-single-mode-thermality-modular-period, singularity.chains-state-class-stability,
  singularity.modular-descent, singularity.modular-flow-boundary-modes-holonomy-universal,
  singularity.rate-discharge-hypothesis-iii, state-selection.rate-discharge-hypothesis-iii,
  synthesis.boundary-mode-thermal-entropy, synthesis.quarter-from-temperature,
  synthesis.residue-from-mode-entropy. Each needs the pin moved from `assumes` to `uses` and to @5. Their
  holds_given then lose (R) and gain the two new postulates.
- Content, not only pins: with omega_k read as the effective weight, the relation on one ladder is true at
  any period for one weight. Results that say "the temperature is the same at every mode" with weights
  fixed independently of the state (the hub singularity.rate-discharge-hypothesis-iii), and results that take
  the weights of (Q) (synthesis.residue-from-mode-entropy equality case,
  angle.imported-singularity-papers-state-selection), get their numbers only to within the variance bound
  of the window theorem or by tuned modes. singularity.chains-state-class-stability uses (R) in both
  directions; the theorem route delivers the product member of its class, which is more than (R) said.
- 41 entities call (R) "Premise (R)" in their text and 24 cite it by claimref; the wording "Premise" is now
  loose. The collapse run entity and others say (R) "is not assumed", which stays true.
- synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space clause (i) says the centre fact is "not
  stored as a Fact"; it now is. One sentence and a uses pin there would close it.
- The tp check information line: "this change touches 123 entities; 175 claims and 25 documents depend on
  them and need re-confirmation".

## Not done, and why

1. The eleven E203 errors. Fixing them means editing eleven entities outside my ownership (assumes -> uses,
   pin @5), then repin, which the orchestrator runs.
2. No `supports` edge (see item 3).
3. The new Fact is not pinned by the entity that needs it (that entity is final and its sentence would have
   to change).
4. Credit names the model that did the drafting, Claude Fable 5.2, not Claude Opus 5.5 as MAINTAINER.md
   says. Crediting a model that did not write the text would be a false record; change it if the instruction
   was deliberate.
5. (H_E) carries one clause more than MAINTAINER.md lists: (H0), that the Killing flow acts as the carrier's
   boost. It is hypothesis (E0) of the eternal entity, argued there and not pinned; the derivation of (R)
   needs it, so leaving it out would have left an unnamed hypothesis.
6. The window reading's weight rule (W4) is written so that it names no state or period: the weight is the
   point of the window at which a sharp mode would have the window mode's occupation, in whatever state the
   modes are in. For the I-state this is the window theorem's effective weight. This is my wording of
   "effective Killing weight", not text from the run.
7. The Fact's source: theorem number checked against a secondary source (arXiv 1001.1010 cites Bratteli and
   Robinson Thm 5.2.5 for uniqueness and simplicity); the book itself was not read. The trivial-centre
   clause is the standard consequence, argued in one line in the Fact.

## What this does and does not establish

(R) is a theorem given a regularity premise that is as strong as (R) on the exterior half. The thermal
chain's input has changed form (no period in it) and not strength. For collapse holes the regularity
premise rests on a model theorem; the field-level double limit is open and is now an attack item.
