# bridges (run 2026-12-03-r-theorem)

Read: attack-CA (done), attack-DB (done), attack-CB and attack-DA (drafts as of reading; both report
entities filed). Proposals' check.py files not read. Every link below was tested by direct lookup
(get_claim, get_proof, cone with limit 1000, find_text); nothing here is a derivation, and anything
beyond a lookup is labelled argued.

Short names for the five new entities:
- CA-thm = synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole
- DA-win = synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state
- DA-ete = synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge
- DB-obs = synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space
- CB-scope = synthesis.scope-of-the-collapse-route-to-r-orientation-heat-baths-and-coupled-channels
(R) = singularity.r-regularity-fixed-locus (v4, postulate).

Lookup facts used throughout: past cones of CA-thm (79), DA-win (7), DB-obs (13), DA-ete (79) contain no
postulate, and none of (R), (N+), positive-null-energy-gives-r-premises, the ingoing-sheet collapse
result, J3, (HD). CB-scope's cone could not be read (the cone tool raised on it; not followed up).

## Links recommended for relay

### B1. The dependants run on one number per mode plus the period; the phase flow is notation
Entities: singularity.rate-discharge-hypothesis-iii (the hub) and DA-win clause (i).
Concerns: DA (confirms its table), DB (bounds what clause (i) blocks), maintainer.
Tested: the hub's proof-main step 1 uses the phase flow only to write the gluing condition and reduces it
to e^{p w} n = 1 - n; evenness comes from (P), not from (R). The formal statements of #2
modular-descent, #4 quarter-from-temperature, #8 modular-flow-boundary-modes-holonomy-universal, #11
state-selection.rate-discharge-hypothesis-iii use the period (and its sign) only; #3
boundary-mode-thermal-entropy, #5 residue-from-mode-entropy, #7 chains-state-class-stability take the
hub's occupancy and nothing else. No dependant read needs a flow-intertwining copy of a ladder inside the
continuum algebra, which is the only thing DB-obs (i) forbids. Two cautions that DA's table understates:
(a) every dependant takes (R) as a predicate on the state of the atom's ladders (the displayed relation),
and #7 uses it in both directions, so the restated (R) must keep the displayed relation as its conclusion,
not replace it by a continuum sentence; (b) the hub's sentence "the temperature is the same at every mode"
has content only if the weights have a meaning independent of the state (DA-win (vi), DB-obs (iv)): with
weights defined as effective weights it is true by definition.

### B2. CA clause (iii) plus DA's window clause composes without fitting, but through CA clause (ii), without a rate
Entities: CA-thm (ii), (iii) and DA-win (i), (ii).
Concerns: CA and DA (both say "applies unchanged"; one step is missing), referees of both.
Tested against the two formal statements. CA (iii) is a limit on A_ext = CAR(L^2((-U_1, 0)) (x) K). A
window mode of DA-win has compact spectral (Mellin) support, so it is not supported in (-U_1, 0) and is
not an element of A_ext. The composition therefore goes through (a) CA (ii)'s weak scaling limit, which
is stated for all F, G in L^2(R, dU) (x) K with the cut-off E_J inside the definition (SL), or
equivalently (b) the unique flow-invariant extension of the limit state from A_ext to the half-line
carrier (the Killing flow for tau >= 0 maps A_ext into itself and the union of its preimages is dense;
the inductive-limit Fact is already in CA-thm's cone). On that extension the hypothesis of DA-win is met
exactly, with the true Killing flow, and no packet, width or weight is chosen with reference to the
period: no fitting. What does NOT carry over: CA's rate e^{-kappa tau} needs L^1 profiles of compact
support, and DA's remark to CA ("n_f is continuous in the symbol, |n_f - n'_f| <= ||A - A'||") does not
apply, because the convergence is weak, never in norm (the weight-1/2 dilation is unitary: CB's
counter-model 2(d) makes the same point). Argued, not proved: a window mode of Mellin width delta is
spread over a rapidity range of order 1/delta, so its late-time occupation settles on a time scale of
order 1/(kappa delta), faster than any power for a smooth window and not exponentially; the limit of
vanishing width and the limit of late time are not uniform in each other. So the collapse case delivers
the ladder wording for the limit state only, mode by mode, which is all the dependants use (B1, and DA's
finding that none of the eleven is a finite-time statement).

### B3. DB's outside-the-edge equivalence applies to the collapse limit state, and removes the case split from the conclusion, not from the hypotheses
Entities: DB-obs (v)(a) and CA-thm (iii).
Concerns: DB, CA, DA (DA-ete), maintainer.
Tested: DB (v) is stated for boost-stationary gauge-invariant quasi-free states on the half-generator
algebra, with K one-dimensional or symbols acting as the identity on K. CA's limit state is stationary by
construction, gauge-invariant quasi-free, and equal to omega_0 (x) id_K on the exterior half. So (v)(a)
applies to it: the collapse limit state is the exterior restriction of a whole-generator state satisfying
the eternal-case premise, and on the exterior algebra the two cases give the same state. Consequence for
the maintainer: the restated (R) needs ONE conclusion and two derivations (collapse, eternal), not two
scoped premises as CB's item 4 and DA's item 2 suggest. What does not transfer is the renaming verdict
D3(a): in the collapse case the hypothesis (Had) sits on the non-stationary state before the limit, and it
is strictly weaker than the conclusion (CA (iv) and CB E2: a heat bath at any temperature satisfies it).
The equivalence is a statement about the limit state, not about the input. DB (v)(b) (whole generator)
has no collapse analogue: there is no second half.

### B4. The ladder-continuum dictionary is already half stored, and a stored theorem gives an exact discretisation that DA and DB both missed as such
Entities: synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages
clause (i) and DB-obs (i), (iii) / DA-win (v).
Concerns: DA, DB (overlap and a sharper statement), maintainer (decision 1 of DA, decision 2 of CB).
Tested by get_claim. The stored clause (i) proves: the one-particle space of the half-generator continuum
in the I-state at beta is unitarily the direct integral over a twist delta in [0, 1) of arrays
A(delta, r), the unitary carries the Killing generator to the arrays' diagonal generators and the
I-state's symbol to the arrays' Gibbs symbols, for every delta and every r > 0; "an array is a fibre of
the continuum and not a Killing-invariant subsystem of it"; and tuned modes can carry any array's
occupations, "chosen by hand". Three consequences. (a) Overlap for the referees: the one-particle form of
DB-obs (i) and DA-win (v)(c) are already stored there; DB-obs (i) is new only at the level of the algebra
(non-quasi-free elements), DB-obs (iii) (necessity of tuning) is new. (b) An exact reading of (R)'s own
note "recovered only for modes of vanishing Mellin width": the ladders are the spectral fibres, the phase
flow on a fibre is the Killing flow exactly, the weights are prescribed and no tuning occurs; the ladder
wording on every fibre of every (delta, r) is the statement that the symbol is the Fermi function of the
generator, which for invariant gauge-invariant quasi-free states is the continuum I-state (argued: one
line from the stored clause, parallel to DA-win (vi)). This is flow-intertwining and does not contradict
DB-obs (i), because a direct integral is not an inclusion. The period enters only when one fibre is
selected (r = 1 is one thermal period, delta = 1/2 is the antiperiodic twist), and that selection is
(Q)'s weight clause, whose slope "beta c = 2 pi" the store already derives from (R) (Q v3, citing
q-splits-maximum-entropy-affine-weights (ii), (iv)): this is DB-obs (iii) and DB's Matsubara remark,
already recorded on (Q) and not a defect of (R). (c) The reading itself exists in the store: (Q) v3
says "the array's modes are read as the discretised modes of the field theory's spinor fields on the
horizon's light rays", and synthesis.window-reading-array-killing-energy is an adopted reading
(postulate), scoped to mean energy and to (N+). So decision 1 of DA and the "current-boson dictionary"
of CB do not ask for a new kind of object; they ask to state once, for (R), a reading the store already
uses for (Q). Obstacle (tested with cone): the twist-integral theorem cannot be pinned as a premise of a
restated (R). It lies in (R)'s future cone and has (R), (N+) and (Q) in its past cone (415), through its
uses of boundary-mode-thermal-entropy, residue-from-mode-entropy and positive-null-energy. Its clause
(i) needs only hawking.i-state-continuum and the Mellin form of the generator, so it would have to be
split out premise-free, as was done on 7 November for the null vacuum.

### B5. (J3go) is not the stored J3, and CB's findings move J3 out of CA's theorem and into the dictionary
Entities: hawking.joint-j3-s-wave-reduction (v4) and CA-thm hypothesis (J3go); CB-scope (E3, E5).
Concerns: CA (title and hypothesis naming), CB, maintainer.
Tested: the formal text of J3 v4 is the current-boson identification plus a channel-reduction clause
(premise for even-parity spin 2 only; derived for scalar, Dirac, Maxwell). It contains no transport
clause. CA-thm's hypothesis is the exact identity alpha_tau(psi_N(F)) = psi_N(D_eps F), which is a
different statement; CA says so in its own decision 1, yet the title reads "given J3". CB E5 shows the
channel clause is not needed (the stored scaling-limit theorem is four-dimensional, K = L^2(Sigma) (x)
V_Lambda, as CA-thm's setting confirms), and that the current-boson identification is needed only to
reach the series' ladders, which is the dictionary of B4. So the hypotheses separate cleanly: CA-thm
needs (Had), (J3go) and the time orientation; the J3 identification belongs to the discretisation step.
Second point, which the maintainer must see: for the exact Dirac field (J3go) is false at finite
distance (CB E3: T n_H + (1 - T) n_in; CA's own not-claimed (2) and the stored channel potentials of
order sqrt(f)). CA-thm is therefore a theorem for the per-ray carrier, exact for the field only in the
horizon limit, and the exact-field statement is an unproved double limit (CA argued, CB E5). The
dependants are all statements about boundary modes (DA), so the scopes match, but "(R) is now a theorem"
is true for collapse holes only with (J3go) as a named non-thermal hypothesis, and that hypothesis is an
idealisation, not a stored premise. CB's findings do not change (Had): smooth collapse and "bounded as a
function" are already in CA-thm's setting and clause (ii) (checked in the formal text).

### B6. One orientation datum, stated three ways; it lands in the dictionary
Entities: CB-scope (E1), CA-thm (i) (the case xi' < 0), DA-win (i).
Concerns: CB, CA, DA. Low priority, consistency only.
CB E1: (R) is even in J and its period changes sign under reversal of the radial plane. CA (i): reversing
the parameter gives the symbol 1 - P_-, period -2pi/kappa. DA/hub: the gluing equation is invariant under
(v <-> v*, w -> -w). Together: the only orientation content is that the reading of B4 sends positive
Killing frequency for the future-directed flow to positive weight of K_k. That is one clause of the
dictionary, already implied by the time orientation in (Had). Nothing in (Had) or (J3go) changes. The 7
November unit datum on (N+) is a different datum (CB E1) and is not inherited by a theorem for (R).

## Links rejected

- "DB-obs (i) or the stored point-spectrum no-go blocks the dependants." Rejected by B1: no dependant
  needs an inclusion of a ladder with its flow. The obstruction blocks only the sentence "the ladder is a
  subsystem of the continuum", which nobody needs.
- "D3 fires for collapse (renaming)." Rejected by B3: the equivalence holds for the limit state; the
  hypothesis is on the state before the limit and is strictly weaker.
- "CB's coupled-channel counter-model (C3b) breaks a dependant." Rejected for the eleven direct
  dependants: none is a statement about field modes at finite distance or at finite time (DA's table,
  spot-checked on the hub and on #3, #4, #5, #7, #8, #11). It stands as a scope bound on CA-thm (B5).
- "(Q)'s weights kappa(k + 1/2) hide the period inside (R)." Rejected for (R): the weights are (Q)'s
  clause, (Q) records its slope as derived from the period, and (Q) is not among the eleven and not in
  (R)'s future cone. It is a fair remark about (Q) and about #10 (which quotes (Q)'s weights).
- "The J versus I_4 unit mismatch is an obstruction." Rejected as an obstruction by CB E1 ((R) is even in
  J). It remains a fact that no stored result identifies the two; that is the dictionary, not a sign
  problem.
- "Pin the twist-integral theorem to get the exact discretisation." Rejected as it stands: circular
  ((R) in its past cone). Needs clause (i) split out (B4).
- "synthesis.window-reading-array-killing-energy is the dictionary." Rejected: it is a postulate scoped
  to mean energy and to (N+); it shows the kind of object exists, no more.
- "DA-ete and DA-win give two independent supports for the eternal case." Rejected: DA-ete uses DA-win
  (pinned), so a referee downgrade of DA-win propagates to DA-ete.
- "DA's norm-continuity remark gives CA a rate on window modes." Rejected (B2).

## Synthesis: the smallest maintainer change

Can the eleven dependants run on the continuum statement? On the continuum statement alone, no: only the
period-only uses (#8, #11, and the period parts of #2, #6, #9) would repin, and #4 reaches (R) through
the hub. On the continuum statement plus one definition-level reading, yes, all eleven, with no proof
changed. So the smallest change that makes (R)'s content a theorem is: (1) keep (R)'s displayed relation
verbatim as the conclusion (the dependants use it as a predicate) and bump to version 5 with status
proved and two derivations, "collapse" using CA-thm and DA-win, "eternal" using DA-ete, with hypotheses
named in the statement: gauge-invariant quasi-free Hadamard state, time orientation, and for collapse the
geometric-optics transport (J3go) stated as its own hypothesis and not as J3; (2) add one reading, with
no state and no period in it, that the ladders of (R) are ladders of the generators' continuum: either
DA's window ladders with effective weights confined to the window (filed, exact occupations, flow correct
to time times width), or the spectral fibres of the stored twist-integral clause (i) once split out
premise-free (exact weights and exact phase flow, not a subalgebra), plus the one orientation clause of
B6; (3) replace the note "recovered only for modes of vanishing Mellin width" and the sentence "a hole
formed by collapse is not covered"; (4) repin the dependants from @4 to @5 and repoint the two citation
edges of the ingoing-sheet collapse result (CA item 5) so it no longer carries (R) for no reason. What
this does not buy, and should be said in the record: the result is transport-absent; the eternal
derivation is a characterisation (hypothesis equivalent to conclusion seen from outside, DB D3(a)), so
the claim that the thermal chain no longer starts from a thermal postulate rests on the collapse
derivation; that derivation rests on (J3go), which is non-thermal but is an idealisation of the exact
Dirac field (exact only in the horizon limit; the double limit is unproved); the reading in (2) is a
modelling identification that no theorem supplies; and none of the five entities has been refereed yet.
If Leon declines the reading, (R) stays a postulate and the accurate record is "continuum content proved,
ladder wording premised".
