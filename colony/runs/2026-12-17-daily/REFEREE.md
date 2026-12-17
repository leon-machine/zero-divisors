# Referee brief, run 2026-12-17-daily

LAB = /home/claude/zero-divisors (branch run/2026-12-17-daily). Read colony/BRIEF.md (role: referee) and the
sections "Request", "The three ideas, and why these", "Kill conditions", "Not in scope", "How results are filed
in this run", "Language rules" and "Standards" of this run's RUN.md, and the graph's conventions
(`python3 colony/labcli.py conventions '{}'`; sections "The model", "Notation", "The language: geometric
algebra", "The imaginary units", "Gravity and the graviton"). You are blind: do NOT read
colony/runs/2026-12-17-daily/findings/ or work/. Read the store directly (store/claims/<id>/: entity.md,
proof-main.tex, check.py, coverage.yaml): the entities under review and what they cite, at the pinned versions.

Two referees work in parallel: R1 has E1, R2 has E2 and E3. Your name (R1 or R2) and your entities are in the
message that started you. Write only in colony/runs/2026-12-17-daily/verify/<your name>/ and
colony/runs/2026-12-17-daily/verify/<your name>.md.

For each entity: check every proof step and every pin at its version (does the cited premise say what is used
of it?); past cone with the cone tool at `limit` 5000, read by id and not by status (restated Facts carry the
status proved; a default-limit cone truncates and is not a check): list the postulates in the cone, say through
which pin each enters and whether the result needs that pin as a premise or only compares with it, and say
whether Premise (TT) (synthesis.premise-canonical-pair-on-the-two-null-directions) is in the cone; read the
orchestrator's gate logs (colony/runs/2026-12-17-daily/gates/r1-lint-E<n>.log, r1-checkone-E<n>.log,
r1-check4-E<n>.log and r1-l123.log; they are complete when gates/r1-round.done exists) instead of rerunning
check4; run the check (`flock /tmp/gate-<0 for R1, 1 for R2>.lock python -m tp.checkone <id> --store store`)
and break it with at least two targeted perturbations of your own (copy check.py to your verify folder and run
it there with `python3 colony/runcheck.py <path>/check.py`); recompute one key number or identity per entity by
your own route in exact arithmetic (lib/GA.py, Fractions; scripts in your verify folder); hunt hidden
hypotheses, overclaiming at any level (title, one-liner, lay, technical, formal), labels stronger than the text
(proved where only computed or argued), standard results presented as new, literature used as a premise without
being a stored Fact, statements attributed to a paper that the paper does not make (you may look a paper up
with WebSearch or WebFetch; ar5iv links work; do not make a point depend on opening a paper), tensor-index,
matrix or bare-imaginary-unit arguments where the algebra should do the work, "curved spacetime" language in
place of gauge fields on flat spacetime, and any sentence that says or implies that a premise is DERIVED, a
hypothesis CONSTRUCTED or a model EXCLUDED where the text only reduces, relocates or conditions it.

Verdict per entity: SOUND, SOUND WITH FIXES (exact fixes, verbatim wording where you can), OVERSTATED (the true
weaker statement at every level), WRONG (counterexample), UNCLEAR (what decides it). Say where entities
duplicate or contradict each other or a stored result. No store edits, no git state changes, no spawning of
agents, no full-store check, no killing processes (a whole-store check by the orchestrator is running: leave it
alone; keep your computations short, niced and under 2 GB). Reply in at most 25 lines: verdict per entity with
its fixes, and for each idea one sentence on whether the entity's own verdict is the right one.

## Entities
E1. synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order
    (idea I1, problem op.einstein-from-the-field-theory) [R1]
E2. synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma
    (idea I3, problem op.matter-asymmetry-origin) [R2]
E3. synthesis.reflections-and-the-reciprocal-on-the-tube-point-spaces-of-the-free-first-order-curvature
    (idea I2, problem op.gravitational-field-at-null-momentum) [R2]

## Points to settle
E1 (a wave of the two free directions across a plane-fronted field). Status proved with no pinned premise: the
setting is declared self-contained. Treat each clause as a separate theorem.
(1) The second-order Einstein map. Is the bilinear part C^E_p that the entity computes really the second order
of the stored Einstein map of the stored definition (obj.synthesis.gtg-flat-spacetime-gauge-fields), in the
store's sign, with Omega eliminated by the stored torsion equation? Compare with the stored
synthesis.second-order-stress-of-the-first-order-gravitational-field by one exact instance of your own. Is
"self-contained, uses: []" right, or does a clause lean on a stored theorem (the two free directions, the
four-models result's clause (viii) for model D's term) that should then be pinned?
(2) Einstein's cross term equals -(k.l)^2 times the identity "for every q and front variable". The label is
proved, by a degree count and exact points. Is the degree bound proved, and are the exact points enough for
that degree in every variable (q_1, q_2, lambda)? Recompute the term at one point of your own by a route that
does not use the entity's functions.
(3) "A multiple of the identity" is relative to an identification of the free directions at l with those at
the outgoing momentum (the rotor fixing k). Is that said at every level where the identity is claimed, and is
what is independent of the identification (equal singular values) stated correctly? With another natural
identification, is Einstein's map still a multiple of the identity?
(4) Model D's term: trace-free on the cone plus a term proportional to Q(q)Q(p). Is the grid enough for
"proved"? Is model D's term here the stored clause (viii) in the stored normalisation, and is the length l^4
the stored model's parameter or a normalisation chosen here?
(5) Gauge: clause (iv) is "proved for model D, computed on samples for Einstein". Does every level carry those
two labels, or does some level say invariant outright? Off the cone the plane-fronted leg changes the pairing
by a multiple of Q(p): does that affect clauses (v) and (vi), which use more than the on-cone value?
(6) Clauses (v), (vi): from the on-cone term to the field behind a thin front. Check the retarded solution,
the split into a pole part and a part on the front, and the claim that behind the front the change is a
first-order translation along k by (X/2)(f(b) + (l^4/2) D^4 f(b)). What limits are taken, in which order, and
is each stated (thin front, distance behind the front, wavelength against the scale of the profile)? Is
"translated" proved while "delayed" is only argued, and do title, one-liner and lay level keep that
distinction? Recompute the value for the logarithmic profile (the stated 12 X kappa l^4/|b|^4 and the stated
crossing condition |b|^4 |log(|b|/|b_0|)| = 12 l^4) against the stored eigenvalues +-48 kappa/|b|^4 of D^4.
(7) Hypothesis (NS): the bilinear matter stress is left out. Is it named at every level? For the source of a
plane-fronted field (null matter along k), is the left-out term of the same order as what is kept, and could
it carry a trace-free part of its own? If you cannot decide, say what computation decides it; the result must
not read as a statement about a physical crossing if (NS) is not harmless.
(8) Verdict wording. The entity must not say or imply that model D is excluded, that (Q') is derived, or that
Hypothesis (DL) is proved: (DL) "tested in one theory and passes" is the registered ceiling. "Neither is
excluded" in the one-liner: accurate, or does it suggest a test was applied that could have excluded? Is it
said that the fourth-derivative term's resolvability (short wavelength against l) is not decided? The entity
cites Camanho, Edelstein, Maldacena and Zhiboedov "from memory": is any statement attributed to that paper one
you can confirm or refute, and is its sign and power (the inverse fourth power of the impact parameter,
opposite signs for the two polarisations) consistent with the entity's own D^4 of the logarithm?
(9) Language: gauge fields on flat spacetime throughout; "metric" or index language only as a labelled reading.

E2 (change of B - L by heavy-singlet exchange). Status proved, one pin (the stored seesaw theorem, version 4,
clause (3)). Standard physics, labelled transport-absent; the point of the review is whether every factor is
right and every condition named.
(1) Clause (i): the heavy line between two vertices of one chirality, in the spacetime algebra with the
conventions' unit. Is "P_-(k + M)P_- = M P_-" right as the entity defines the chirality element (the
pseudoscalar inside the product times the unit in front), and is that definition consistent with rule U1 of
the conventions and with the stored tree cross-section it names for conventions? Is kappa = -2m/v^2 right for
the stored v = 246.22 GeV with the rung doublet's value v/sqrt2, and does the pinned clause (3) say what is
used of it (sign, transpose, which block)?
(2) Clause (ii): the squared amplitudes. The vertex factor (eps_ab eps_cd + eps_ad eps_cb) and its sum 12:
derive the factor yourself from the contact term with its 1/2 and the symmetry of kappa, and recount. The spin
sums: 4<P_- p1 p2>_0 = 2 p1.p2. Are identical-particle factors, the factor for the two orderings of the
contact term, and the average against the sum over initial states each stated once and used once?
(3) Clause (iii): the cross-sections 3|m_ab|^2/(2 pi v^4) per class. Recompute by your own route (two-body
phase space of massless particles). Compare with the standard literature value for the dimension-five
operator if you know it or can look it up; say which convention of v the literature uses.
(4) Clause (iv): the reaction densities, the kinetic equation dL/dt = -sum_a Gamma_a L_a and Gamma_a =
3 (m m~)_aa T^3/(pi^3 v^4). Check the thermal average with classical statistics (the exact rational multiples
of powers of pi), the linearisation in the potentials, the factor two for a change of lepton number by two,
the number density per flavour used to turn a potential into L_a, and the bookkeeping "by enumeration of every
process" in the check. Is the equation derived per flavour or only for the total, and does the text claim
more than it derives? The rung doublet's potential is set to zero: is that a named hypothesis, and how large
could its effect be?
(5) Clause (v): T_W^2 = 4 pi^9 g_* v^8/(405 M_P^2 mbar^4) with the non-reduced Planck mass, the enclosure
1.48 x 10^13 < T_W < 2.14 x 10^13 GeV, and the bound on the change of B - L below 7.3 x 10^8 GeV (1/19999,
and 1/1999 with a factor ten). Recompute T_W yourself. Is the integral over temperature done correctly
(Gamma/H proportional to T, so the integrated change is T_R/T_W), and is "with the asymmetry in the lepton
doublets" enough to turn a bound on L into a bound on B - L? Is g_* = 427/4 right at these temperatures, and
does the bound depend on it beyond the stated margin?
(6) Conditions (the registered ceiling): the result is conditional on a thermal plasma, the expansion law (a
named hypothesis, not a stored claim), classical statistics (no proved bound on the quantum correction: is
the factor c = 10 presented as a margin and not as a bound?), low energy, the masses, and for the last step
the bound on the reheating temperature. The smallness must be said to follow from the stored cap (under
Premise (R), Premise (EW) and a representative untuned fit), NOT from Premise (R) alone. Nothing may say that
hypothesis (W) of the stored inheritance theorem is proved or struck, that B - L is inherited, or that Premise
(R) is unnecessary. Is anything said about singlets on the mass shell beyond a labelled argued remark?
(7) The comparison with the published rate (Buchmuller, Di Bari and Plumacher, arXiv:hep-ph/0401240) is
described in the note as transcribed by a reading tool. Is it presented as prior art and a comparison only,
with no step of the proof resting on it? If you can open the paper, check the equation numbers and the form
quoted; if you cannot, say so and judge only whether the entity's wording is safe.
(8) Language: no charge-conjugation or Dirac matrices, no bare imaginary unit; matrices of flavour indices
(mass matrices) are allowed by the conventions.

E3 (reflections and the reciprocal on the tube-point spaces). Status proved, one pin (the stored tube-point
theorem, version 1).
(1) Clause (i): the conjugation table of Theta (all four directions) and Pi (space) with the fifteen
generators, linear against antilinear for I_4. Verify on your own samples. Are Theta and Pi well defined on
the space of free curvatures (values commuting with I_4) and do they preserve the free equation?
(2) Clause (ii): both reflections exchange the two spaces level by level, "proved, with exact instances on
levels 0, 1, 2". Is there an argument valid at every level, or is it computed to level 2? The identity
C_{-t} C_t^{-1} = (-1)^n Theta on level n: check one instance.
(3) Clause (iii): the reciprocal keeps each space, proved "on levels n <= 2" with a conditional extension. Is
the label exact at every level of the text (one-liner, lay, technical)? The sign -1 at helicity two against
+1 at helicity one is said to depend on a sign convention: is that right, and harmless?
(4) Clause (iv): the forms. "Theta carries the invariant form with constant c on one space to the form with
the same c on the other" is proved on levels 0 and 1. Since the pinned theorem says an invariant form is fixed
by one real constant on levels 0 and 1, does the statement extend to all levels by uniqueness (given the
stored simplicity results), and does the entity claim that or not? Is "the two constants are equal exactly
when a reflection is an isometry" a tautology given the clause, and is it then worth a clause; is the
conclusion "that requirement is a hypothesis, not a consequence of invariance under the fifteen generators"
actually proved (it needs: for every pair of constants the pair of forms is invariant under the fifteen
generators, which is immediate, and nothing else stored constrains them)?
(5) Clause (v): no nonzero real-linear map commuting with the fifteen generators relates the two spaces.
Check the proof (the energies t(3+n) have opposite signs on the two spaces for the same unit; what exactly is
used when the map is antilinear?). Is the statement about maps commuting with the generators as real-linear
operators, and is the antilinear case handled correctly (an antilinear map commuting with H as an operator)?
(6) Scope and wording (the registered ceiling): nothing says the ratio is fixed, that (SQ) is constructed, or
that (AF) or Premise (TT) is derived; (H5), completeness and the match with the form of (AF) are said to be
untouched. The comparison sentence in the note (the stored every-helicity locality theorem fixes the modulus
of the ratio and ties its sign to the bracket): does the stored theorem say that at its stored version?
(7) The pin's cone: the note says it brings the imported palatial relation and several postulates, none used.
Confirm by the cone tool, and say whether the result could be made self-contained.
(8) The one-liner is long. Propose a shorter one that keeps every qualification, if you can.
