# Fix round, run 2026-12-15-overextension

The blind referee's report is colony/runs/2026-12-15-overextension/verify/R1.md. Verdicts: both entities SOUND
WITH FIXES. Read the whole report for your entity: it gives the exact fixes, with verbatim replacements.

Rules (BRIEF.md, role: fixer; POLICIES.md section 2):
- Apply every fix in place in your own entity folder under store/claims/. Restate at every level (formal,
  technical, lay, one-liner, proof) where a fix touches a statement. Rebut only with a computation.
- Run ONLY `python3 colony/runcheck.py store/claims/<id>/check.py`. Never check4.py, tp.lint, tp.checkone,
  tp.mutants, validate_draft or `tp check`: the orchestrator reruns the gates centrally and returns failures.
- Every pinned premise is cited with \claimref in proof-main.tex where it is used, with a premise() call in
  each check function that relies on it; checks keep exact pinned values.
- No git state changes; no edits to any existing store entity, store/open_problems.yaml or
  store/conventions.md; no assumes edges, imports or postulates; no spawning; no killing processes.
- Write colony/runs/2026-12-15-overextension/findings/fixes-<your-name>.md: each fix, what changed and where,
  any rebuttal with its computation, and "check4: pending (orchestrator)".

## The new id of entity 1 (both fixers)
Entity 1 is retitled as the referee asks and its id is changed to match, before anything is merged:
    old: synthesis.kasner-bounce-group-three-null-axes-a-switch-and-the-era-map-as-translation-and-reciprocal
    new: synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model
TA renames its own folder (plain `mv`, not git) and changes the `id:` line and every self-reference (check.py,
coverage.yaml, proof). TB uses the new id wherever it cites entity 1.

## Both entities
- The scale. No level may say that the dictionary holds "exactly in the normalisation Q = -C" or that "a
  scale of the form is chosen". The referee's counterexample (form 2G with the frame n_0 = t_2/2, n_inf = t_3,
  e = -a_1/2) shows the choice is the dilation of the frame of the model (the circle of inversion), not the
  normalisation of the form. Use the referee's wording (R1.md section 4).
- The lattice. L is fixed by the three Taub lines up to scale; the integers come from the axes, not from the
  transport. Say that, and not "a lattice is chosen", where the text speaks of the lattice itself; the four
  choices of the adversarial findings (which reflections count, which wall normalisation, primitive and even,
  which integer hyperbolic plane) are choices of what is read on it and stay as stated where they are stated.
- The past cone holds scrambling.indifference-structural-premise-series through the wall-counterterm remark of
  synthesis.bkl-bounces-no-framewise-invariant (iii), which neither entity uses: add the referee's sentence
  (R1.md section 9) at the end of the extraction note.

## TA: entity 1
- (vi)(a): replace as in R1.md section 4 (see "The scale" above).
- (vii)(a): the argument shows only that functions on the orbits are invariant under the law. The converse
  holds for unordered epochs with u > 1, through (b) and (c). Use the referee's replacement (R1.md section 6).
- Point 3a: add that only s_1 is a bounce; the exchange x_23 that realises the stored reciprocal is a
  relabelling of two axes, so the part of the era map that the transport accounts for carries no dynamics.
- Replace "the orbit stops where the read-out refuses" (frame-dependent wording) as the referee asks.
- Title: "Kasner bounces and axis relabellings: integer fractional linear maps, a line model"; id as above.
- Prior art: fix the ambiguous "group of the three reflections is PGL_2(Z)" (say which three reflections);
  attribute Gamma_0 to the classical group of the ideal triangle (level 2), from memory.
- (v), the switch: add that it rests only on L containing the hyperbolic plane over Z, and that Cl_Z(2,1) of
  the orthonormal frame sits inside the ring of L with index 16 (the referee's computation; pin the 16 in a
  check).
- (vi)(b): add that the two even completions are exchanged by an isometry preserving the era lattice.
- Keep clause (iii)(b) (the bounce is the identity modulo 2): entity 2 will pin yours for it.

## TB: entity 2
- After the sentence on the "group of signed directions" in (iii) and (v): add that it holds for any classes
  that span the lattice modulo 2 and does not fix the signature.
- Prior art from memory: cut "chapter 5", "Damour and Hillmann 2009 for the rank 3 algebra" and the definite
  "is the generalized spin representation" (say "is of the same shape as", from memory, or cut).
- Pin entity 1 at version 1 under its NEW id for the shared fact that the bounce is the identity modulo 2;
  cut your duplicated statement to a citation with \claimref and a premise() call where a check relies on it.
  Wait until the folder under the new id exists before you run your check.
