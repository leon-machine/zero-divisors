# Maintainer pass after run 2026-12-04-top-problems (acting for Leon, the maintainer)

LAB = /home/claude/phys-graph (branch run/2026-12-04-top-problems). Two maintainer agents, disjoint
ownership, M1 (tameness) and M2 (the state premises and the Krein form). Edit `store/` directly in this
cloud workspace. No git state changes, no spawning, no killing processes, no tp repin / lock / build /
six-layer check (the orchestrator does those). Never touch the user's computer.

Read first: CONTRIBUTING.md, store/conventions.md, this run's RUN.md, verify/RSK.md, verify/RH.md,
verify/RT.md, findings/bridges.md (its "Collisions" and "Synthesis" sections), the findings files of the
attackers whose entities you use (sections "What would make the target premise a theorem" and "Decisions
for Leon"), and the eleven run entities AFTER the fix round (they are final; do not change their content
except where this brief says).

## Leon's decisions (4 December 2026)
- DT. sheaf.tameness is re-kinded from postulate to definition; its assumes edges become `about`. Scope
  note: neutral centres in; the charged centre (counted in r) and the Kerr ring faces out.
- DP. (P) singularity.p-univalence becomes proved (version 3), scoped to stationary and late-time states,
  from SA's entity, assuming (H_E) (only (H0), (H2) used) and the window reading; a scoped namesake premise
  keeps the dependants (H_E) does not cover (de Sitter and pre-ascent cases).
- DK. (KF) is split: free clauses cited as proved; the premise keeps only (K3) and the existence of a
  nilpotent Krein-self-adjoint interacting charge (formal series, commuting with the scattering operator)
  with covariant propagators in loops.
- DQ. (Q) restated: state clause marked derived, premise content only the weight clause (the phase flow at
  Killing time 2pi/kappa acts as the grading); the sentence "adopted as a consequence of" corrected.

## Rules (both agents)
- Changing an existing entity: version + 1, keep every file, add under `extraction` an entry
  `maintainer_pass_2026_12_04: {by: maintainer-2026-12-04, date: '2026-12-04', note: <one sentence>}`, and a
  credit entry `- name: Claude Fable 5.2 / role: maintainer pass, <what> / version: <new> / source: maintainer
  pass 2026-12-04` (lint W221 otherwise).
- A dependant whose only change is an edge moved (assumes -> uses at a newer version of a now-proved
  premise, or assumes -> about) still gets version + 1, the extraction note and the credit entry.
- New entities: copy the format of existing ones of the same kind; credit Leon Butler (decision) and Claude
  Fable 5.2 (maintainer drafting); `ai_involved: 'yes'`.
- House style: no em dashes; never "honest"/"honestly"; never "load-bearing"; Q(v); declared macros; no
  agent, run or method names in store text.
- After changing a check: `flock /tmp/gate-<0|1>.lock python3 colony/runcheck.py <folder>/check.py` and
  check4 on the folder. M1 uses lock 0, M2 lock 1.
- Validation of your own entities: `flock /tmp/gate-<n>.lock python -m tp.lint <id> --store store` for each
  entity you changed; at the end, one `flock /tmp/gate-<n>.lock python3 -m tp check --store store --layers
  1,2,3 --keep-going --author leon 2>&1 | tail -80`, fix every error on entities you own, report the rest.
- Write colony/runs/2026-12-04-top-problems/maintainer-<M1|M2>.md: every entity created or changed (old ->
  new version, one line each), holds_given of each changed premise after the change, anything not done and
  why. Your reply is that file's summary.

## M1: tameness (lock 0). Ownership: sheaf.tameness, its direct dependants (the entities whose derivations
assume it), the three T entities' cross-citation lines only, and NO edits to store/open_problems.yaml.
1. Read how the schema represents a definition (kind `object`, status `defined`; see CONTRIBUTING.md and
   existing `obj.*` entities, and whether a non-`obj.` id is allowed for an object). Prefer keeping the id
   sheaf.tameness if the validator allows it (43 text citations). If it does not, create
   `obj.sheaf.tameness` with the same statement, retire `sheaf.tameness` to store/tombstones.yaml with
   `replaced_by`, and repoint every `\claimref{sheaf.tameness}` and every edge.
2. Restate it as a definition at every level; add the scope note of DT and the convention the referees
   asked for: first order is counted in a named defining function, and the determinant criterion needs the
   Gram entries smooth in that function (the Kerr ring faces: smooth in the square root, simple zero of the
   determinant, corank two). Cite the three T entities.
3. Every direct dependant: move `sheaf.tameness@<v>` from `assumes` to `about` (remove the `assumes:` key
   if it becomes empty); version + 1, note, credit. Check each dependant's check.py: if it calls
   premise("sheaf.tameness"), decide by reading the tooling whether premise() accepts a definition; if not,
   remove the call (and only that).
4. If the T entities pin or claimref tameness, align them (text only).
5. Write the proposed open-problem record changes (op.kerr-ring and op.eigenbundle-class-of-degenerations:
   "qualifies" sentence; a new record op.charged-centre if TB's findings propose one) into maintainer-M1.md;
   the orchestrator applies them.

## M2: the state premises and the Krein form (lock 1). Ownership: (KF) and the stored results whose assumes
edges to (KF) are repointed, (H_E), (P), the new namesake premise, (Q), the direct dependants of (P) that
are repinned, and store/open_problems.yaml (all records except those M1 proposes).
Order (bridges.md synthesis): (KF) first, then (H_E)@2, (P)@3, (Q)@4, records last.
1. (KF) version + 1: restate per DK; cite KA's and KB's entities for the free clauses and for positivity
   under formal deformation; keep (K3) and the interacting-charge existence (with covariant propagators in
   loops) as its only content; keep status postulate. Repoint the assumes edges of the stored self-adjoint
   BRST charge and quartet-homotopy results (and, if their proofs use only the free statement, the
   interacting spin-statistics result named in bridges L5(b)) to `uses` of KA's entity; add "nonzero" to
   "null momentum" where KB asked. Do not change KA's or KB's entities.
2. (H_E) version 2: per bridges C1: (H1) becomes a hypothesis of form (d) of (H3) only (HB's null-vacuum
   entity removes it for forms (a), (c) and normality); scope (2) for collapse holes cites HA's entity, in
   the scaling limit for finitely many channels, given (Had), (G), (S), (A). Status stays postulate.
3. (P) version 3: status proved; derivation from SA's entity; assumes (H_E)@2 and the window reading;
   wording scoped to stationary and late-time states with the even-extension normal form for the rest.
   Then the namesake premise for the dependants (H_E) does not cover: read the four entities bridges.md
   synthesis item 3 names, confirm by their proofs which really need (P) outside (H_E)'s scope, create ONE
   new postulate `synthesis.premise-univalence-outside-the-edge-premise` (or a better id) stating (P) for
   exactly those systems, and move those dependants' assumes edge to it. Every other direct dependant of
   (P): assumes@2 -> uses@3, version + 1, note, credit. Add a check.py to (P) if it has none (exact
   instances reached through its premises).
4. (Q) version + 1: per DQ and HB's split entity (after its fixes): state clause marked derived (cite the
   split entity), the weight clause as the premise's whole content, the "adopted as a consequence of"
   sentence corrected (RH item A: the v3 one-period identification is a decision, compatible with the Gibbs
   state; do not call it wrong). Status stays postulate.
5. store/open_problems.yaml: dated paragraphs (4 December 2026) on op.r-premises-external (HA, HB),
   op.residue-killing-weights (HB), op.helicity-per-boundary-mode if relevant, op.hypothesis-s (SB's
   paragraph: the spin route is closed), op.qft-non-abelian-gauge-fields and op.qft-loops-and-
   renormalisation (KA, KB), op.curvature-coupling-across-subjects (KB decision 2, alpha = 1 a convention),
   using the attackers' proposed text corrected by the referee verdicts. Also apply M1's proposed record
   changes if maintainer-M1.md exists by the time you reach this step; otherwise list them as not done.
   Do not create records for the pr.* labels (bridges C9); list that as a decision.
