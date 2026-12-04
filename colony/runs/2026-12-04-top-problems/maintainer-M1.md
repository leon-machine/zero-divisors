# Maintainer pass M1: tameness (run 2026-12-04-top-problems, decision DT)

Done in the cloud workspace only, under lock 0. No git state change, no repin, lock or build. Not touched:
store/open_problems.yaml, store/.tp-lock.json, store/labels.yaml, store/tombstones.yaml, M2's entities.

## Summary
- `sheaf.tameness` is now a definition: kind `object`, status `defined`, version 1 -> 2, id KEPT. The schema
  ties `defined` to kind `object`, and nothing in the validator, lint or loader requires an `obj.` prefix
  (ID_RE and the folder scan do not look at it; only `tp/extract.py` uses the prefix, to mint new ids). The
  folder moved from `store/claims/sheaf.tameness` to `store/objects/sheaf.tameness` (the loader finds
  entities by kind folder). No tombstone, no repointing of citations.
- All 22 direct dependants: `sheaf.tameness@1` moved from `assumes` to `about`, version + 1, extraction
  note, credit entry. No uses or assumes edge into tameness is left; 22 about edges.
- The three T entities: citation lines aligned (text only, still version 1).
- Validation: `tp.lint` on tameness, the 22 dependants and the three T entities: 0 errors, 0 warnings.
  runcheck on the 17 changed check.py: all functions pass. check4 on the 21 dependants that have a check:
  0 errors each. `tp check --layers 1,2,3 --keep-going --author leon` on the store: 0 errors, 5 warnings,
  none on an entity I changed in content (W215 x5, on run entities; the one on the doubling entity is its
  proof not citing `sheaf.gauge-field-cometric`, which predates this pass and is not a cross-citation line).

## holds_given after the change
- `sheaf.tameness`: object, effective status `defined`; it is no longer a premise, so nothing holds given it.
- 19 of the 22 dependants now hold given no postulate beyond the foundation. Three keep one:
  `dark-energy.imported-walls-sphere-theorem`, `dark-energy.sheaf-papers-wall-soldering-variables` and
  `synthesis.radical-normal-tame-wall-is-a-regular-initial-surface-whose-smoothness-selects-no-state` hold
  given `scrambling.indifference-structural-premise-series` (the first by its own assumes edge, the other two
  through a premise).
- Store-wide, on my own traversal of uses and assumes edges: 964 claims have no non-foundation postulate in
  their past cone after the change (not compared with a before count; the orchestrator's build gives the
  authoritative figures).

## Entities changed (old -> new version)
- sheaf.tameness 1 -> 2: claim/postulate -> object/defined; statement restated as a definition at all four
  levels; counting-function convention and scope note added; cites the three T entities, the stored
  Schwarzschild instance and the invariant-form lemma.
- dark-energy.imported-walls-sphere-theorem 6 -> 7 (assumes keeps the indifference premise)
- dark-energy.sheaf-papers-wall-soldering-variables 9 -> 10
- odd-extensions.imported-tame-walls-exceptional-algebra-residue 4 -> 5
- sheaf.conservation-degeneracy-absolute-form 4 -> 5
- sheaf.degeneration-sheaf 6 -> 7
- sheaf.exceptional-algebra-deformation-normal-cone 5 -> 6
- sheaf.metrics-residue-square-root-twist 5 -> 6
- sheaf.one-sided-completion 4 -> 5
- sheaf.tame-wall-induction 5 -> 6
- sheaf.tame-walls-are-two-sided 3 -> 4 (no check.py)
- synthesis.definite-side-rung-count-on-every-quarter-turn-lens-wall-is-the-level 1 -> 2
- synthesis.definite-side-rung-count-on-the-quarter-turn-lens-wall-of-dimension-five 1 -> 2
- synthesis.lens-space-wall-rung-count-sees-the-integral-twist 6 -> 7
- synthesis.lens-space-walls-need-more-rungs-than-the-mod-two-height 3 -> 4
- synthesis.radical-normal-tame-wall-is-a-regular-initial-surface-whose-smoothness-selects-no-state 4 -> 5
- synthesis.three-rungs-do-not-complete-the-quarter-turn-lens-walls-on-any-side 1 -> 2
- synthesis.twisted-wall-induction-conserves-dying-line-class 2 -> 3
- synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial 2 -> 3
- synthesis.wall-class-one-rung-obstruction 3 -> 4
- synthesis.wall-rung-count-is-height-of-dying-line-class 2 -> 3
- tower.answers-iteration-question 5 -> 6
- tower.wall-package 5 -> 6
In 21 of the 22 the `assumes:` key became empty and was removed. Each got the extraction entry
`maintainer_pass_2026_12_04` and a credit entry (Claude Fable 5.2, maintainer pass, new version).

Run entities, text only, version unchanged (1):
- synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class: "Hypotheses
  \claimref{sheaf.tameness}" -> "Definition ..."; the note's "a definition stored as a postulate" dated.
- synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order: the same wording
  in clause (ii)(a) and twice in the note.
- synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces: the same in
  clause (ii) and the note; and the closing sentence of the formal statement, which said the two stored
  Kerr-ring theorems "are recorded in the graph as holding given sheaf.tameness", now says they have the
  definition in their past through the same three entities, "it is a definition, not a premise, and no
  clause here uses a tame wall" (the old sentence became false with the re-kind). The note's matching
  sentence and its decision (2) are marked moot in the same way.

## check.py and coverage.yaml
`premise()` itself resolves an object (lib/tp_premise.py searches the objects folder), but layer 4 raises
E404 for any id a check touches that no derivation lists under uses or assumes, and an `about` entry is not
counted. So the call had to go. Removed, and only that line: 25 calls of `premise("sheaf.tameness")` in 17
check.py files (none used the return value). Three coverage.yaml files excused tameness under
`untouched_premises` (the dimension-five and three-rungs lens results and tower.answers-iteration-question);
those entries were removed, since W127 fires for an excuse naming no declared premise.

## Proposed open-problem record changes (for the orchestrator or M2 to apply; not applied by me)
1. op.kerr-ring, attack item dated 18 November (the paragraph ending "... and no completion statement
   applies, the Kerr cometric not degenerating at the ring."). Append after that sentence:
   "(Qualified, 4 December 2026.) That sentence is about the cometric as it stands, and it depends on the
   profile: in the class of diagonal rescalings of the smooth null frame on the double cover there are two
   regimes, the nondegenerate one with weights $(\tfrac12, -\tfrac12, 0, 0)$
   (\claimref{synthesis.kerr-ring-blow-up-forced-cover-fixed-order}) and a corank-one one with weights
   $(\tfrac12, 0, 0, 0)$, in which the two open annuli $\cos\psi \neq 0$ of the exceptional set are
   boundary-tame, and tame on the double, counted in $\rho$, of Schwarzschild type with mass $M\cos\psi$ on
   one sheet and of negative-mass type on the other, joined at faces $\cos\psi = 0$ of corank two
   (\claimref{synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces}).
   So the ring is not a tame wall (Definition \claimref{sheaf.tameness}, scope), and it is not free of
   degeneration either."
   And add to `known`, as a dated paragraph: "(4 December 2026.) Open after the corank-one profile: whether
   the degeneration sheaf and the one-sided completion of the two annuli extend over the faces, where the
   dying entry $-\rho/\sigma$ is unbounded and changes sign; whether the deck transformation, which
   exchanges the annuli and the two wall types, is the gluing datum; weights depending on $\psi$." Add the
   Kerr corank-one entity to `entities`.
2. op.eigenbundle-class-of-degenerations, `known` (sentence "No completion statement applies, because the
   Kerr cometric does not degenerate at the ring.") and the attack item closed on 18 November ("No completion
   statement applies, since the Kerr cometric does not degenerate at the ring."). Append to each:
   "(Qualified, 4 December 2026: true of the cometric as it stands and of the nondegenerate profile; in the
   corank-one profile the exceptional set carries two boundary-tame annuli joined at corank-two faces,
   \claimref{synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces}. The
   negative answer on the winding number is not affected.)"
   The word is "qualifies", not "corrects", as the referee asked.
3. New record (the adversarial tameness findings propose it; wording corrected by the referee's verdict
   that the order is relative to the counting function):
   ```yaml
   - id: op.charged-centre
     title: "The charged centre: which function counts the order, and which wall it is"
     area: walls
     kind: research
     difficulty: substantial
     status: open
     source: "The tameness results and Leon's decision of 4 December 2026 (tameness a definition; the charged centre counted in the background radius is outside it)"
     statement: >-
       At the centre of a static spherical gauge field with charge parameter $q \neq 0$ the unweighted
       Killing-time entry of the cometric is of order two in the background radius $r$, so the centre is not
       a tame corank-one degeneration counted in $r$ (Definition \claimref{sheaf.tameness}, scope). Counted
       in the dying entry itself the same module is first order, with quotient signature $(0,3)$ and far
       side $(0,4)$, a wall of another type than the neutral centre's $(1,2)$ and $(2,2)$
       (\claimref{synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order}).
       Decide whether that wall is admitted as a wall of the series, and by what selection.
     why: >-
       The tame-wall theorems are applied at neutral centres only. No stored result applies one at a charged
       centre, and the rule for the counting function decides whether any can.
     known: >-
       (4 December 2026.) Order two counted in $r$, determinant $-r^{2}$; first order counted in the dying
       entry, type $(0,3)\,|\,(0,4)$; within frames whose angular generators are a pure power of the collar
       coordinate no coordinate makes the unweighted profile first order when $Mq \neq 0$; no
       Painlev\'e-Gullstrand gauge exists there; the exceptional weights are $(-\tfrac12, \tfrac12,
       \tfrac12)$, off the Kasner variety (all in the result cited in the statement). The charge is a
       parameter of the field; no electromagnetic field is treated.
     attack:
       - >-
         The weighted limit of the rotation-gauge field at a charged centre and its residue relations (the
         analogue of $\sum p = \sum p^{2} = 1$ with the Maxwell stress as source).
       - >-
         Whether a principle replacing rain-boundedness selects the module in which the centre is first
         order, and whether the wall of type $(0,3)\,|\,(0,4)$ has a completion with the stated far side.
     success: >-
       A stored result that either admits the charged centre as a wall of a stated type with its completion,
       or shows that no selection principle of the series reaches it.
     entities:
       - synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order
       - sheaf.tameness
     added: '2026-12-04'
   ```
   Field names follow the existing records; I did not validate this block against the record schema, since
   I may not edit the file. `area: walls` is an existing area.
4. Not proposed as a record: the `pr.tameness` text in the constructive findings (bridges C9: no records
   for pr.* labels). Its open item, hypothesis (X) or rather Setting (B) for variable-weight boundary data,
   could go to op.generic-weighted-limit as a dated paragraph; that is M2's file and Leon's call.

## Not done, and why
- Wording inside the 22 dependants and other citing files still calls tameness a hypothesis or premise
  ("Under the tameness hypothesis (T1) to (T3)", "Hypotheses \claimref{sheaf.tameness}" in five places,
  "Premise \claimref{sheaf.tameness}" in one). The brief limits dependants to the edge move, and T04 itself
  prints it as Hypotheses 2.1, so the words are not wrong; a wording pass is a separate decision.
- `synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope`
  lists `sheaf.tameness@1` in its proof text among the postulates it tested (a table, not an edge). Not a
  direct dependant, so not touched; it now names a definition as a tested postulate at an old version.
- `dark-energy.imported-walls-sphere-theorem/coverage.yaml` still says "tameness in general is the premise,
  not tested" in an `omits` line. Left (a coverage judge's text).
- `note.sheaf.boundary-tameness-stated`: the bridge file suggested the convention sentence go there. It is
  outside M1's ownership; the convention is in the definition itself instead. The note can cite it later.
- The doubling entity's W215 (proof never cites `sheaf.gauge-field-cometric`): content of a run entity,
  outside "cross-citation lines only". For the orchestrator.
- `store/.tp-lock.json` still records `sheaf.tameness@1` under assumes for the dependants and the old kind;
  the repin and lock are the orchestrator's. `store/labels.yaml` keeps `T04:hyp:tame -> sheaf.tameness`
  (still correct, the id did not change).
- The edge interior.gauge-trajectory-unipotent-ray -> singularity.type-n-only-type-n (the adversarial
  findings' decision on Kerr results holding given tameness) is moot after the re-kind and was not touched.
- Layers 4 to 6 store-wide, mutation tests beyond check4 on my folders, and the site build were not run.
- One thing to watch at build time: this is the first object whose id does not start with `obj.`. Lint
  and layers 1 to 3 accept it; I did not run docgen, the site or the MCP server against it.
