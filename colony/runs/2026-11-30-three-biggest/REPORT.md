# Report, run 2026-11-30-three-biggest

Request (Leon, 30 November 2026): "look at the 3 biggest open problems in the physics graph - go and solve
them. Note the latest additions and approaches. Look for novel approaches."

Targets: the three of the six problems ranked most consequential on 24 November that had not had a two-sided
attack: op.einstein-from-the-field-theory (with the clauses it shares with op.derive-loc-and-r-loc),
op.the-number-n and op.descent-state-and-spectrum.

Outcome in one paragraph. None of the three is solved: no problem meets its own success clause. Six results
were established, reviewed blind and accepted after fixes; four of the six are negative or independence
results. What changed is the map of each problem: for Einstein's equations, exactly which two clauses remain
underived and what each named hypothesis buys; for N, a proof of freedom on a stated scope together with the
finding that the store's premise identifies two numbers that differ by the vacuum value of the rung
potential; for the spectrum, two explicit models on the present postulates and the death, at stated places,
of every mechanism tried.

Method: the standing method with one problem per cluster. Six attackers (Claude Fable 5.2), a constructive
and an adversarial one per problem, each starting from the additions of 24 to 27 November, with kill
conditions registered in RUN.md and in each findings file before computing. A bridge pass by the orchestrator
(findings/bridges.md). Three blind first-pass referees (Claude Opus 5.5), one per problem, each with
independent exact recomputation on fresh data; one fix round by the authors; two blind second passes (Claude
Opus 5.5) on everything the fix round changed, their small fixes applied centrally; then a store-level fix
(citations of pinned premises, one contradiction of premises, two language warnings). One attacker was cut
off by a usage limit and resumed from its saved state.

First-pass verdicts: five SOUND WITH FIXES, one OVERSTATED (the band-data result, restated at every level and
renamed). Second pass: all six ACCEPT WITH SMALL FIXES; nothing returned to an author.

Central gates after the last edit: see "Gates" at the end.

## What was established

### E. op.einstein-from-the-field-theory (status unchanged: open)

1. synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
   (adversarial; SOUND WITH FIXES, then ACCEPT WITH SMALL FIXES). Transport-absent.
   - proved: for null k and v orthogonal to k the rotor 1 + kv/2 fixes k and moves each transverse trace-free
     map by a displacement; a coupling of the helicity-two mode is covariant exactly when the source maps k to
     a multiple of k.
   - proved given the pole form (P) of soft emission: one coupling for all matter, or none. So covariance with
     Premise (TT) alone allows no coupling at all (kill condition E3, second half, fired).
   - proved given (TT), the stored response (R) and a named hypothesis (U), one generator for the pair and for
     matter: the trace-free stress is a source on the cone, with one constant. (U) is strictly stronger than
     (TT) and close to the conclusion.
   - four exact independence models, each recomputed by the referee on its own engine: A, a scalar admixture
     (the source clause; needs the constant reset, changes the cone coupling observably, negative energy for
     one sign); B, unequal couplings (closes as field equations at every order; fails under one generator by
     (c - c^2)); C, a fourth-order term with a massive mode (first order; also changes the static coupling);
     D, a conserved self-source quadratic in the curvature at second order, not a local reparametrisation
     (rank 12 against 13 on a hand list of 21 fields; the referee confirmed it on 201 machine-generated
     fields). Kill condition E4 fired on the scope "all stored first-order conditions and (TT), without the
     affine condition".
   - argued: the extension of C and D to all orders; "the shortest list of hypotheses" is a summary of the
     models, not a theorem.
   - found and not filed: the converse of the first law at first order holds, and saves no premise.
2. synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order
   (constructive; SOUND WITH FIXES, then ACCEPT WITH SMALL FIXES). Transport-absent.
   Hypotheses: (CAN) canonical variables on all six spatial components (more than (TT) grants); (CON) the four
   first-order constraints sourced by the matter's energy and momentum densities; (DS) the equal-time
   relations, proved for the scalar field identically and for the stored Maxwell stress on divergence-free
   fields, not done for the Dirac field; (LOC2) at most two derivatives and no coupling of the momentum or of
   derivatives to matter; (FC) closure with unknown structure constants; classical brackets; first
   nontrivial order only.
   - proved: with matter alone the constraints do not close.
   - proved, ranks computed exactly and reproduced by the referee on its own engine and on a wider basis (54
     unknowns): closure is a system of rank 35 in 44 constants; the solution space has dimension 9 (seven
     redefinitions, a kinetic direction, a response direction); the normal form is unique: kinetic term,
     ten-term potential, response through the whole spatial stress, one constant.
   - proved: two kinds of matter close only with weights in {0, 1}.
   - proved by exact finite computation: the forced terms are the time components of the stored Einstein map
     through second order (the matter side of the momentum components proved for the scalar field, argued
     otherwise).
   - computed (found in review): without matter closure ties nothing; the kinetic and potential terms close
     separately (rank 29 in 38). The one constant comes only from matter with momentum and stress.
   - proved: squares of the first-order curvature drop out of every bracket at this order (model D's freedom
     in canonical form). Kill condition E1 fired in part: no family inside the two-derivative ansatz,
     curvature squares free outside it.
   What the two say together (referee's point 6, both Readings aligned): (CON) contains the first-order source
   clause that model A shows independent; closure with (CAN) plays the part of one generator and derives the
   response; (CON) excludes model C and (LOC2) model D. Neither result derives the source clause or the bound
   on derivatives. Derived, given the hypotheses: the second-order terms of four of the ten equations, the
   whole-stress response, the one coupling. Open: both clauses, the six dynamical equations, cubic and higher
   orders, matter with spin, the quantum terms of the equal-time relations.
   The mechanism is Hojman, Kuchar and Teitelboim's (1976, not read); the result is new to the store, not to
   physics.

### N. op.the-number-n (status left open; the referee supports "partial": decision D3)

3. synthesis.audited-scale-relations-under-the-rescaling-that-moves-n-at-fixed-g
   (constructive; SOUND WITH FIXES, then ACCEPT WITH SMALL FIXES). Transport-absent.
   - mechanical audit: 2477 entities read, 748 matching a symbol class, all 74 postulates sorted, 1685
     formulas extracted. Read one by one in unique forms: the table (381), the relations with a sum (244),
     the record values, seven failing or excluded formulas. Sorted by heuristic only: 788 formulas. Postulates
     read in full: 13 of 74. Proofs, statements in words and joint consequences are not covered.
   - proved, given the stored D-term theorems and hypothesis (V0) (one constant makes the rung vacuum
     source-free): a family of de Sitter fields on which the table's 31 monomial relations and the relations
     with a sum hold while N, the level and the Majorana scale vary independently. The family is a model of the
     premises, not of the record (its tree spectrum, m_h = M_Z, is excluded).
   - proved: the exponent matrix has rank 28 in 38 quantities; the independence of the level and the Majorana
     input from the rank is immediate (one row each), the content is in the exact family.
   - computed: with Lambda restored the anomaly-corrected equation gives N^2 >= 508/(45 pi) under its
     hypotheses, and no value; three exact models with whole horizon counts.
   - argued: no stored invariant selects a counting rule; the selection claim fixes the level, not the count.
   Kill condition N1 did not fire on any asserted relation; N2 did not fire (argued).
4. synthesis.de-sitter-rate-and-frozen-point-norm-differ-by-the-vacuum-value-of-the-rung-potential
   (adversarial; SOUND WITH FIXES, then ACCEPT WITH SMALL FIXES). Transport-absent.
   - proved, given the stored frame equation with matter (F) and minimal coupling (Min), both pinned to
     stored results: the D-term part of the rung potential is positive at the stored vacuum, its stress is
     V* times the identity, and the vacuum solution is the de Sitter field of rate H_dS^2 = Q(I) + (8 pi G/3)
     V*. So there are two numbers: N_I from the frozen point's norm (the premise's definition, the lift
     locus, the promotion's multiplier) and N_dS (horizon area, entropy, count, the record), with
     N_dS^-2 = N_I^-2 + (8 pi/3) G^2 V*.
   - computed from the record: the D-term value is above (83 GeV)^4 unconditionally and above (121 GeV)^4
     when the charged pair is at least as heavy as the W; with a non-negative added invariant N_dS < 3.5e33
     against the record's 1e61; equality of the two numbers needs a cancellation to about one part in 1e55.
   - proved (exact models): the stored freedom theorem's "every (N, level) is realised" holds for N_I and
     fails for N_dS in its own models; with a free constant both numbers are free; at fixed constants the two
     rates agree at one norm at most when the added invariant has a quadratic term, at every norm or none
     when it has not, and on an interval only with the excluded tree spectrum.
   - argued: the global pair (Lambda is the charge of the functional's one symmetry on the pair; the
     conjugate time cannot be pinned at a wall, its advance diverging on the radiation, dust and Kasner
     fields); nothing filed on it.
   This is the textbook tree-level cosmological-constant problem located in the store, and the entity says
   so at every level. N's freedom is not refuted; the premise's identification of the record's number with the
   frozen point's norm holds only if a constant is tuned.
   Closed leads (kill conditions N3, N4 fired): Sorkin's fluctuation relation (no Poisson law, no zero mean,
   and a varying Lambda conflicts with the registered w = -1); the integrality lead (83 exact counts listed
   before comparing, none in the measured interval).

### S. op.descent-state-and-spectrum (status unchanged: reformulated)

5. synthesis.band-data-of-the-descent-two-models-against-the-postulates-and-later-sources-on-a-scope
   (constructive; OVERSTATED at first review, restated at every level and renamed; then ACCEPT WITH SMALL
   FIXES). Transport-absent.
   Scope: first order in the slice data; free test fields on a radiation-type collar, nothing at the wall;
   the 74 entities of status postulate at listed versions.
   - proved: two explicit descents with locally the same stored thermal deposit and different growing
     amplitudes, one with the record's amplitude and index put in by hand (an independence model, not a
     mechanism); two scalar deposits differing by a Bogoliubov map on a shell (energy share below 2e-74 on
     the thermal deposit: the first figure, 2.4e-98, held only over a pure reference and was corrected in
     the second pass).
   - mechanical: the table of 74 postulates (the check reads the store, one-sided: later postulates and
     later versions are outside the table).
   - argued: that each of the 20 postulates that could bear on the deposit is satisfied by every member, so
     "the present postulates leave the band data free" is argued. Not examined: tameness of the perturbed
     wall. Indifference is read on the ensemble; read on single realisations it would force zeta to zero.
   - proved: the slice's expansion datum (16 November) and the field of local delays (the modulation result)
     are one datum, the deposit's growing amplitude (stored results plus the standard separate-universe
     statement; only the explicit variant is new).
   - proved given the named hypothesis (CS) (a later source's curvature perturbation has causal range): a
     later source is bounded by (16/3 pi) sigma^2 X^-3; the stored stages have no exit.
   Kill condition S1 did not fire at any premise's declared scope.
6. synthesis.weight-zero-scalars-against-the-anomaly-weights-the-count-and-the-order-of-the-equation
   (adversarial; SOUND WITH FIXES, then ACCEPT WITH SMALL FIXES). Transport-absent.
   - proved: 48 Weyl fields and 12 vectors are cancelled in both anomaly weights by a whole number of
     weight-zero scalars only with no elementary scalar, and then by 36 (the source's own condition, already
     in stored Fact (c)); with the eight doublet components the two conditions give 254/7 and 37, and 1016
     is not a multiple of 28. New here is only the arithmetic with elementary scalars.
   - proved: the commutator identity that pairs weight zero with the square of the wave operator; the four
     Lorentz-invariant weight-zero elements of Cl(2,4), two of them in its 36-dimensional reversion-odd part.
   - computed and argued: the curvature operator (the source's other candidate for the thirty-six) fails:
     commutant of dimension two, twenty components after the cyclic identity, one Lorentz scalar, weight
     minus two.
   - argued: no stored structure supplies such quantum fields; the response route needs a count near 7.7e8
     against stored counts of at most 1016 (size only); the vacuum of the (TT) pair through the focusing
     equation has zero mean and index three or more.
   - Reading only, computed under (A), (E) and two hypotheses held by no stored result: a curvature spectrum
     45/1016, about 2e7 times the measured amplitude.
   Kill conditions S2 (both halves), S3 (for the conformal-factor variant) and S4 fired. No mechanism.

## Cross-problem links (findings/bridges.md)
- N and E: whether a vacuum value gravitates is the trace part of the whole-stress clause; on the Clausius
  route and under the promotion the datum is the whole constant 3 H_dS^2, and its identification with three
  times the frozen point's norm is a separate clause, the one the rung sector's relations use (argued).
- E internal: closure and the independence models locate the same residue; "affine in the curvature" is not
  forced by anything stored at second order.
- E and S: the second-order source of the (TT) pair inherits that residue; the anomalous stress, if a
  source, makes the stored content itself supply terms not affine in the curvature.
- S and N: one coefficient, alpha = 127/(720 pi^2), in the bound on N, in the stored de Sitter root (horizon
  count 127/45) and in the count question for weight-zero scalars.

## Decisions for Leon
D1. Premise (N): which number it registers. Recommended: the record's number N_dS, with a sentence that its
    identification with the frozen point's norm holds only when the vacuum value of the rung potential
    vanishes. (Changes a postulate's text: yours.)
D2. The constant of the rung potential: a further registered input, or a stated condition V* = 0. And
    qualifiers on the stored texts that are true only at V* = 0 (listed in findings/attack-NB.md, decision 3).
D3. op.the-number-n: move from open to partial (the first-pass referee supports it; the success clause is
    not met). The six conjectured claims about N are not restated here; proposed restatements are in
    findings/attack-NA.md.
D4. Hypothesis (U) (one generator for the pair and for matter): keep local to the source result (as filed),
    register as a postulate, or fold into (TT). Recommended: keep local.
D5. (CAN), canonical variables on all six components: keep local to the closure result (as filed) or
    register. Recommended: keep local until the next order of closure is done.
D6. Imports: Farkas and Martinec (arXiv:1002.4449, read) and Hojman, Kuchar and Teitelboim (not read) for
    closure at every order on their scope. Recommended: not yet; derive the next order first.
D7. The growing amplitude of the descent: register it as a free input beside N and v/H, or leave the
    record's text to say so. Recommended: the record's text only, for now.
D8. (CS), the causal-range hypothesis of the band-data result: derive, import or keep named. Recommended:
    keep named.
D9. Whether a branch of the rung field without elementary scalars is recorded as a route at all (only there
    can the anomaly weights be cancelled). No recommendation.
D10. Assumes edges not declared by the authors (maintainer-only): the source result cites (TT) with no
    assumes edge; the stored Weyl-flat clause (vi) and second-order clause (viii) could cite the new clauses.
D11. The stored sentence in the trace-anomaly result ("needs thirty-six dimension-zero scalars, which the
    content does not have") could be sharpened: thirty-six cancel 1008, nothing whole cancels 1016.

## Maintainer edits made on the branch (for review in the pull request)
- store/open_problems.yaml: a dated paragraph of findings and new attack items on each of the three
  problems, and the six entities added to their lists. No status changed.
- store/references.yaml: reference entries appended by the authors.
- Two entity ids renamed after the OVERSTATED verdict and the retitling (see 5 and 6 above).
- No postulate, imported Fact or assumes edge was created; no stored entity was edited.

## Literature
Read (through fetches of abstracts or bodies, as each entity's extraction note says): Boyle and Turok
arXiv:2110.06258; Turok and Boyle arXiv:2302.00344; McFadden and Skenderis arXiv:0907.5542; Farkas and
Martinec arXiv:1002.4449; Weinberg 1964 and 1965 (abstracts); Wald 1986 (abstract); Deser 1970 (abstract);
Boulanger, Damour, Gualtieri and Henneaux (abstract); Ahmed, Dodelson, Greene and Sorkin
arXiv:astro-ph/0209274. From memory, not read: Teitelboim 1973; Hojman, Kuchar and Teitelboim 1976; Dirac
1962; Schwinger 1962-63; Arnowitt, Deser and Misner; Camanho, Edelstein, Maldacena and Zhiboedov 2014;
Hawking 1984; Weinberg 1989; Starobinsky 1980; and the others each findings file lists. None is a premise.

## Gates
After the last edit, in the workspace (never rerun on Leon's machine):
- tp.lint on each of the six entities: 0 errors, 0 warnings.
- tp.checkone: 13, 8, 6, 7, 6 and 6 check functions pass (closure, source, audited relations, de Sitter
  rate, band data, weight-zero scalars).
- tp.mutants: exit 0 on every entity, no W413 (weak check) on any function; run after the last change to
  each check.py. One mutant that survived the first review (the sign of the matter's energy-energy bracket
  in the closure check) now fails three check functions (confirmed by the second-pass referee).
- Store layers 1, 2, 3, 5: 0 errors and the same 3 warnings as main (baseline-layers1235.log against
  final-layers1235.log). The first store-level run after the second pass had 1 error (E307, the audited
  entity rested on two contradicting hypotheses through results it only audited) and 8 new warnings (W215
  on all six, W222 on two); all were fixed by the authors.
- 468 unit tests pass (1 skipped).
- The full layer-4 run is left to CI.
Logs: gates/ in this folder.

Tokens: about 2.95M for the six attackers (attack, fix round and store-level fix) and about 1.19M for the
five referee passes; about 4.1M in all.

Not done: the push. This session was refused write access to the repository, so the run ends as one commit
on the local branch run/2026-11-30-three-biggest, delivered as a git bundle for Leon to push and open as a
pull request.
