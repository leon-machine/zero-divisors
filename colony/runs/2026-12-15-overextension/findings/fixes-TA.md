# fixes-TA: fix round for entity 1 (referee R1, verdict SOUND WITH FIXES)

Entity, new id: synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model
(old id: synthesis.kasner-bounce-group-three-null-axes-a-switch-and-the-era-map-as-translation-and-reciprocal).
Folder: store/claims/<new id>/ (entity.md, proof-main.tex, check.py, coverage.yaml). Version stays 1.
Every fix of R1.md and FIXROUND.md for this entity is applied. No rebuttal. The referee's two computations were
repeated and are now pinned in the check (the index 16; the form 4Q with the frame t2/2, t3, -a_1/2).

Gate run in this round (the only one allowed): `python3 colony/runcheck.py store/claims/<new id>/check.py`:
7 of 7 PASS. check4: pending (orchestrator). lint, checkone, mutants: pending (orchestrator).

## 0. Rename
- Folder moved with plain `mv` (no git); `id:` line changed. No other self-reference existed: check.py,
  coverage.yaml and proof-main.tex never named the id (grep for "kasner-bounce-group" in the folder: no hit).
  The stale __pycache__ of the old folder was removed.
- Title: "Kasner bounces and axis relabellings: integer fractional linear maps, a line model" (82 characters),
  in entity.md and in the first line of the check's docstring.
- attack-TA.md is left as written (history); it names the old id and the old titles.

## 1. The scale (R1 section 4; FIXROUND "Both entities" and "(vi)(a)")
Accepted in full: my clause was wrong as worded. Repeated the referee's computation in the check
(`scaled_model(F(4), US)`): for the form 4Q with n_0 = t2/2, n_inf = t3, e = -a_1/2: Q'(e) = 1,
n_0 .' n_inf = -1, X(ue) = N(u)/2 at eight parameters, e_+ = (t3 - t2)/2, acting as u -> 1/u. So the dictionary
holds for a form that is not Q = -C, and what is chosen is the dilation of the frame.
- formal (vi)(a): the last two sentences replaced by the referee's text (with the rational frame for 4Q named);
  the opening now says "with the DeWitt form itself and the same origin"; the clause heading is "Scope: what
  the model does not supply" (was "the scale and the third generator are chosen").
- formal Setting: the sentence that said the identification of the reciprocal depends on the factor of the form
  now says the null cone, reflections, group and orbits do not depend on it, the values of Q and the Gram
  matrices scale with it, and (vi) says what the model needs beyond the form, a dilation of its frame.
- technical: replaced by the referee's sentence ("Two things the model does not supply. The scale: ...").
- one-liner: "the scale and the third generator are chosen, not derived" replaced by "the dilation of the model's
  frame is a choice and the integers come from the axes, not from the transport".
- extraction note, item (2): rewritten ("only for the frame of the model in which the epoch step is a unit
  translation ... not the factor of the form ... with the origin at the lattice vector t2 this is Q = -C").
- proof (vi)(a): the sentence "so q = 1: the form is Q = -C" replaced by the argument: the frame divided by the
  square root of lambda serves for lambda Q; the frames (k n_0, n_inf/k) are dilations of one another; with the
  origin fixed at t2 the step has square lambda, so q = 1 exactly for lambda = 1.
- check (vi): two new pinned lines (factor 4 and, as a control of the routine, factor 1); GA.check label and
  module docstring updated; coverage.yaml updated.
No level now says "exactly in the normalisation Q = -C" or "a scale of the form is chosen" (grep: the only
"chosen" left in the formal level is "What is chosen is the dilation of the frame").

## 2. The lattice (FIXROUND "Both entities"; R1 section 5 and section 12)
- formal (vi)(b): "So neither the completion Theorem nor integrality selects L: the third generator c_32 does"
  replaced by "So the completion Theorem gives no lattice, and integrality of G alone does not give L", followed
  by the referee's addition (the two even lattices are exchanged by an isometry preserving A; integrality of Q
  and least determinant fix L up to that symmetry; the three Taub lines fix it; the third generator is supplied
  by the axes, not by the completion).
- technical, one-liner, extraction note: "the integers come from the axes, not from the transport"; the note
  adds that L is not the lattice of an orthonormal frame (index 2) and its ring is not an integer Clifford
  algebra (it contains one with index 16).
- proof (vi)(b): added that the reflection in a_1 - c_21 preserves A and z, so it exchanges the two even
  lattices and the two odd ones. (The check already pinned that reflection.)

## 3. (vii)(a), the non sequitur (R1 section 6)
Accepted: the inclusion of law orbits in group orbits gives only "functions on the orbits are invariant".
- formal (vii)(a): replaced by the referee's text (converse for unordered epochs with u > 1, through (b), (c)).
- proof: (a) now proves only the stated direction; the converse is proved after (c): irrational parameters
  above 1 in one orbit have coinciding iterates; the rational ones lie in one orbit and each reaches u = 1
  (stored clause (ii)); every orbit meets u > 1. It says that for labelled epochs and Gamma_0 the converse is not
  proved.
- technical: "functions on the orbits of the group are invariant under the law, and for unordered epochs these
  are all the invariants". One-liner: "the invariants of the law on unordered epochs".
- coverage.yaml: both directions listed as the proof's.

## 4. Point 3a: only s_1 is a bounce (R1 section 3 (a))
- formal (iv): the referee's sentence added at the end (the translation R and the reciprocal exist as maps of u
  only after the ordering convention; the reciprocal is a relabelling; the identification describes the stored
  law, it does not derive it).
- technical: added ("Only the first of these is a bounce ... derives none of it").
- lay: one clause added (the reciprocal is only a swap of the names of two directions).
- one-liner: "(an exchange of two axes, a relabelling)" after "the transported reciprocal"; "bounces and
  relabellings of the axes generate" (was "bounces and exchanges of axes").
- extraction note, item (1): added. Proof (iv): added, with the citation of the stored clause for the potential.

## 5. "The orbit stops where the read-out refuses" (R1 section 3 (b))
- formal (iv): replaced by the referee's sentence (in this frame ... relabels the stored stop at a Taub point
  and does not explain it).
- technical: replaced by "the stored end of a rational orbit at a Taub point is, in this frame, the ideal point
  of the model". Extraction note item (3): same.
- proof (iv): says the stored orbit stops because no exponent is negative, and that in the frame (3,2,1) the
  line of t3 is the origin.

## 6. (v), the switch (R1 section 5)
- formal (v): added the referee's two sentences (it uses only that L contains the hyperbolic plane over Z; the
  ring of the orthonormal frame, a copy of Cl_Z(2,1), lies in A_L with index 16).
- technical and extraction note: the same in words.
- proof (v): the index derived by hand (e_+ = -v - w, e_- = v - w, e_+ e_- = 2vw - 1: coordinate determinant 4
  on {1, v, w, vw}, twice, so 16).
- check (v): new pinned line: the eight blades of the frame have integer coordinates in the basis of A_L and
  |determinant| = 16 (`det_frac`, exact). Computed here before pinning: 16, as the referee found.

## 7. Prior art and wording of the note (R1 section 2, section 11)
- "the group of the three reflections is PGL_2(Z)" replaced by: the group generated by s_1, x_12, x_23 (one wall
  reflection and two exchanges of axes) is PGL_2(Z); the group of the three wall reflections is its level-2
  kernel, the reflection group of the ideal triangle with vertices at the three Taub points (classical, the
  billiard of Chitre and Misner; from memory).
- "Registered before computing:" replaced by "Tested:"; "the bounce group" in the note replaced by "the group
  generated by the bounces and the relabellings of the axes".

## 8. Past cone (R1 section 9)
The referee's sentence on scrambling.indifference-structural-premise-series is the last sentence of the
extraction note.

## 9. Transport ledger (R1 section 10)
The last sentence of the formal level is the referee's replacement (the missing trigger named: a definite line
has no isotropic vector). The proof's ledger sentence is brought into line.

## 10. Kept as asked
Clause (iii)(b) (the bounces act trivially on L/2L) is unchanged, with its check line, for entity 2 to pin at
version 1 under the new id.

## 11. For the orchestrator
- Not run here, by the rules: check4, lint, checkone, mutants. New integer literals inside check functions are
  pinned values (16; the factor 4 and its expected e_+ = (0, -1/2, 1/2); the control at factor 1).
- The two corrections of R1 section 12 to the run's verdict ("a scale is chosen", "a lattice is chosen") apply
  to my findings file attack-TA.md too (sections 2.5, 4 under K2, 8): read them with this file. In particular
  K2 (a) should read: the choice is the dilation of the model's frame, not the factor of the form; and K2 (b):
  the integers come from the axes, the completion gives no lattice, and given the era lattice the even
  completion of least determinant is unique up to the symmetry of that lattice.
- Decisions for Leon raised by the referee and not mine to settle: bkl-bounces-no-framewise-invariant does not
  name the indifference premise in its own cone; the build's derived ledger reports "essential" where the text
  says "convenient".
