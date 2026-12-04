# attack-CB: what is still thermal input in the collapse route to (R)

Status: entity filed; gates recorded at the end of "Established so far". Kept current.
Target: singularity.r-regularity-fixed-locus (R), version 4; op.r-premises-external; J3 (hawking.joint-j3-s-wave-reduction).

## Orientation (direct lookups, done before choosing)
- synthesis.collapse-in-vacuum-regular-at-future-horizon-selects-hawking-temperature (v5): holds given J3 only. Null shell,
  in-state the vacuum for affine advanced time; exact.
- synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet (v6): holds given ten postulates. The derivation
  `uses` synthesis.positive-null-energy-gives-r-premises@9 (which holds given (N+)) for its clause (ii), "a statement of CAR
  algebra", and synthesis.r-loc-needs-sheet-labelled-modes@4 (which holds given (R), (R_Lambda), (C_loc), (IC), (P), C1, C2,
  tameness). So (R) and the rest enter through two citations, not through the hypothesis (N+^coll). CA owns the audit.
- (R) is worded with the atom's unit J = e_2e_3 on ladders; the collapse results are worded with I_4 on the continuum.
  On modes of future null momentum k with boost bivector B, the store records L_J = -L_{I_4} for J = -I_4 B. So the sign of
  the period in (R) relative to the sign in the continuum I-state depends on a unit conversion. To be checked exactly.

## Routes considered
1. (The problem's own, adversarial reading.) Hunt a hidden thermal premise in the chain Hadamard -> short-distance class on
   the ingoing sheet -> dilation limit -> I-state: Premise (I), (IC), (C_loc), the Euclidean-section period, the orientation
   of the unit. Delivers: a list of what is used and what is only cited. Fails if: everything is clean (then that is the
   result).
2. (Counter-models, kill condition C3.) Families of gauge-invariant quasi-free states that satisfy every temperature-free
   premise and whose late-time single-mode marginals are not KMS at 2pi/kappa:
   (a) the unit-reversed (filled-sea) state: every premise except the orientation of the wavefront condition;
   (b) collapse in a heat bath: the pre-collapse state KMS for the advanced time at an arbitrary inverse temperature
       b_in (Hadamard, stationary before collapse); in the decoupled per-ray reduction the late-time state should still be
       the I-state at 2pi/kappa (a positive test that Hadamard carries no temperature), while with any reflection
       coefficient between ingoing and outgoing channels (no exact decoupling, i.e. without the geometric-optics form of
       J3) the marginal of a mode at finite distance is a mixture T n_H + (1-T) n_in, not Fermi-Dirac at any period;
   (c) finite time: the exact null-shell Schwarzian differs from its limit at every finite time, so (R) as an exact
       identity is a statement about the limit state only;
   (d) "bounded remainder": two symbols always differ by a bounded operator, and the weight-1/2 dilation is unitary, so the
       dilation limit needs the remainder bounded as a function (or locally compact), not as an operator. Check which the
       stored (HS) delivers; a dilation-invariant bounded-operator remainder (the half-thermal state at another period) is
       the counter-model if the wording is loose.
3. (From another subject: restriction to null hypersurfaces.) Decide whether J3 is needed: state on the full Dirac field
   restricted to the ingoing sheet by the flux contraction is W_0 (x) id_K plus bounded; the Killing flow is not a dilation
   of one sheet in four dimensions (it maps the sheet v to the sheet v + tau), so a J3-free statement needs the propagation
   between sheets; find what the stored restriction and causal-propagator results give.
4. (Own.) The orientation datum as a covariance statement: (hypothesis, conclusion) flip together under reversal of the
   unit, so the theorem can name "the same unit with the same sign in the wavefront condition and in the KMS strip, and
   Killing time future-directed"; whether "time orientation" alone suffices depends on J versus I_4 on the modes.

## Choice
Routes 2 and 4 first (they are decidable by exact computation and they bound what CA can claim), then route 3 as a
decision with a precise obstruction, route 1 as the audit that frames them.

## Kill conditions (registered before computing)
- C3 (from RUN.md): a Hadamard pre-collapse state whose late-time single-mode marginal is not KMS at kappa/2pi. Registered
  sharpening: C3a fires if such a state exists in the exactly decoupled per-ray model (then (R) is not a theorem even
  given J3); C3b fires if it exists only when ingoing and outgoing channels couple (then (R) needs either the horizon
  limit of the mode or a premise on the late ingoing data, and that is the result).
- K-sign: if the unit conversion J = -I_4 B makes the stored (R) (period +2pi/kappa with J) the opposite sign from the
  stored continuum I-state (period +2pi/kappa with I_4) on outgoing modes, the continuum theorem delivers the reverse of
  (R) as worded, and the result is the sign obstruction.
- K-own (against my own counter-model 2b): if the heat-bath remainder is not smooth at the last escaping ray, or the
  mixture formula is not the exact marginal of a quasi-free state under a unitary two-channel coupling, the counter-model
  is withdrawn.

## Established so far

Entity filed: `synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels` (status proved:
three proved clauses, an argued Reading; pins: transverse-bivector atom@1, horizon-channels theorem@2,
imported-quasi-free-kms-reduces-two@2; no postulate in its past cone; (R), (N+) and J3 not in it). First drafted with a
heat-bath clause; at the pre-filing read CA's entity (synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-
collapse-hole) had the same statement as its clause (iv), so I removed mine (E2 below is now a confirmation of CA's
clause, computed independently, not a filed clause) and replaced it by the direct attack on CA's hypothesis (E3a).

### E1. Orientation datum (item 3). PROVED (exact GA on the atom), check 1.
The one-mode relation of (R), F_{a,b}(t + J p) = omega(alpha_t(b) a) with alpha_t = Ad(e^{J t w K}), is equivalent to
omega(v* v) = 1/(1 + e^{p w}) and nothing else (agrees with DA's reading of the ladder wording). Replacing J by -J throughout
(flow and strip) gives the same condition: alpha_{t + J'p} = alpha_t o Ad(e^{-p w K}) because J'^2 = -1 for both signs.
Reversing the transverse plane (e_2 -> -e_2: J -> -J, I_4 -> -I_4) preserves (R) and its period. Reversing the radial plane
(e_0 -> -e_0 or e_1 -> -e_1: sigma -> -sigma, I_4 -> -I_4, J fixed, v <-> v*) turns (R) at p into (R) at -p. Both reversals
flip I_4. So:
- the sign of the period in the stored wording of (R) is the orientation of e_0 ^ e_1, i.e. (outward e_1 given) the
  direction of time. It is NOT a function of the sign of I_4 and does not depend on the sign of J.
- K-sign did not fire as registered: there is no reversal of the period through J = I_4 sigma; the geometric relation
  L_J = -L_{I_4} on outgoing spinor modes (stored, massless-frequency-sign result (i)) concerns left action on spinor
  values, which (R) does not use (J is the abstract centre of the atom's algebra).
DECISION (item 3): yes, the orientation datum of a theorem delivering (R) can be stated as the time orientation without
loss, under two conditions that are conventions of the statement and not physics: (a) the unit of the wavefront
condition (the +I_4 0 of the null vacuum singularity) and the unit of the two-point relation are the same unit (the theorem
is covariant: reversing the unit turns "Hadamard" into the filled-sea class and the conclusion into period -2pi/kappa,
stored in null-vacuum-on-a-horizon-generator (iii)); (b) the discretisation sends low-occupancy (annihilator-type) outgoing
modes to v = (e_0 + e_1)/2, not to v*. What DOES carry content in the store (op record, 7 November paragraph) is a
different question: which geometric unit (left I_4 on spinor values, where L_{I_4} = -Gamma R_{I sigma_3} is chirality
dependent, or the charge unit) realises the abstract unit of the continuum mode space. (R) does not see that question, and
neither does a theorem for (R). ARGUED for the continuum side; PROVED for the atom side.

### E2. Counter-model hunt in the decoupled model (C3a). No counter-model. COMPUTED independently; filed by CA, not by me.
Strongest candidate: collapse in a heat bath, the pre-collapse state KMS for the advanced time at an arbitrary inverse
temperature b. Kernel a/sinh(a D), a = pi/b; remainder a/sinh(a D) - 1/D = -a^2 D/6 + 7 a^4 D^3/360 - 31 a^6 D^5/15120,
bounded on the whole generator; against the null-shell Kruskal map the squared kernel ratio is
1 + (3/(4m^2) - 2a^2) D^2/6 (computed exactly by series in scratch before the clause was removed). So it is in the class,
and its dilation limit is the null vacuum whatever b. This agrees with CA's clause (iv) and check; it is a positive test
of CA's route ("Hadamard" carries no temperature even when the state has one).
Why no counter-model can exist in the decoupled model (argued, from stored theorems): (HS)(b) gives a remainder that is a
bounded FUNCTION (I checked the wording; a bounded-operator remainder would not suffice, since the weight-1/2 dilation is
unitary and the half-thermal state at another period differs from the vacuum by a bounded dilation-invariant operator),
and the stored dilation theorem kills every bounded-function remainder. C3a did not fire.

### E3a. Attack on CA's hypothesis (J3go). PROVED (exact GA on the stored channel equation), check 2.
CA's theorem (iii) assumes (J3go): alpha_tau(psi_N(F)) = psi_N(D_eps F) for F supported in -U_1 < U < 0, "a statement about
the field". Split the stored Dirac channel equation (A Phi + lambda W gamma^01 Phi gamma_0) I sigma_3 = m sqrt(f) Phi gamma_0
by the left eigenspaces of gamma^0 gamma^1:
  gamma^0 (d_t + d_r*) Phi_+ I sigma_3 = Phi_- gamma_0 (lambda W I sigma_3 + m sqrt f),
  gamma^0 (d_t - d_r*) Phi_- I sigma_3 = -Phi_+ gamma_0 (lambda W I sigma_3 - m sqrt f).
The right factors are invertible unless lambda = m = 0. So a solution whose outgoing mover is rigidly transported,
(d_t + d_r*) Phi_+ = 0 on an open set, has Phi_- = 0 and then Phi_+ = 0. Every channel of the Dirac field has lambda != 0
(spectrum of the sphere operator, from memory). Hence (J3go) is satisfied by NO nonzero solution of the actual Dirac field
on any neighbourhood of the horizon; CA's (iii) is a theorem about the decoupled model, and for the field of its own
clause (ii) its hypothesis is false (not merely unproved). CA's "not claimed (2)" says the potentials are there and that
(iii) is "the leading term"; the sharper statement is that the hypothesis fails identically and that the correction is
NOT fixed by (Had) (E3). The matching of CA's generator field to Phi_+ (a radius-dependent factor between the PG and
static gauges) is argued, not proved.
The true statement for the field is a double limit (argued, not proved): modes translated toward the horizon by s in r_*,
then late Killing time; error O(e^{-kappa s}) from the coupling's decay rate (stored clause (4)).

### E3. Counter-model with coupled channels (C3b). PROVED (algebra), ARGUED (realisation); check 4. C3b FIRED.
If the outgoing mode at finite distance is b = tau a_hor + rho a_in with T = |tau|^2 < 1, its marginal has occupation
T n_H + (1 - T) n_in, which is the Fermi-Dirac value at 2pi/kappa iff n_in = n_H. n_in is the late ingoing data, which the
Hadamard condition does not fix: the heat bath at b != 2pi/kappa is Hadamard and gives n_in = 1/(1 + e^{b w}); the in-vacuum
gives T n_H (greybody), KMS at no period. Pinned instance: T = 9/25, e^{-pw} = 1/3, e^{-bw} = 1/2: 91/300 against 1/4.
So: from a Hadamard pre-collapse state, (R) follows for modes in the horizon limit (where the stored Dirac channel coupling
lambda sqrt(f)/r vanishes) or in the exactly decoupled per-ray model, and for no mode at finite distance on a coupled
channel. The realisation (T < 1 for Dirac channels at finite distance) is the standard greybody effect, argued from the
stored channel equations, not computed.

### E4. Finite time (counter-model 2c). STORED, restated: (R) is a statement about the limit state.
The stored null-shell flux {v,u} = -m(4s - 3m)/(8 s^4) differs from its limit -1/(8m^2) at every finite time
(d/ds[(4s-3m)/s^4] = 12(m - s)/s^5 < 0 for s > m), so at no finite time is the state of a collapse hole KMS on the outgoing
modes. A theorem can deliver (R) only for lim omega o alpha_t (weak-* limit on fixed test functions, rate e^{-kappa t} with
constants depending on the packet; not uniform over modes). Any dependant that needs (R) on a collapse hole needs it for
the limit state. This must be in the theorem's statement.

### E5. J3 (item 2). DECISION, argued from stored results.
J3 (v4) has two parts. (a) The channel-reduction clause: not needed as a premise for the Dirac field. The short-distance
class on the ingoing sheet is the stored four-dimensional theorem (HS)(b) with multiplicity space
K = L^2(transverse) (x) V_Lambda, with no partial waves; and the channel equations are the stored channel theorem. (b) The
current-boson identification (the series' ladders are these channels): cannot be avoided by any theorem about a field,
because (R) is worded on the ladders; it is a dictionary, not dynamics.
What the stored restriction results do NOT give: the Killing flow does not act on one ingoing sheet (it maps the sheet v to
v + tau). The dilation of U on a fixed sheet is the Killing flow composed with transport along the outgoing rays
U = const, which is exact geometric optics. So the J3-free theorem available from the store is: for every
gauge-invariant quasi-free Hadamard Dirac state, on the ingoing sheet through a crossing sphere, omega o delta_eps tends to
omega_0 (x) id_K as eps -> 0 (delta the weight-1/2 dilation of the affine parameter about the crossing), and the exterior
half of the limit is the I-state at rapidity period 2pi for the dilation. Identifying "eps -> 0 on one sheet" with "late
Killing time" is the geometric-optics step; for the four-dimensional field it is exact only in the horizon limit (E3), and
proving it needs propagation between sheets (the stored causal-propagator result covers nearby leaves of one foliation,
not a finite Killing translation). So: the single-mode KMS statement does not need the partial-wave REDUCTION; it needs
either the geometric-optics decoupling as a hypothesis or the horizon limit in its statement, plus the identification.

### E6. Hidden thermal input in CA's route (item 1): audit by lookup. ARGUED.
- (R), (N+), (R_Lambda), (C_loc), (IC), (P), C1, C2, tameness: enter the ingoing-sheet result only through the two citation
  edges CA identified; the clauses used are in premise-free results (null-vacuum-on-a-horizon-generator (ii),(iii)). Agreed.
- singularity.euclidean-section-period: used to name kappa; holds given nothing; geometric. The 2pi comes from the Mellin
  symbol of the half-line restriction, not from the Euclidean section. Not thermal input. But (R)'s wording refers to the
  Euclidean section; a theorem delivers the period 2pi/kappa with kappa the dilation rate of U under the Killing flow, and
  its equality with the tip period is the stored geometric proposition (matching through the real period, as (R) says).
- Premise (I): not needed for (R); needed only for the flux at infinity; E3 shows it is independent of Hadamard.
- Stationarity: not used for the state. The Killing symmetry of the FIELD outside the matter is used (geometry).
- CA's filed entity states (1) limit only, (4) Dirac only, (5) the disjoint-support step, and names (J3go) and the
  orientation of the parameter (its clause (i): xi' < 0 gives the reversed ground state). Still open against it:
  (J3go) is false for the field (E3a), and (3) below.
- Points CA must state: (1) limit state only (E4); (2) horizon limit or decoupling (E3, E3a, E5); (3) the stored propagation Fact
  needs a smooth globally hyperbolic derived metric: the null shell (a jump in the field strength) is not covered by it, so
  the null shell stays a model computed directly and the general theorem is for smooth collapse; (4) (HS) is for the Dirac
  field; (5) transverse profiles in (HS) are compactly supported in a convex piece: the passage to whole-sphere channels
  needs a partition of unity and the smoothness of the kernel between distinct generators (spacelike separated on the
  sheet); (6) quasi-freeness and gauge invariance are used only to pass from the two-point function to the state.

### Gates
lint: 0 errors, 0 warnings. checkone: 3/3 pass. mutants: all three functions "ok" (survivors are members of sample sets only: 2, 2, 2 of 8 sampled). check4: 0 errors, 0 other findings, check result pass.

## Kill conditions: outcome
- C3a: not fired (E2). C3b: FIRED (E3). K-sign: not fired; replaced by the invariance statement E1. K-own: not fired
  (remainder is bounded and analytic; mixture formula is exact for the product state, with the cross term stated).

## Unexpected links
- synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality (i), L_{D_k} = -L_{I_4} on outgoing spinor modes,
  against (R)'s J: no conflict, because (R) is even in J (E1). The orientation datum recorded on (N+) and the one in (R)
  are different data: (N+)'s is relative to a geometric unit, (R)'s is the radial-plane orientation.
- synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state (iii)(a) (affine thermal states satisfy
  the local condition) is the same fact as E2's first step.
- synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional (2): its channel equation, split by
  the left eigenspaces of gamma^0 gamma^1, gives E3a in three lines; the same split shows the mass term couples the movers
  exactly as the angular term does, so massive fields are covered.
- hawking.premise-i-interface-identification: E3 gives its precise independent content (late ingoing data).
- For D: DA's packet theorem (P1, exact KMS for the true boost for every packet) and E1 agree on what the ladder wording
  says (one occupation number per mode). E3 bounds which packets are covered: those on the generator algebra of the
  horizon-limit modes, not field modes at finite distance.

## Proposed text for the open-problem record (op.r-premises-external, to be added by the maintainer)
"(3 December; proved, with an argued reading.) For a hole formed by collapse, three bounds on a derivation of the content of
(R) from a gauge-invariant quasi-free Hadamard state before the collapse
(\claimref{synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels}). The stored wording of
(R) on the atom is the statement that the occupancy of $v^{*}v$ is $(1 + e^{p\varpi})^{-1}$; it is unchanged by reversing
its unit $J$ and reversed by reversing the radial plane, so its orientation datum is the direction of time and not the sign
of $I_{4}$, which the 7 November datum of (N$_{+}$) concerns. In every Dirac channel with $\lambda \ne 0$ or $m \ne 0$ a
solution whose outgoing mover is rigidly transported along the outgoing rays vanishes, so the geometric-optics form of the
partial-wave reduction holds for no nonzero solution of the field and is a statement about the horizon limit. A mode coupled to an ingoing channel with transmission $T < 1$ has occupancy
$Tn_{1} + (1 - T)n_{2}$, with $n_{2}$ the late ingoing data that the Hadamard condition leaves free; so the single-mode
statement follows for modes in the horizon limit or in the exactly decoupled per-ray model only, and at no finite time
(the stored null-shell flux differs from its limit at every finite time): it is a statement about the limit state."

## What would make (R) a theorem (the maintainer's change, exactly)
Not this entity (it is the scope bound). Given CA's theorem (continuum late-time I-state from Hadamard, on the decoupled
carrier) and DA's discretisation clause, the change would be:
1. Restate (R) (version 5) with its scope explicit: "for a hole formed by collapse, the limit state under the Killing
   flow of the outgoing modes in the horizon limit (equivalently the modes of the per-ray carrier)", keeping the ladder
   wording as the discretisation with DA's exact error clause.
2. Change its status from postulate to proved with derivation uses = [CA's theorem, DA's clause], and name as hypotheses
   in the statement: gauge-invariant quasi-free Hadamard state before a smooth collapse; the time orientation (E1); the
   current-boson identification of J3 (kept as the one `assumes` edge, the maintainer's to add); the geometric-optics
   decoupling OR the horizon-limit wording (E3, E5).
3. Repoint the two citation edges of synthesis.collapsing-hole-flux-from-ground-state-on-the-ingoing-sheet
   (positive-null-energy-gives-r-premises -> null-vacuum-on-a-horizon-generator; r-loc-needs-sheet-labelled-modes -> a
   mention), or the new (R) is circular through it.
4. The eternal hole is NOT covered by the collapse theorem (no pre-collapse state); (R) for it stays with (N+) or with
   D's assembly. So (R) splits by scope, or keeps postulate status for the eternal case.
5. Dependants that use (R) at finite time or on finite-distance field modes (if any: DA's table) do not repin.

## Decisions for Leon
1. Scope wording of the theorem: "horizon-limit modes of the limit state" (a double limit; true of the field, but not yet
   proved: needs a propagation estimate between ingoing sheets) or "every mode of the decoupled per-ray carrier" (CA's
   theorem as filed; its hypothesis (J3go) is false of the Dirac field by E3a, so it is a model statement).
   Recommendation: accept CA's theorem as the model theorem with that scope sentence, and open the double limit as the
   remaining analytic step before (R) changes status.
2. Whether J3's current-boson identification is accepted as the one remaining premise of (R) for collapse holes
   (it is not thermal; it is the dictionary between the series' ladders and field channels). Recommendation: yes.
3. Whether the 7 November paragraph of the record should say that (R)'s own orientation datum is the time orientation
   (E1), leaving the unit-orientation datum to (N+) alone. Recommendation: yes.
4. Whether Premise (I) should name the late ingoing data (E3). Recommendation: add a scope note; no status change.
5. Whether "thermal states of the flat Dirac field are Hadamard" is to be imported as a Fact (cited from memory in the
   entity's Reading only; no clause uses it).
6. Whether the general collapse theorem is stated for smooth collapse only (the propagation Fact needs a smooth derived
   metric), with the null shell kept as the exactly computed model.
