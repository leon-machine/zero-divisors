# Maintainer pass after run 2026-12-09-promising (acting for Leon)

LAB = /home/claude/zero-divisors (branch run/2026-12-09-promising). Two maintainer agents, disjoint ownership:
M1 (horizon state, unit audit, conventions; owns store/open_problems.yaml) and M2 (gauge fields, walls). Edit
store/ directly. No git changes, no spawning, no killing processes, no tp repin / lock / build / full six-layer
check (the orchestrator does those). Read first: CONTRIBUTING.md, store/conventions.md, RUN.md, DECISIONS.md,
every verify/*.md, findings/bridges.md, findings/fixes-*.md, and the attackers' "Proposed text for the
open-problem record" and "What the maintainer would change, exactly" sections in findings/attack-*.md. The run's
nine new entities are final: do not change their content.

## Leon's decisions: DECISIONS.md (D1 to D4). Read it.

## Rules (both)
- Applying a drafted patch from colony/runs/2026-12-09-promising/work/<name>/patches/<id>/: diff it against
  store/claims/<id>/ first; confirm the version is current + 1, every stored file is kept (orig-proof-main.tex
  and others), credit and amendments entries are present and well formed (one amendments entry per version);
  then copy it over the store folder. Do not apply work/UB/patches/synthesis.premise-boundary-state-regular-
  at-the-edge (superseded by HA's merged version 4).
- Any other change to an existing entity: version + 1, keep every file, add
  `extraction.maintainer_pass_2026_12_09` {by: maintainer-2026-12-09, date: '2026-12-09', note: one sentence},
  a credit entry (Claude Opus 5.5, maintainer pass, version <new>, source maintainer pass 2026-12-09), and the
  amendments entry the tooling requires.
- After applying or changing a check: flock /tmp/gate-<0|1>.lock python3 colony/runcheck.py <folder>/check.py,
  then flock ... python3 colony/check4.py store/claims/<id>. M1 lock 0, M2 lock 1.
- House style; no agent, run or method names in store text; no em dashes.
- At the end: flock /tmp/gate-<n>.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author
  leon 2>&1 | tail -60; fix errors on entities you touched (pins at stale versions are the orchestrator's
  repin, list them); report the rest.
- Write colony/runs/2026-12-09-promising/maintainer-<M1|M2>.md (each change old -> new version, holds_given of
  each changed premise, not done and why). Reply with its summary in at most 15 lines.

## M1 (lock 0)
1. Unit audit (D3): apply every patch in work/UA/patches/ (11) and work/UB/patches/ (all but the superseded
   (H_E) draft: 5). synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge: UA's patch
   restates clause (iv); also fold in HA's clause (v) wording from findings/attack-HA.md section 5 (updated by
   findings/fixes-HA.md and verify/RH.md: "carrier clauses", the realisation by the double-wedge state within the
   double-wedge family, (HHI-D)), as ONE version 2. Where a patch cites synthesis.two-units-on-the-range-of-a-
   null-projector-and-the-null-vacuum-they-share by claimref without a pin, add the pin @1 only if a check uses it
   (with premise()), otherwise leave it a mention.
2. (H_E) version 4 (D1): apply work/HA/patches/synthesis.premise-boundary-state-regular-at-the-edge (merge its two
   version-4 amendments entries into one if the schema wants one).
3. (P)'s scoped premise (D4): apply work/HB/patches/synthesis.premise-univalence-outside-the-edge-premise (v2).
4. store/conventions.md, "Where the unit stands": replace "They are not identified" (or its sentence) by the ideal
   identity: on the left ideal Cl(1,3)(1 + sigma_3)/2 (bispinor form psi w, w = (1 + gamma_0) q) the right unit
   x I_4 of the stored bispinor kernels equals right I sigma_3 on the even field, and is minus it on the other
   ideal, citing the two-units entity, clause (iii); and one sentence that left I_4 is the chirality-type element
   (it reverses the mass) so gauge-invariant classes for the two units differ at every mass (clause (v)).
5. store/open_problems.yaml, dated 9 December paragraphs merging the attackers' proposed text with the referees'
   corrections: op.massive-dirac-unit-audit (D3: the audit is complete, 243 candidates sorted, the (a) entries
   restated, no stored conclusion fails with the right unit: set status settled if the schema has it, saying the
   success clause is met); op.r-premises-external (double-wedge state, (H_E) v4, residue (HHI-D), scalar HHI
   import; status unchanged unless a success clause is met); op.null-positivity-curved-horizons; op.positivity-
   of-values (de Sitter scope: what the scoped premise now carries). THEN, after M2 finishes (wait for
   colony/runs/2026-12-09-promising/maintainer-M2.md, checking every few minutes; if absent after 40 minutes,
   list it as not done), apply the record text M2 lists there.

## M2 (lock 1)
1. (KF) version 6 (D4): apply work/KB/patches/synthesis.krein-form-premise-indefinite-inner-product-for-gauge-
   fields. Read KB's two flagged points in findings/fixes-KB.md ((a) colour alone covered by Hurth, the whole
   algebra acting together still premised; (b) clause (K4) reworded with the switching function kept): keep them
   if they are faithful to D4, and list for the orchestrator every dependant of (KF) whose text quotes the
   adiabatic limit or (K4) (grep), with what it quotes.
2. Record text (write it in maintainer-M2.md for M1 to apply; do not edit open_problems.yaml yourself):
   - op.qft-non-abelian-gauge-fields and op.qft-loops-and-renormalisation: the one-loop self-energy entity (ghost
     loop restores transversality, Slavnov-Taylor relation of the logarithms, hypotheses (R) and (Sh), scope), the
     chiral-couplings entity (Goldstone couplings from the masses; massless gauge fields vector-like; the chiral
     Dirac loop's -8 a^2 m^2 defect), the anomaly recount (KB: every triangle coefficient zero on the stored
     charges, four weak doublets per generation; global SU(2) count), what (KF) v6 leaves. Status unchanged.
   - op.charged-centre (D2): the residue entity and the Killing-bounded entity; the charged centre admitted as a
     separate named wall class (the entity's name for it), sheaf.tameness v2 untouched, the collar beyond the
     inner horizon for 0 < q < M^2; say whether the success clause is met (it asks for a stored result admitting
     the centre as a wall of a stated type with its completion) and propose the status (settled or partial) with
     one sentence of reason; the orchestrator puts the status to Leon.
   - op.wall-class-invariant: the stable-invariant entity (k = 4 on every side with p <= 4 of L^5(4) and L^7(4),
     the L^5(4) lower bound given the spin class (L2)); what stays open (type (5,1) on L^5(4); p = 5, 6, 7 on
     L^7(4); the value 6 given Stolz neither confirmed nor refuted; the datum); WB's note that the conjectured
     secondary obstruction is scoped to definite sides. Status unchanged.
   - op.order-four-anomaly-and-sixteen: one dated line from KB's bridge rows (a gauged X = 5 - 2N or B - L fixes
     the sixteenth component: (tr X, tr X^3) = (0, 0) on sixteen, (-5, -125) on fifteen; mixed sums with the
     stored generators zero).
3. Optional, only if quick: the reverse cross-citation from synthesis.order-four-structure-on-real-projective-
   walls-and-the-signed-count-modulo-sixteen to the stable-invariant entity (as a note, version + 1).
