# Maintainer pass after run 2026-12-21-price (acting for Leon)

LAB = /home/claude/zero-divisors (branch run/2026-12-21-price). One maintainer agent (M1, lock 0), on Claude Opus 5.5.
Edit store/ and the one proposal directly. No git changes, no spawning, no killing processes, no tp accept / repin /
lock / build / full six-layer check: the orchestrator runs those. Read first: CONTRIBUTING.md, store/conventions.md,
this run's RUN.md, DECISIONS.md, REPORT.md, verify/R1.md, findings/fixes-walls.md, findings/attack-dyadic.md (its
section on the integer CAR order and its proof), findings/attack-adversary.md (its test a1b on the same corollary),
findings/attack-states.md and findings/attack-walls.md (their "Decisions for Leon" and any proposed record text).

## Rules
- Changing an existing entity or note: version + 1, keep every file, add an `extraction.maintainer_pass_2026_12_22`
  entry {by: maintainer-2026-12-22, date: '2026-12-22', note: one sentence}, a credit entry (Claude Opus 5.5,
  maintainer pass, version <new>, source maintainer pass 2026-12-22), and the amendments entry the tooling requires.
  Copy the form from an entity that an earlier maintainer pass changed.
- A new imported entity: copy the form of synthesis.imported-whitney-product-formula-and-projective-space and of
  synthesis.imported-steenrod-cup-one-square-is-a-natural-cohomology-operation (status imported, references in
  store/references.yaml, the flag "cited from memory, primary texts not read" wherever that is the case).
- After changing a check: flock /tmp/gate-0.lock python3 colony/runcheck.py <folder>/check.py, then
  flock /tmp/gate-0.lock python3 colony/check4.py <folder>.
- House style; no agent, run or method names in store text; no em dashes; never "honest", never "load-bearing";
  Q(v) for the square of a vector; every statement in GA language or with a declared outside_ga.
- At the end: flock /tmp/gate-0.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon
  2>&1 | tail -60; fix errors on entities you touched; list stale pins for the orchestrator's repin.
- Write colony/runs/2026-12-21-price/maintainer-M1.md (each change old -> new version; anything not done and why).
  Reply with its summary in at most 12 lines.

## Work
1. D2. Create the imported Fact for the mod-2 Kunneth formula as the proposal uses it (the cohomology ring of a
   product of finite complexes with coefficients in the field of two elements is the tensor product of the factors'
   rings; state exactly the form clause (4) of the proposal needs and no more), id of the form
   synthesis.imported-<short-name>, with its sources named and flagged as cited from memory. It is topology with no
   GA formulation: declare outside_ga {kind: imported, why: ...}.
2. D1 with D2. In proposals/synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs/: replace the
   named hypothesis (K) by the pinned Fact at every level (id unchanged, version stays 1, it is not yet in the
   store): derivations.uses gains the Fact at its version; "proved given (K)" becomes "proved, given the imported
   Fact" with the Fact cited by claimref where the levels cite entities; the check gains premise() for the Fact in
   the function that uses the Kunneth step. Change nothing else in its content. Rerun runcheck and check4 on it.
   Do not move it into store/: the orchestrator runs tp accept.
3. D4. Add one sentence to note.one-relation.two-presentations-differ-over-the-integers (version + 1): in the
   integer CAR order (the integer span of the monomials in the null pairs) every primitive idempotent of k modes has
   2-adic valuation exactly -k, by the stored inclusion of twice that order in the orthogonal order together with
   clause (vi) of synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring; and
   that over the ring with one half adjoined the valuation depends on the Witt basis. First check the two-step
   proof in findings/attack-dyadic.md yourself; if it does not hold as stated, write the true statement or add
   nothing and say why. Cite the codes entity by claimref; check the cone creates no cycle.
4. Records in store/open_problems.yaml (one dated 22 December paragraph each, in the record's existing style;
   statuses unchanged):
   - op.wall-class-invariant: the store has no product of tame walls; on the product of wall data the rung count is
     subadditive on definite sides and bounded on powers (cite the accepted entity by id); the normalised count is
     identically zero, so it is not a new invariant of the kind the problem asks for; classical, transport-absent.
   - op.positivity-of-values: a product rule across the stored rung copies, added to additivity, leaves exactly the
     product states over the stored scalars, fixes no weight, supplies no sign and depends on the split (computed
     for two and three modes, proved for every number of modes in the run's findings, not filed as an entity); it
     gives nothing for (P) or for premise (Q).
5. D3: nothing to do; do not create an object for "product of wall data".
